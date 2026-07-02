"""Pydantic models = executable API contracts.

`Model.model_validate(response.json())` raises immediately if a field is
missing or has the wrong type, so schema drift fails tests loudly instead
of slipping past status-code-only assertions.
"""
from pydantic import BaseModel


class BookingDates(BaseModel):
    checkin: str
    checkout: str


class Booking(BaseModel):
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None


class BookingCreated(BaseModel):
    bookingid: int
    booking: Booking
