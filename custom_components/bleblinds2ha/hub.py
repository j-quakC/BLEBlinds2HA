"""Tuiss Smartview and 3L Smart Blinds BLE Hub."""

from __future__ import annotations

from homeassistant.core import HomeAssistant

from .base_blind import BaseBlind
from .const import PROTOCOL_3L, PROTOCOL_TUISS
from .threel_blind import ThreeLBlind
from .tuiss_blind import TuissBlind


class Hub:
    """BLE Blinds hub."""

    manufacturer = "Tuiss / 3L Smart Blinds"

    def __init__(
        self,
        hass: HomeAssistant,
        host: str,
        name: str,
        protocol: str = PROTOCOL_TUISS,
    ) -> None:
        """Init hub with the matching protocol blind class."""
        self._host = host
        self._hass = hass
        self._name = name
        self._id = host
        self.protocol = protocol

        match protocol:
            case _ if protocol == PROTOCOL_3L:
                self.blinds: list[BaseBlind] = [
                    ThreeLBlind(self._host, self._name, self)
                ]
            case _:
                self.blinds: list[BaseBlind] = [
                    TuissBlind(self._host, self._name, self)
                ]

    @property
    def hub_id(self) -> str:
        """ID for hub."""
        return self._id

    @property
    def host(self) -> str:
        """Return the host address."""
        return self._host

    @property
    def name(self) -> str:
        """Return the hub name."""
        return self._name
