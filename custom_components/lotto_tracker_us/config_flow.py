"""Config and options flow for Lotto Tracker US.

Both flows ask one thing: the refresh interval. Home Assistant itself
restricts config and options flows to administrators.
"""
from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers.selector import (
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
)

from .const import CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL, DOMAIN, INTERVAL_OPTIONS


def _schema(current: int) -> vol.Schema:
    return vol.Schema(
        {
            vol.Required(CONF_SCAN_INTERVAL, default=str(current)): SelectSelector(
                SelectSelectorConfig(
                    options=[str(hours) for hours in INTERVAL_OPTIONS],
                    mode=SelectSelectorMode.DROPDOWN,
                    translation_key=CONF_SCAN_INTERVAL,
                )
            )
        }
    )


def _hours(user_input: dict[str, Any]) -> int:
    hours = int(user_input[CONF_SCAN_INTERVAL])
    return hours if hours in INTERVAL_OPTIONS else DEFAULT_SCAN_INTERVAL


class UsLottoTrackerConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Set up Lotto Tracker US (one instance only)."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None):
        """Ask for the refresh interval."""
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")
        if user_input is not None:
            return self.async_create_entry(
                title="Lotto Tracker US",
                data={},
                options={CONF_SCAN_INTERVAL: _hours(user_input)},
            )
        return self.async_show_form(step_id="user", data_schema=_schema(DEFAULT_SCAN_INTERVAL))

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: config_entries.ConfigEntry):
        """Return the options flow."""
        return UsLottoTrackerOptionsFlow()


class UsLottoTrackerOptionsFlow(config_entries.OptionsFlow):
    """Change the refresh interval later (Configure link)."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None):
        """Ask for the refresh interval."""
        if user_input is not None:
            return self.async_create_entry(data={CONF_SCAN_INTERVAL: _hours(user_input)})
        current = self.config_entry.options.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL)
        return self.async_show_form(step_id="init", data_schema=_schema(current))
