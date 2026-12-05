"""Data coordinator for Lotto Tracker US.

Fetches the two fixed NY Lottery feeds, validates them strictly, keeps the
last good values when a fetch fails, and tracks the "Prev Won" date.
"""
from __future__ import annotations

from datetime import timedelta, tzinfo
import logging
from typing import Any

import aiohttp

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import __version__ as HA_VERSION
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .const import (
    CONF_SCAN_INTERVAL,
    DATE_FORMAT,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
    DRAW_TIME_ZONE,
    GAME_POWERBALL,
    GAME_URLS,
    JACKPOT_GAMES,
    REQUEST_TIMEOUT,
    STORAGE_KEY,
    STORAGE_VERSION,
    WIN_DROP_RATIO,
)

_LOGGER = logging.getLogger(__name__)

# The NY feed did not respond to requests without this header in testing.
HEADERS = {
    "User-Agent": f"Mozilla/5.0 (compatible; HomeAssistant/{HA_VERSION})",
    "Accept": "application/json",
}


class InvalidFeedData(Exception):
    """The feed answered, but not in the expected shape."""


def _number(value: Any, field: str) -> int | float:
    """Return value if it is a real number (not bool), else raise."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise InvalidFeedData(f"{field} is not a number")
    return value


def _ball(value: Any) -> int:
    """Return a ball number from an int or a digit string, else raise."""
    if isinstance(value, bool):
        raise InvalidFeedData("ball is not a number")
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.strip().isdigit():
        return int(value)
    raise InvalidFeedData("ball is not a number")


def _date(ms: Any, field: str, tz: tzinfo) -> str:
    """Convert a millisecond timestamp to MM/DD/YYYY in Eastern time.

    The feed gives each draw as midnight Eastern on the draw date, so showing
    it in Eastern keeps the date right for users in every time zone.
    """
    seconds = _number(ms, field) / 1000
    return dt_util.utc_from_timestamp(seconds).astimezone(tz).strftime(DATE_FORMAT)


def parse_game(game: str, payload: Any, tz: tzinfo) -> dict[str, Any]:
    """Validate one feed and return the values the sensors show."""
    if not isinstance(payload, dict) or not isinstance(payload.get("data"), dict):
        raise InvalidFeedData("missing data")
    draws = payload["data"].get("draws")
    if not isinstance(draws, list) or not draws or not isinstance(draws[0], dict):
        raise InvalidFeedData("missing draws")

    # draws[0] is the upcoming draw: next draw time (and jackpot, cash value).
    upcoming = draws[0]

    # Newest draw that has results: winning numbers and draw time.
    finished = next(
        (d for d in draws if isinstance(d, dict) and isinstance(d.get("results"), list) and d["results"]),
        None,
    )
    if finished is None or not isinstance(finished["results"][0], dict):
        raise InvalidFeedData("missing results")
    result = finished["results"][0]
    primary = result.get("primary")
    secondary = result.get("secondary")
    if not isinstance(primary, list) or not primary:
        raise InvalidFeedData("missing primary numbers")
    if not isinstance(secondary, list) or not secondary:
        raise InvalidFeedData("missing special ball")
    numbers = ", ".join(str(_ball(n)) for n in primary)

    multiplier = None
    if game == GAME_POWERBALL and "multiplier" in result:
        multiplier = _ball(result["multiplier"])

    parsed: dict[str, Any] = {
        "numbers": f"{numbers} + {_ball(secondary[0])}",
        "multiplier": multiplier,
        "prev_draw": _date(finished.get("drawTime"), "drawTime", tz),
        "next_draw": _date(upcoming.get("drawTime"), "drawTime", tz),
    }

    if game in JACKPOT_GAMES:
        jackpots = upcoming.get("jackpots")
        if not isinstance(jackpots, list) or not jackpots or not isinstance(jackpots[0], dict):
            raise InvalidFeedData("missing jackpots")
        parsed["jackpot"] = _number(upcoming.get("estimatedJackpot"), "estimatedJackpot")
        parsed["cash_value"] = _number(jackpots[0].get("cashAmount"), "cashAmount")

    return parsed


class LottoCoordinator(DataUpdateCoordinator[dict[str, dict[str, Any] | None]]):
    """One coordinator for all three games."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        hours = entry.options.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL)
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(hours=hours),
        )
        self._session = async_get_clientsession(hass)
        self._store: Store[dict[str, Any]] = Store(hass, STORAGE_VERSION, STORAGE_KEY)
        self._saved: dict[str, dict[str, Any]] = {}
        self._failing: set[str] = set()
        self._tz: tzinfo = dt_util.UTC

    async def async_load(self) -> None:
        """Load the Eastern time zone and the saved Prev Won data per game."""
        tz = await dt_util.async_get_time_zone(DRAW_TIME_ZONE)
        if tz is None:
            raise UpdateFailed(f"Time zone {DRAW_TIME_ZONE} is not available")
        self._tz = tz
        stored = await self._store.async_load()
        if not isinstance(stored, dict):
            return
        for game in JACKPOT_GAMES:
            item = stored.get(game)
            if not isinstance(item, dict):
                continue
            clean: dict[str, Any] = {}
            prev = item.get("prev_jackpot")
            if isinstance(prev, (int, float)) and not isinstance(prev, bool):
                clean["prev_jackpot"] = prev
            if isinstance(item.get("prev_won"), str):
                clean["prev_won"] = item["prev_won"]
            self._saved[game] = clean

    async def _fetch(self, game: str) -> dict[str, Any]:
        """Fetch and parse one fixed URL. Response bodies are never logged."""
        async with self._session.get(
            GAME_URLS[game],
            headers=HEADERS,
            timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT),
            allow_redirects=False,
        ) as resp:
            if resp.status != 200:
                raise InvalidFeedData(f"HTTP status {resp.status}")
            payload = await resp.json()
        return parse_game(game, payload, self._tz)

    async def _async_update_data(self) -> dict[str, dict[str, Any] | None]:
        old = self.data or {}
        new: dict[str, dict[str, Any] | None] = {}
        changed = False

        for game in GAME_URLS:
            try:
                parsed = await self._fetch(game)
            except (aiohttp.ClientError, TimeoutError, ValueError, InvalidFeedData) as err:
                if game not in self._failing:
                    self._failing.add(game)
                    _LOGGER.warning(
                        "Could not update %s from the NY Lottery feed (%s: %s); keeping last values",
                        game, type(err).__name__, err,
                    )
                new[game] = old.get(game)
                continue

            if game in self._failing:
                self._failing.discard(game)
                _LOGGER.info("%s updates from the NY Lottery feed are working again", game)

            if game in JACKPOT_GAMES:
                saved = self._saved.setdefault(game, {})
                prev = saved.get("prev_jackpot")
                if prev is not None and parsed["jackpot"] < prev * WIN_DROP_RATIO:
                    saved["prev_won"] = parsed["prev_draw"]
                if prev != parsed["jackpot"]:
                    saved["prev_jackpot"] = parsed["jackpot"]
                    changed = True
                parsed["prev_won"] = saved.get("prev_won")
            new[game] = parsed

        if changed:
            await self._store.async_save(self._saved)

        if all(value is None for value in new.values()):
            raise UpdateFailed("No data received from the NY Lottery feed")
        return new
