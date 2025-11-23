"""Tests for UnreliableCar behaviour."""
from unreliable_car import UnreliableCar


def test_reliability_extremes():
    always = UnreliableCar("Always", 1000, reliability=100)
    never = UnreliableCar("Never", 1000, reliability=0)

    # Always should always move
    assert always.drive(10) == 10
    # Never should never move
    assert never.drive(10) == 0


def test_statistical_behaviour():
    """Statistical check: ~50% of 1km attempts should move for 50% reliability."""
    car = UnreliableCar("Fifty-Fifty", 1000, reliability=50)
    trials = 1000
    moved = 0
    for _ in range(trials):
        moved += 1 if car.drive(1) > 0 else 0
    # Expect roughly 50% within a reasonable margin (±10%)
    assert 0.4 * trials <= moved <= 0.6 * trials


if __name__ == "__main__":
    test_reliability_extremes()
    test_statistical_behaviour()
    print("All UnreliableCar tests passed.")
