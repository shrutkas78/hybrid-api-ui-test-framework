"""Test-data builders.

Factories beat static JSON files here: every run gets unique data, so
tests never collide on identical records — a prerequisite for running
the suite in parallel with pytest-xdist.
"""
from datetime import timedelta

from faker import Faker

fake = Faker()


def booking_payload(**overrides) -> dict:
    """A valid Restful Booker payload; pass kwargs to pin specific fields."""
    checkin = fake.date_between(start_date="+1d", end_date="+30d")
    checkout = checkin + timedelta(days=fake.random_int(min=1, max=14))
    payload = {
        "firstname": fake.first_name(),
        "lastname": fake.last_name(),
        "totalprice": fake.random_int(min=50, max=2000),
        "depositpaid": fake.boolean(),
        "bookingdates": {
            "checkin": checkin.isoformat(),
            "checkout": checkout.isoformat(),
        },
        "additionalneeds": fake.random_element(
            ["Breakfast", "Late checkout", "Extra pillows"]
        ),
    }
    payload.update(overrides)
    return payload


def checkout_customer() -> dict:
    """Customer details for the Sauce Demo checkout form."""
    return {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "postal_code": fake.postcode(),
    }
