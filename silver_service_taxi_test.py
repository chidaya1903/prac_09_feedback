"""Tests for SilverServiceTaxi fare calculation and rounding behaviour."""
from silver_service_taxi import SilverServiceTaxi


def test_fare_example():
    # fanciness=2 => price_per_km = 1.23 * 2 = 2.46
    limo = SilverServiceTaxi("Limo", 100, fanciness=2)
    limo.start_fare()
    limo.drive(18)
    fare = limo.get_fare()
    # Before rounding in Taxi it would have been 2.46*18=44.28 + 4.50 = 48.78
    # Taxi.get_fare rounds to nearest 10c -> 44.3; + 4.50 = 48.80
    assert round(fare, 2) == 48.80


if __name__ == "__main__":
    test_fare_example()
    print("SilverServiceTaxi tests passed.")
