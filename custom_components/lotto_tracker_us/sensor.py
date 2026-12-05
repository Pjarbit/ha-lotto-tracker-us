"""Sensors for Lotto Tracker US."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, GAME_NAMES, GAME_POWERBALL, JACKPOT_GAMES
from .coordinator import LottoCoordinator


def abbreviate(value: int | float) -> str:
    """Format an amount as "95.0 million" or "1.2 billion"."""
    if value >= 1_000_000_000:
        return f"{round(value / 1_000_000_000, 1)} billion"
    return f"{round(value / 1_000_000, 1)} million"


@dataclass(frozen=True, kw_only=True)
class LottoSensorDescription(SensorEntityDescription):
    """Describes one lotto sensor."""

    value_fn: Callable[[dict[str, Any]], Any]
    games: tuple[str, ...] = tuple(GAME_NAMES)


# Device name + sensor name gives the entity ID,
# e.g. "Powerball" + "Jackpot Current" -> sensor.powerball_jackpot_current
SENSORS: tuple[LottoSensorDescription, ...] = (
    LottoSensorDescription(
        key="jackpot_current",
        games=JACKPOT_GAMES,
        name="Jackpot Current",
        icon="mdi:currency-usd",
        native_unit_of_measurement="USD",
        value_fn=lambda d: d["jackpot"],
    ),
    LottoSensorDescription(
        key="jackpot_current_abbr",
        games=JACKPOT_GAMES,
        name="Jackpot Current Abbr",
        icon="mdi:currency-usd",
        value_fn=lambda d: abbreviate(d["jackpot"]),
    ),
    LottoSensorDescription(
        key="cash_value_current",
        games=JACKPOT_GAMES,
        name="Cash Value Current",
        icon="mdi:cash-multiple",
        native_unit_of_measurement="USD",
        value_fn=lambda d: d["cash_value"],
    ),
    LottoSensorDescription(
        key="cash_value_current_abbr",
        games=JACKPOT_GAMES,
        name="Cash Value Current Abbr",
        icon="mdi:currency-usd",
        value_fn=lambda d: abbreviate(d["cash_value"]),
    ),
    LottoSensorDescription(
        key="prev_numbers",
        name="Prev Numbers",
        icon="mdi:numeric",
        value_fn=lambda d: d["numbers"],
    ),
    LottoSensorDescription(
        key="prev_power_play",
        name="Prev Power Play",
        icon="mdi:multiplication",
        value_fn=lambda d: d["multiplier"],
        games=(GAME_POWERBALL,),
    ),
    LottoSensorDescription(
        key="prev_draw",
        name="Prev Draw",
        icon="mdi:calendar-check",
        value_fn=lambda d: d["prev_draw"],
    ),
    LottoSensorDescription(
        key="next_draw",
        name="Next Draw",
        icon="mdi:calendar-clock",
        value_fn=lambda d: d["next_draw"],
    ),
    LottoSensorDescription(
        key="prev_won",
        games=JACKPOT_GAMES,
        name="Prev Won",
        icon="mdi:trophy",
        value_fn=lambda d: d["prev_won"],
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Create the sensors for all three games."""
    coordinator: LottoCoordinator = entry.runtime_data
    async_add_entities(
        LottoSensor(coordinator, game, description)
        for game in GAME_NAMES
        for description in SENSORS
        if game in description.games
    )


class LottoSensor(CoordinatorEntity[LottoCoordinator], SensorEntity):
    """One value for one game."""

    _attr_has_entity_name = True
    entity_description: LottoSensorDescription

    def __init__(
        self,
        coordinator: LottoCoordinator,
        game: str,
        description: LottoSensorDescription,
    ) -> None:
        super().__init__(coordinator)
        self.entity_description = description
        self._game = game
        self._attr_unique_id = f"{DOMAIN}_{game}_{description.key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, game)},
            name=GAME_NAMES[game],
            entry_type=DeviceEntryType.SERVICE,
        )

    @property
    def available(self) -> bool:
        """Available once this game has had at least one good fetch."""
        return super().available and self.coordinator.data.get(self._game) is not None

    @property
    def native_value(self) -> Any:
        """Return the last good value for this game."""
        data = self.coordinator.data.get(self._game)
        return None if data is None else self.entity_description.value_fn(data)
