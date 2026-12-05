"""A tiny in-memory stand-in for a reminder API, to show why retries need idempotency.

Teaching code, not a real API. The point: if a request times out, the client cannot tell whether the
server saw it, so it sends it again. A POST that creates a record each time makes a duplicate. A PUT
to a client-chosen id replaces the same record, so the retry is harmless.
"""
from __future__ import annotations


class ReminderStore:
    def __init__(self) -> None:
        self.rows: dict[str, dict] = {}
        self._n = 0

    def post(self, payload: dict) -> tuple[int, str]:
        """Create a reminder; the server picks a new id every call."""
        self._n += 1
        rid = f"r{self._n}"
        self.rows[rid] = dict(payload)
        return 201, rid

    def put(self, rid: str, payload: dict) -> tuple[int, str]:
        """Create or replace the reminder at a client-chosen id."""
        status = 200 if rid in self.rows else 201
        self.rows[rid] = dict(payload)
        return status, rid


def simulate_retry(method: str, retries: int = 1) -> dict:
    """Send one 'remind patient P1 for appointment A9' request, then repeat it `retries` times as a client
    would after a timeout. Returns how many reminder records exist afterwards."""
    if method not in ("post", "put"):
        raise ValueError("method must be 'post' or 'put'")
    if retries < 0:
        raise ValueError("retries must be 0 or more")
    store = ReminderStore()
    payload = {"patient": "P1", "appointment": "A9", "channel": "sms"}
    for _ in range(retries + 1):
        if method == "post":
            store.post(payload)
        else:
            store.put("P1-A9-sms", payload)
    return {"method": method, "requests": retries + 1, "records": len(store.rows)}
