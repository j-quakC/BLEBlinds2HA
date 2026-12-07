"""Tuiss Smartview BLE blind subclass."""

from __future__ import annotations

from .base_blind import BaseBlind
from .const import (
    CMD_BATTERY_STATUS_TUISS,
    CONNECTION_MESSAGE_TUISS,
    PROTOCOL_TUISS,
)


class TuissBlind(BaseBlind):
    """Tuiss Smartview Blind implementation."""

    protocol: str = PROTOCOL_TUISS

    def _get_connection_message(self) -> str:
        """Return Tuiss connection handshake."""
        return CONNECTION_MESSAGE_TUISS
    
    def _get_battery_command(self) -> str:
        """Return Tuiss battery query command."""
        return CMD_BATTERY_STATUS_TUISS
    
    def _get_reactivate_command(self) -> str:
        """Return Tuiss reactivate command."""
        return CMD_BLIND_REACTIVATE_TUISS

    def _parse_position_from_d1(self, decimals: list[int]) -> float:
        """Parse Tuiss 0-1000 fixed-point position from D1 notification."""
        return (decimals[7] + (256 * decimals[8])) / 10

    def _parse_position_from_d2(self, decimals: list[int]) -> float:
        """Parse Tuiss position from D2 movement notification."""
        return float(decimals[6])
