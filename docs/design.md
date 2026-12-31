# Design

## Not knowing is a state of its own

A reading of the North path is clear, blocked or missing. Most of the design comes from refusing to treat missing as either of the others.

- [`agents.py`](../robot/agents.py) can fill a gap from memory, for a limited time.
- [`route.py`](../robot/route.py) never fills it. A missing reading means asking.
- [`ask.py`](../robot/ask.py) does the same for a network that is unsure.

## The order of the questions

`choose_route` asks in this order: has a person pressed stop, is the path known, is it open, is there enough battery. A stop outranks everything. A new check belongs in that order and not at the end.

The route is only a suggestion. `drive_for` is the motor's own gate and turns every word except `NORTH` and `SOUTH` into zero. An action somebody adds next month and forgets about makes the robot stand still. It cannot make it drive off.

## Three ways to prove the same thing

[`logic.py`](../robot/logic.py) answers one question in three ways so they can check each other. Trying every mix of true and false is slow and hard to get wrong. Working forwards is quick. Working backwards returns the facts that are missing, which is what a person standing beside the robot needs to hear. The tests compare all three on every possible set of starting facts for a smaller set of rules.

## Made-up missions on purpose

[`missions.py`](../robot/missions.py) invents every mission from a seed. A mission gets a true chance of trouble from its distance, payload, battery, rain, crowds and rough ground. A random draw then decides whether it needed help.

That gives two things real data cannot:

- **A ceiling.** Even knowing the true chance, about one answer in eight would be wrong. A model that scores 86% is close to as good as it gets.
- **An answer sheet.** The odd missions in notebook 3 were planted so "found all six" can be checked.

The rule includes two things a straight line cannot follow: a low battery only matters near the end and rain on rough ground is worse than both added together. Without those the single neuron would look better than it deserves.

## The limits come from the costs

The robot goes, asks or stops. With a chance of trouble `p`:

| Answer | Expected cost |
| --- | --- |
| Go | `p` x stranded |
| Ask | asked |
| Stop | `(1 - p)` x needless stop |

Going is cheapest while `p` is below asked / stranded. Stopping is cheapest once `p` is above 1 - asked / needless stop. With costs of 10, 1 and 3 minutes that gives 0.10 and 0.67.

`find_limits` searches for the pair on spare missions as a check. It did worse than the sum above. With only 800 missions it learned some of their accidents.

> [!IMPORTANT]
> The sum only works if the chances can be trusted. A network that says 5% has to be wrong about one time in twenty. Notebook 5 shows how badly that can break on pictures the network has never seen the like of.

## Things left out

- **A map and a moving robot.** One junction was enough for the question.
- **Changing weather and ageing data.** The world stays the same from the first mission to the last, which flatters every method here.
- **Learning from the answers people give.** Each time it asks, somebody tells it something. Using that is the next thing I would build.
