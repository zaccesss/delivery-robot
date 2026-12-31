"""Three robots at the same junction. North is short, South is long and always open.

A reading of the North path is True (clear), False (blocked) or None (nothing arrived).
"""


class RuleAgent:
    """Knows only what it can see right now."""

    def choose(self, north_clear):
        if north_clear is None:
            return "WAIT"
        return "NORTH" if north_clear else "SOUTH"


class RememberingAgent(RuleAgent):
    """Fills a gap with the last reading, for as long as that reading is fresh enough.

    max_age is how many missing readings in a row it will cover. None means no limit.
    """

    def __init__(self, max_age=None):
        self.max_age = max_age
        self.last = None
        self.age = 0

    def choose(self, north_clear):
        if north_clear is not None:
            self.last, self.age = north_clear, 0
            return super().choose(north_clear)
        self.age += 1
        if self.max_age is not None and self.age > self.max_age:
            return super().choose(None)
        return super().choose(self.last)
