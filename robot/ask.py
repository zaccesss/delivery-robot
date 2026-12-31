"""Three answers and not two: go, stop or ask a person."""

from typing import NamedTuple

import numpy as np


class Costs(NamedTuple):
    """What each outcome costs, in minutes of somebody's time."""

    stranded: float = 10.0       # it went and got into trouble
    asked: float = 1.0           # a person looked, whatever they found
    needless_stop: float = 3.0   # it stopped and would have been fine


def decide(chance, go_below, stop_above):
    """GO, ASK or STOP for every chance of trouble."""
    chance = np.asarray(chance)
    return np.where(chance < go_below, "GO", np.where(chance > stop_above, "STOP", "ASK"))


def average_cost(answers, trouble, costs=Costs()):
    trouble = np.asarray(trouble, dtype=bool)
    total = (costs.stranded * np.sum((answers == "GO") & trouble)
             + costs.asked * np.sum(answers == "ASK")
             + costs.needless_stop * np.sum((answers == "STOP") & ~trouble))
    return total / len(answers)


def limits_on_paper(costs=Costs()):
    """Where the cheapest answer changes if the chance can be trusted."""
    return costs.asked / costs.stranded, 1 - costs.asked / costs.needless_stop


def find_limits(chance, trouble, costs=Costs(), step=0.01):
    """The cheapest pair of limits on these missions. Never use the ones for the final score."""
    grid = np.arange(0, 1 + step / 2, step)
    best = min((average_cost(decide(chance, low, high), trouble, costs), low, high)
               for low in grid for high in grid if low <= high)
    return round(float(best[1]), 4), round(float(best[2]), 4)
