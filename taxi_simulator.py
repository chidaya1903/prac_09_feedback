"""Interactive Taxi Simulator using Taxi and SilverServiceTaxi."""
from __future__ import annotations

from typing import List

from taxi import Taxi
from silver_service_taxi import SilverServiceTaxi


MENU = "q)uit, c)hoose taxi, d)rive"


def main():
    print("Let's drive!")
    taxis: List[Taxi] = [
        Taxi("Prius", 100),
        SilverServiceTaxi("Limo", 100, 2),
        SilverServiceTaxi("Hummer", 200, 4),
    ]
    bill_to_date = 0.0
    current_taxi: Taxi | None = None

    while True:
        print(MENU)
        choice = input(">>> ").strip().lower()
        if choice == "q":
            break
        if choice == "c":
            current_taxi = choose_taxi(taxis)
        elif choice == "d":
            if current_taxi is None:
                print("You need to choose a taxi before you can drive")
            else:
                trip_cost = do_drive(current_taxi)
                bill_to_date += trip_cost
                print(f"Your {current_taxi.name} trip cost you ${trip_cost:.2f}")
        else:
            print("Invalid option")
        print(f"Bill to date: ${bill_to_date:.2f}")

    print(f"Total trip cost: ${bill_to_date:.2f}")
    print("Taxis are now:")
    list_taxis(taxis)


def choose_taxi(taxis: List[Taxi]) -> Taxi | None:
    """Display taxis, get a valid selection, return selected Taxi (or previous if invalid)."""
    print("Taxis available:")
    list_taxis(taxis)
    try:
        index = int(input("Choose taxi: "))
    except ValueError:
        print("Invalid taxi choice")
        return None
    if not 0 <= index < len(taxis):
        print("Invalid taxi choice")
        return None
    chosen = taxis[index]
    # Start a fresh fare when choosing
    chosen.start_fare()
    return chosen


def do_drive(taxi: Taxi) -> float:
    """Ask for distance, drive the given taxi, and return the trip cost."""
    try:
        distance = float(input("Drive how far? "))
    except ValueError:
        distance = 0.0
    taxi.drive(distance)
    return taxi.get_fare()


def list_taxis(taxis: List[Taxi]) -> None:
    for i, taxi in enumerate(taxis):
        print(f"{i} - {taxi}")


if __name__ == "__main__":
    main()
