"""SilverServiceTaxi with fanciness scaling and flagfall."""
from taxi import Taxi


class SilverServiceTaxi(Taxi):
    """Premium Taxi: higher price per km scaled by fanciness and a flagfall."""

    flagfall = 4.50

    def __init__(self, name: str, fuel: float, fanciness: float):
        """
        fanciness: multiplier for price_per_km (e.g., 2, 3, 4).
        """
        super().__init__(name, fuel)
        # Start with base class price, then customise per instance
        self.price_per_km = Taxi.price_per_km * float(fanciness)
        self.fanciness = float(fanciness)

    def get_fare(self) -> float:
        """Return base (rounded) fare + flagfall."""
        return super().get_fare() + self.flagfall

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base} plus flagfall of ${self.flagfall:.2f}"
