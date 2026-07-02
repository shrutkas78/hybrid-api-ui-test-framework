"""Thin wrapper around requests.Session.

Base-URL handling, logging, timeouts and retries live here once, so
endpoint clients (e.g. BookingClient) stay small and declarative.
"""
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from utils.logger import get_logger


class BaseClient:
    def __init__(self, base_url: str, timeout: int = 30):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.log = get_logger(self.__class__.__name__)

        self.session = requests.Session()
        self.session.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )
        # Restful Booker runs on a free dyno that cold-starts, so the first
        # request can hit a gateway error. Retry those transparently.
        retry = Retry(
            total=2,
            backoff_factor=2,
            status_forcelist=(502, 503, 504),
            allowed_methods=frozenset({"GET", "POST", "PUT", "PATCH", "DELETE"}),
        )
        self.session.mount("https://", HTTPAdapter(max_retries=retry))

    # -- core ----------------------------------------------------------------
    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{path}"
        self.log.info("%s %s", method, url)
        response = self.session.request(method, url, timeout=self.timeout, **kwargs)
        self.log.info(
            "-> %s %s (%d ms)",
            response.status_code,
            response.reason,
            int(response.elapsed.total_seconds() * 1000),
        )
        return response

    # -- convenience verbs -----------------------------------------------------
    def get(self, path: str, **kwargs) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs) -> requests.Response:
        return self.request("PUT", path, **kwargs)

    def patch(self, path: str, **kwargs) -> requests.Response:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.request("DELETE", path, **kwargs)
