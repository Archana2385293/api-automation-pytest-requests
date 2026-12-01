import logging

import requests

from utils.config import BASE_URL, TIMEOUT

log = logging.getLogger(__name__)


class ApiClient:
    """Thin wrapper over requests.Session so every call is logged and has a timeout."""

    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json; charset=UTF-8",
            # some public APIs reject the default python-requests user agent
            "User-Agent": "api-automation-pytest-requests/1.0",
        })

    def request(self, method, path, **kwargs):
        url = f"{self.base_url}{path}"
        kwargs.setdefault("timeout", TIMEOUT)
        response = self.session.request(method, url, **kwargs)
        log.info("%s %s -> %s (%.0f ms)", method, url, response.status_code,
                 response.elapsed.total_seconds() * 1000)
        return response

    def get(self, path, **kwargs):
        return self.request("GET", path, **kwargs)

    def post(self, path, payload=None, **kwargs):
        return self.request("POST", path, json=payload, **kwargs)

    def put(self, path, payload=None, **kwargs):
        return self.request("PUT", path, json=payload, **kwargs)

    def patch(self, path, payload=None, **kwargs):
        return self.request("PATCH", path, json=payload, **kwargs)

    def delete(self, path, **kwargs):
        return self.request("DELETE", path, **kwargs)

    def close(self):
        self.session.close()
