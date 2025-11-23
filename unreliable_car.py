"""UnreliableCar that sometimes fails to drive."""
from __future__ import annotations

import random
from car import Car


class UnreliableCar(Car):
    """A Car with a probability of successfully driving."""

    def __init__(self, name: str, fuel: float, reliability: float):
        """
        Initialise with reliability in [0, 100] representing % chance to drive.
        """
        super().__init__(name, fuel)
        self.reliability = float(reliability)

    def drive(self, distance: float) -> float:
        """
        Attempt to drive; succeed only if random[0,100) < reliability.
        Always return the distance actually driven (0..distance).
        """
        chance = random.uniform(0, 100)
        if chance < self.reliability:
            return super().drive(distance)
        # Failed to drive this call
        return 0.0
