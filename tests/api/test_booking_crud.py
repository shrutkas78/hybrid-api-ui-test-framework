import pytest

from api.models import Booking, BookingCreated
from utils.data_factory import booking_payload

pytestmark = pytest.mark.api


@pytest.fixture
def created_booking(booking_client):
    """Arrange: create a booking. Teardown: delete it (test isolation)."""
    payload = booking_payload()
    response = booking_client.create_booking(payload)
    assert response.status_code == 200, response.text
    created = BookingCreated.model_validate(response.json())
    yield created, payload
    booking_client.delete_booking(created.bookingid)


class TestBookingCrud:
    @pytest.mark.smoke
    def test_service_is_up(self, booking_client):
        assert booking_client.ping().status_code == 201

    @pytest.mark.smoke
    def test_create_booking_returns_matching_record(self, created_booking):
        created, payload = created_booking
        # Pydantic validated the schema; now check the values round-tripped.
        assert created.booking == Booking.model_validate(payload)

    def test_get_booking_by_id(self, booking_client, created_booking):
        created, payload = created_booking
        response = booking_client.get_booking(created.bookingid)
        assert response.status_code == 200
        assert Booking.model_validate(response.json()) == Booking.model_validate(payload)

    def test_created_booking_appears_in_search(self, booking_client, created_booking):
        created, payload = created_booking
        response = booking_client.get_booking_ids(
            firstname=payload["firstname"], lastname=payload["lastname"]
        )
        assert response.status_code == 200
        assert created.bookingid in [row["bookingid"] for row in response.json()]

    @pytest.mark.regression
    def test_full_update_replaces_booking(self, booking_client, created_booking):
        created, _ = created_booking
        new_payload = booking_payload(firstname="Updated")
        response = booking_client.update_booking(created.bookingid, new_payload)
        assert response.status_code == 200
        assert Booking.model_validate(response.json()) == Booking.model_validate(new_payload)

    @pytest.mark.regression
    def test_partial_update_changes_only_given_fields(self, booking_client, created_booking):
        created, payload = created_booking
        response = booking_client.partial_update_booking(created.bookingid, {"totalprice": 9999})
        assert response.status_code == 200
        updated = Booking.model_validate(response.json())
        assert updated.totalprice == 9999
        assert updated.firstname == payload["firstname"]  # untouched field preserved

    def test_delete_booking_removes_it(self, booking_client):
        # This test owns its own record because it destroys it.
        response = booking_client.create_booking(booking_payload())
        booking_id = BookingCreated.model_validate(response.json()).bookingid

        assert booking_client.delete_booking(booking_id).status_code == 201  # documented quirk
        assert booking_client.get_booking(booking_id).status_code == 404
