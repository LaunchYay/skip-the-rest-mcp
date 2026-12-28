"""One question to the public API of Skip The Rest. The address is fixed; only the question changes."""
import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

SITE = "https://skiptherest.com"


class SkipTheRestError(Exception):
    """A reason that can be shown to the user."""


def ask(path: str, **params: Any) -> dict[str, Any]:
    query = urllib.parse.urlencode(
        {k: v for k, v in params.items() if v not in (None, "", [])}, doseq=True)
    request = urllib.request.Request(f"{SITE}/api/{path}?{query}", headers={
        "Accept": "application/json", "User-Agent": "skip-the-rest-dify/0.1.0"})
    try:
        with urllib.request.urlopen(request, timeout=30) as answer:
            data = json.load(answer)
    except urllib.error.HTTPError as error:
        if error.code == 429:
            raise SkipTheRestError("Too many questions in one minute. Wait a moment and ask again.") from None
        try:
            data = json.loads(error.read().decode("utf-8", "replace"))
        except ValueError:
            data = {}
        raise SkipTheRestError(reason(data) or f"Skip The Rest answered with an error ({error.code}).") from None
    except (urllib.error.URLError, OSError):
        raise SkipTheRestError("Skip The Rest could not be reached. Try again in a moment.") from None
    except ValueError:
        raise SkipTheRestError("Skip The Rest sent an answer that could not be read.") from None
    if not isinstance(data, dict):
        raise SkipTheRestError("Skip The Rest sent an answer that could not be read.")
    if data.get("error"):
        raise SkipTheRestError(reason(data))
    return data


def reason(data: Any) -> str:
    error = data.get("error") if isinstance(data, dict) else ""
    if isinstance(error, dict):
        error = error.get("message") or ""
    # The API's sentence goes on about its own tool for handing one in; this plugin has none.
    return str(error or "").split(" submit takes ")[0]


def people(value: Any) -> int | None:
    """A whole number of people, or nothing when none was given."""
    if value in (None, ""):
        return None
    number = int(float(value))
    if number < 1:
        raise SkipTheRestError("Give a number of people of 1 or more.")
    return number


def cost_lines(name: str, costs: dict[str, Any] | None) -> list[str]:
    """What it costs, the plan, and where and when that was seen."""
    if not costs:
        return [f"{name}: no price found on the maker's site. Ask the maker."]
    plan = f" ({costs['plan']})" if costs.get("plan") else ""
    lines = [f"{name}: {costs.get('says') or 'no sum'}{plan}"]
    done = set()
    for seen in costs.get("seen_at") or []:
        key = (seen.get("page"), seen.get("seen"))
        if seen.get("page") and key not in done:
            done.add(key)
            lines.append(f"  price seen on {seen['page']} on {seen.get('seen')}")
    return lines
