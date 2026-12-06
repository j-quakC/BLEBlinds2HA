"""3L / Blinds2Go BLE blind subclass."""

from __future__ import annotations

from .base_blind import BaseBlind
from .const import (
    CMD_BATTERY_STATUS_3L,
    CMD_BLIND_REACTIVATE_3L,
    CONNECTION_MESSAGE_3L,
    PROTOCOL_3L,
    THREEL_MAX_ANGLE,
)


class ThreeLBlind(BaseBlind):
    """3L Smart Blinds implementation."""

    protocol: str = PROTOCOL_3L

    def _get_connection_message(self) -> str:
        """Return 3L connection handshake."""
        return CONNECTION_MESSAGE_3L

    def _get_battery_command(self) -> str:
        """Return 3L battery query command."""
        return CMD_BATTERY_STATUS_3L

    def _get_reactivate_command(self) -> str:
        """Return 3L reactivate command."""
        return CMD_BLIND_REACTIVATE_3L

    def _parse_position_from_d1(self, decimals: list[int]) -> float:
        """Parse 3L 0-180 degree angle into 0-100% from D1 notification."""
        return round((decimals[6] / THREEL_MAX_ANGLE) * 100.0, 1)

    def _parse_position_from_d2(self, decimals: list[int]) -> float:
        """Parse 3L 0-180 degree angle into 0-100% from D2 movement notification."""
        return round((decimals[8] / THREEL_MAX_ANGLE) * 100.0, 1)
