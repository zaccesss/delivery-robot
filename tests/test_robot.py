import unittest
from itertools import combinations

import numpy as np

from robot import agents, ask, control, digits, energy, logic, missions, neuron, route


class Energy(unittest.TestCase):
    def test_sum_and_reserve(self):
        self.assertAlmostEqual(energy.battery_needed(650, 2.5), 11.8)
        self.assertTrue(energy.can_finish(22, 650, 2.5))
        self.assertFalse(energy.can_finish(21, 650, 2.5))


class Agents(unittest.TestCase):
    def test_rules_wait_when_nothing_arrives(self):
        self.assertEqual([agents.RuleAgent().choose(r) for r in (True, False, None)], ["NORTH", "SOUTH", "WAIT"])

    def test_memory_fills_a_gap_and_a_new_reading_replaces_it(self):
        robot = agents.RememberingAgent()
        self.assertEqual([robot.choose(r) for r in (None, False, None, True, None)],
                         ["WAIT", "SOUTH", "SOUTH", "NORTH", "NORTH"])

    def test_memory_expires_and_starts_again(self):
        robot = agents.RememberingAgent(max_age=1)
        self.assertEqual([robot.choose(r) for r in (False, None, None, False, None, None)],
                         ["SOUTH", "SOUTH", "WAIT", "SOUTH", "SOUTH", "WAIT"])


class Ramp(unittest.TestCase):
    def test_flat_ground_holds_the_target(self):
        speeds, drives = control.climb(ramp_at=99)
        self.assertEqual((set(speeds), set(drives)), ({0.80}, {40.0}))

    def test_error_now_settles_short_and_error_so_far_recovers(self):
        self.assertAlmostEqual(control.climb(gain=0, steps=200)[0][-1], 0.50)
        self.assertAlmostEqual(control.climb(steps=200)[0][-1], 0.65)
        self.assertAlmostEqual(control.climb(memory_gain=10, steps=200)[0][-1], 0.80, places=4)

    def test_drive_stays_between_nothing_and_the_cap(self):
        self.assertEqual(control.drive_percent(9), 60)
        self.assertEqual(control.drive_percent(-9), 0)


class Route(unittest.TestCase):
    def choose(self, north, battery=40, **more):
        return route.choose_route(north, battery, 11.8, 14.0, **more)

    def test_every_answer(self):
        self.assertEqual(self.choose(True), "NORTH")
        self.assertEqual(self.choose(False), "SOUTH")
        self.assertEqual(self.choose(None), "ASK")
        self.assertEqual(self.choose(False, south_allowed=False), "ASK")
        self.assertEqual(self.choose(True, battery=21), "RECHARGE")
        self.assertEqual(self.choose(False, battery=23), "RECHARGE")

    def test_nothing_outranks_a_stop(self):
        for north in (True, False, None):
            for battery in (0, 100):
                self.assertEqual(self.choose(north, battery, stop_pressed=True), "STOP")
        self.assertEqual(route.drive_for("NORTH", 0.5, stop_pressed=True), 0)

    def test_motor_ignores_words_it_does_not_know(self):
        for word in ("STOP", "ASK", "RECHARGE", "", "north", None):
            self.assertEqual(route.drive_for(word, 0.5), 0)
        self.assertAlmostEqual(route.drive_for("SOUTH", 0.5), 55)


class Logic(unittest.TestCase):
    known = {"north_blocked", "south_open", "detour_permitted", "charged_for_south", "nobody_said_stop", "person_agreed"}

    def test_each_missing_fact_is_named(self):
        self.assertEqual(logic.missing_for("go_south", self.known, logic.JUNCTION), frozenset())
        for gone in self.known:
            self.assertEqual(logic.missing_for("go_south", self.known - {gone}, logic.JUNCTION), {gone})

    def test_three_ways_always_agree(self):
        """On a smaller set of rules, for every possible set of starting facts."""
        rules = [logic.rule("one", "a b", "c"), logic.rule("two", "c", "d"), logic.rule("three", "e", "d"), logic.rule("four", "d a", "f")]
        for size in range(6):
            for facts in map(set, combinations("abcde", size)):
                for goal in "cdf":
                    checked = logic.follows_by_checking(facts, rules, goal)[0]
                    self.assertEqual(checked, logic.forward_chain(facts, rules, goal)[0], (facts, goal))
                    self.assertEqual(checked, logic.missing_for(goal, facts, rules) == frozenset(), (facts, goal))

    def test_a_circle_proves_nothing(self):
        circle = [logic.rule("one", "a", "b"), logic.rule("two", "b", "a")]
        self.assertFalse(logic.forward_chain(set(), circle, "a")[0])
        self.assertIsNone(logic.missing_for("a", set(), circle))


class Missions(unittest.TestCase):
    def test_same_seed_same_missions(self):
        self.assertTrue(missions.labelled_missions(50, 7).equals(missions.labelled_missions(50, 7)))
        self.assertFalse(missions.labelled_missions(50, 7).equals(missions.labelled_missions(50, 8)))

    def test_labels_follow_the_true_chance(self):
        made = missions.labelled_missions(20000, 5)
        chance = missions.chance_of_trouble(made)
        for low in np.arange(0, 1, 0.2):
            band = (chance >= low) & (chance < low + 0.2)
            self.assertAlmostEqual(made.needed_help[band].mean(), chance[band].mean(), delta=0.04)

    def test_unlabelled_has_the_kinds_it_says(self):
        kinds = missions.unlabelled_missions(4).kind.value_counts()
        self.assertEqual((len(kinds), kinds["odd"], kinds.sum()), (4, 6, 286))


class Neuron(unittest.TestCase):
    def test_learns_a_straight_line_and_stops_making_mistakes(self):
        x = np.random.default_rng(0).uniform(-1, 1, (300, 2))
        x = x[abs(x.sum(axis=1)) > 0.1]
        answers = (x.sum(axis=1) > 0).astype(int)
        weights, mistakes = neuron.train_neuron(x, answers)
        self.assertEqual(mistakes[-1], 0)
        self.assertTrue((neuron.ask_neuron(weights, x) == answers).all())


class Ask(unittest.TestCase):
    def test_three_answers(self):
        self.assertEqual(ask.decide([0.05, 0.1, 0.5, 0.7, 0.9], 0.1, 0.7).tolist(), ["GO", "ASK", "ASK", "ASK", "STOP"])

    def test_cost_of_each_outcome(self):
        for answer, trouble, cost in (("GO", 1, 10), ("GO", 0, 0), ("ASK", 1, 1), ("ASK", 0, 1), ("STOP", 1, 0), ("STOP", 0, 3)):
            self.assertEqual(ask.average_cost(np.array([answer]), [trouble]), cost)

    def test_trying_finds_the_limits_on_paper_when_the_chance_is_true(self):
        chance = np.random.default_rng(1).random(60000)
        trouble = np.random.default_rng(2).random(60000) < chance
        for found, paper in zip(ask.find_limits(chance, trouble, step=0.05), ask.limits_on_paper()):
            self.assertAlmostEqual(found, paper, delta=0.051)


class Digits(unittest.TestCase):
    def test_moving_keeps_the_ink(self):
        pictures, numbers = digits.digits()
        self.assertEqual((pictures.shape, len(numbers)), ((1797, 24, 24), 1797))
        moved = digits.move_right(pictures, 4)
        self.assertAlmostEqual(float(moved.sum()), float(pictures.sum()), delta=1)
        self.assertTrue((moved[..., :4] == 0).all())
        self.assertTrue((digits.move_right(pictures, 0) == pictures).all())


if __name__ == "__main__":
    unittest.main()
