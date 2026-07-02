"""Endpoint client for https://restful-booker.herokuapp.com."""
import requests

from api.base_client import BaseClient


class BookingClient(BaseClient):
    def __init__(self, base_url: str, username: str, password: str, timeout: int = 30):
        super().__init__(base_url, timeout)
        self._username = username
        self._password = password
        self._token: str | None = None

    # -- auth ------------------------------------------------------------------
    def authenticate(self) -> str:
        response = self.post(
            "/auth", json={"username": self._username, "password": self._password}
        )
        response.raise_for_status()
        self._token = response.json()["token"]
        return self._token

    @property
    def _auth_headers(self) -> dict:
        if self._token is None:
            self.authenticate()
        return {"Cookie": f"token={self._token}"}

    # -- endpoints ---------------------------------------------------------------
    def ping(self) -> requests.Response:
        return self.get("/ping")

    def create_booking(self, payload: dict) -> requests.Response:
        return self.post("/booking", json=payload)

    def get_booking(self, booking_id: int) -> requests.Response:
        return self.get(f"/booking/{booking_id}")

    def get_booking_ids(self, **params) -> requests.Response:
        return self.get("/booking", params=params or None)

    def update_booking(self, booking_id: int, payload: dict) -> requests.Response:
        return self.put(f"/booking/{booking_id}", json=payload, headers=self._auth_headers)

    def partial_update_booking(self, booking_id: int, payload: dict) -> requests.Response:
        return self.patch(f"/booking/{booking_id}", json=payload, headers=self._auth_headers)

    def delete_booking(self, booking_id: int) -> requests.Response:
        return self.delete(f"/booking/{booking_id}", headers=self._auth_headers)
