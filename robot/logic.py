"""The junction written as facts and rules, with three ways to reach an answer."""

from itertools import product
from typing import NamedTuple


class Rule(NamedTuple):
    name: str
    needs: frozenset
    gives: str


def rule(name, needs, gives):
    return Rule(name, frozenset(needs.split()), gives)


JUNCTION = [
    rule("the short way", "north_clear charged_for_north nobody_said_stop", "go_north"),
    rule("a detour is allowed", "north_blocked south_open detour_permitted", "detour_allowed"),
    rule("a detour is possible", "detour_allowed charged_for_south", "detour_possible"),
    rule("the long way", "detour_possible person_agreed nobody_said_stop", "go_south"),
    rule("no way through", "north_blocked south_shut", "ask"),
    rule("a stop always counts", "stop_pressed", "stand_still"),
]


def all_facts(rules):
    return sorted(set().union(*(r.needs | {r.gives} for r in rules)))


def follows_by_checking(facts, rules, goal, names=None):
    """Tries every mix of true and false. Returns the answer and how many it looked at.

    The goal follows if it is true in every mix that fits both the facts and the rules.
    """
    names = names or all_facts(rules)
    looked_at, answer = 0, True
    for values in product((False, True), repeat=len(names)):
        looked_at += 1
        world = dict(zip(names, values))
        fits = all(world[f] for f in facts) and all(
            world[r.gives] or not all(world[n] for n in r.needs) for r in rules)
        if fits and not world[goal]:
            answer = False
    return answer, looked_at


def forward_chain(facts, rules, goal):
    """Starts from what is known. Returns the answer and the rules it used, in order."""
    known, used = set(facts), []
    while goal not in known:
        ready = [r for r in rules if r.needs <= known and r.gives not in known]
        if not ready:
            return False, used
        known.add(ready[0].gives)
        used.append(ready[0].name)
    return True, used


def missing_for(goal, facts, rules, asked=frozenset()):
    """Starts from the goal. Returns the smallest set of facts that would make it true.

    An empty set means it is true already. None means no rule can ever give it.
    """
    if goal in facts:
        return frozenset()
    if goal in asked:
        return None                      # going round in a circle proves nothing
    ways = [r for r in rules if r.gives == goal]
    if not ways:
        return frozenset({goal})
    options = []
    for way in ways:
        parts = [missing_for(n, facts, rules, asked | {goal}) for n in way.needs]
        if None not in parts:
            options.append(frozenset().union(*parts))
    return min(options, key=lambda gap: (len(gap), sorted(gap)), default=None)
