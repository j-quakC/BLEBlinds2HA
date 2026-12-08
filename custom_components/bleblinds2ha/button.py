from __future__ import annotations

import logging

from homeassistant.components.button import ButtonDeviceClass, ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EntityCategory, Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    DOMAIN,
    PROTOCOL_TUISS,
    PROTOCOL_3L,
    OPT_FAVORITE_POSITION,
    DEFAULT_FAVORITE_POSITION,
    DEFAULT_FAVORITE_POSITION_DEGREES,
    OPT_FAVORITE_UNIT,
)
from .protocol import resolve_favorite_position
from .hub import Hub
from .base_blind import BaseBlind

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the button entities."""
    hub: Hub = hass.data[DOMAIN][config_entry.entry_id]
    async_add_entities(
        [
            entity
            for blind in hub.blinds
            for entity in (
                BlindFavoritePositionButton(blind, config_entry),
                BlindIdentifyButton(blind),
            )
        ]
    )


class BlindFavoritePositionButton(ButtonEntity):
    """'Go to Favorite Position' button."""

    _attr_has_entity_name = True

    def __init__(self, blind: BaseBlind, config_entry: ConfigEntry) -> None:
        """Initialize the button."""
        self.blind = blind
        self.config_entry = config_entry
        self._attr_unique_id = f"{self.blind.blind_id}_favorite_position"
        self._attr_name = "Go to Favorite Position"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, self.blind.blind_id)},
            name=self.blind.name,
            manufacturer=self.blind.hub.manufacturer,
            model=self.blind.model,
        )

    async def async_press(self) -> None:
        """Handle the button press by calling the cover's set_position service."""
        blind_proto = getattr(self.blind, "protocol", PROTOCOL_TUISS)
        default_fav = (
            DEFAULT_FAVORITE_POSITION_DEGREES
            if blind_proto == PROTOCOL_3L
            else DEFAULT_FAVORITE_POSITION
        )
        favorite_position = resolve_favorite_position(
            self.config_entry.options.get(OPT_FAVORITE_POSITION, default_fav),
            protocol=blind_proto,
            unit=self.config_entry.options.get(OPT_FAVORITE_UNIT),
        )
        _LOGGER.info(
            "Moving blind %s to favorite position %s%%",
            self.blind.name,
            favorite_position,
        )

        # Find the cover entity and call its service
        ent_reg = er.async_get(self.hass)
        cover_unique_id = f"{self.blind.blind_id}_cover"
        cover_entity_id = ent_reg.async_get_entity_id(
            Platform.COVER, DOMAIN, cover_unique_id
        )

        if cover_entity_id:
            await self.hass.services.async_call(
                "cover",
                "set_cover_position",
                {
                    "entity_id": cover_entity_id,
                    "position": favorite_position,
                },
                blocking=False,
            )
        else:
            _LOGGER.warning(
                "Could not find cover entity for blind %s to set favorite position",
                self.blind.name,
            ) 
class BlindIdentifyButton(ButtonEntity):
    """Diagnostic 'Identify' button that pulses the blind motor."""

    _attr_has_entity_name = True
    _attr_device_class = ButtonDeviceClass.IDENTIFY
    _attr_entity_category = EntityCategory.DIAGNOSTIC

    def __init__(self, blind: BaseBlind) -> None:
        """Initialize the identify button."""
        self.blind = blind
        self._attr_unique_id = f"{self.blind.blind_id}_identify"
        self._attr_name = "Identify"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, self.blind.blind_id)},
            name=self.blind.name,
            manufacturer=self.blind.hub.manufacturer,
            model=self.blind.model,
        )

    async def async_press(self) -> None:
        """Toggle a 15-second identify wiggle on a single BLE connection."""
        is_running = (
            self.blind._identify_task is not None
            and not self.blind._identify_task.done()
        )
        if is_running:
            await self.blind.stop_identify()
        else:
            await self.blind.start_identify(duration_seconds=15)
