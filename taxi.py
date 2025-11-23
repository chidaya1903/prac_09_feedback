"""Taxi class specialised from Car for fare calculations."""
from car import Car


class Taxi(Car):
    """Specialised version of a Car that includes fare costs."""

    # Class variable shared by all taxis (can be shadowed per-instance if needed)
    price_per_km = 1.23

    def __init__(self, name: str, fuel: float):
        """Initialise a Taxi with name and fuel. Fare starts at 0 km."""
        super().__init__(name, fuel)
        self.current_fare_distance = 0

    def __str__(self) -> str:
        """Return string like: Prius, fuel=100, odo=0, 0km on current fare, $1.23/km"""
        base = super().__str__()
        return f"{base}, {self.current_fare_distance}km on current fare, ${self.price_per_km:.2f}/km"

    # ---- Fare behaviour ----
    def get_fare(self) -> float:
        """Return the fare for the current trip, rounded to nearest 10c."""
        fare = self.price_per_km * self.current_fare_distance
        return round(fare, 1)  # nearest 10c

    def start_fare(self) -> None:
        """Begin a new fare (reset distance counter)."""
        self.current_fare_distance = 0

    # ---- Driving ----
    def drive(self, distance: float) -> float:
        """
        Drive like a Car but also add to the current fare distance.
        Returns the actual distance driven.
        """
        distance_driven = super().drive(distance)
        self.current_fare_distance += distance_driven
        return distance_driven
