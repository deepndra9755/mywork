
"""
Session 6: head_office_client.py

Ravi wants a loan to study in the USA. The branch communicates
with the head office to get exchange rates, submit applications,
and retry requests when the head office is busy.
"""

import json
import time
import httpx


BASE_URL = "http://127.0.0.1:8006"
KEY = "demo-key"


class AuthError(Exception):
    """401: the head office did not accept our key."""


class UnknownCurrencyError(Exception):
    """404: the head office has no rate for this pair of currencies."""


class BadApplicationError(Exception):
    """400: the head office could not accept the application as sent."""


class TooBusyError(Exception):
    """429 on every try: the head office stayed busy."""


def auth(key: str) -> dict[str, str]:
    """The header every request carries."""
    return {"Authorization": f"Bearer {key}"}


def parse_rate(text: str) -> float:
    """Convert JSON text into a dictionary and extract INR rate."""

    gotten = json.loads(text)

    return gotten["rate"]


def to_json(name: str, amount: float) -> str:
    """Convert application details into JSON string."""

    prepared = {
        "name": name,
        "amount": amount
    }

    return json.dumps(prepared)


def get_rate(base_url: str, key: str, frm: str, to: str) -> float:
    """Ask the head office for one exchange rate."""

    response = httpx.get(
        f"{base_url}/rates",
        params={"from": frm, "to": to},
        headers=auth(key)
    )

    if response.status_code == 401:
        raise AuthError("The head office did not accept our key")

    if response.status_code == 404:
        raise UnknownCurrencyError(response.json()["error"])
    response.raise_for_status()

    print("Response status:", response.status_code)
    print("Response text:", response.text)

    return parse_rate(response.text)




def submit_application(
    base_url: str,
    key: str,
    name: str,
    amount: float
) -> str:
    """Submit loan application and return application ID."""

    request_prepared = to_json(name, amount)

    headers = {
        **auth(key),
        "Content-Type": "application/json"
    }

    response = httpx.post(
        f"{base_url}/applications",
        content=request_prepared,
        headers=headers
    )

    if response.status_code == 401:
        raise AuthError("The head office did not accept our key")

    if response.status_code == 400:
        raise BadApplicationError(response.json()["error"])

    response.raise_for_status()

    data = response.json()

    return data["id"]


def get_with_retry(
    url: str,
    key: str,
    tries: int = 3
) -> dict:
    """GET URL. On 429, wait as long as Retry-After says, then retry."""

    for attempt in range(tries):

        response = httpx.get(
            url,
            headers=auth(key)
        )

        if response.status_code == 429:

            if attempt == tries - 1:
                raise TooBusyError("Head office stayed busy after all retries")

            retry_after = response.headers.get("Retry-After", "1")

            time.sleep(float(retry_after))

            continue

        if response.status_code == 401:
            raise AuthError("The head office did not accept our key")

        response.raise_for_status()

        return response.json()

    raise TooBusyError("Head office stayed busy")


if __name__ == "__main__":

    # Step 1: Get USD to INR exchange rate
    rate = get_rate(BASE_URL, KEY, "USD", "INR")

    print("1 USD =", rate, "INR")

    # Step 2: Calculate loan amount in INR
    loan_amount = round(20000 * rate)

    print("Ravi needs 20,000 USD =", loan_amount, "INR")

    # Step 3: Submit loan application
    app_id = submit_application(
        BASE_URL,
        KEY,
        "Ravi",
        loan_amount
    )

    print("Application sent:", app_id)

    # Step 4: Retry when head office is busy
    print(get_with_retry(f"{BASE_URL}/busy", KEY))
