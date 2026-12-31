"""Choosing a route with the safety checks in front of it."""

from robot.control import TARGET, drive_percent
from robot.energy import RESERVE_PCT


def choose_route(north_clear, battery, north_cost, south_cost,
                 stop_pressed=False, south_allowed=True, reserve=RESERVE_PCT):
    """The order of the questions is the design: a person first, then not knowing."""
    if stop_pressed:
        return "STOP"
    if north_clear is None:
        return "ASK"                     # unknown is not the same as clear
    if north_clear:
        return "NORTH" if battery - north_cost >= reserve else "RECHARGE"
    if not south_allowed:
        return "ASK"
    return "SOUTH" if battery - south_cost >= reserve else "RECHARGE"


def drive_for(action, speed, stop_pressed=False):
    """The motor's own gate: any word it does not know means stand still."""
    if stop_pressed or action not in ("NORTH", "SOUTH"):
        return 0.0
    return drive_percent(TARGET - speed)
