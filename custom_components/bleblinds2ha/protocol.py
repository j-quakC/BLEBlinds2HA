"""Protocol encoding and decoding for Tuiss Smartview BLE & 3L Smart Blinds BLE."""
from __future__ import annotations

import datetime
import logging

from .const import (
    CMD_TIMESTAMP_BASE,
    CMD_POSITION_PREFIX_TUISS,
    CMD_POSITION_PREFIX_3L,
    CMD_TIMER_CREATE_BASE,
    CMD_TIMER_CREATE_TYPE,
    PROTOCOL_3L,
    PROTOCOL_TUISS,
)

_LOGGER = logging.getLogger(__name__)


def hex_convert(user_percent: float, protocol : str = PROTOCOL_TUISS) -> str:
    """Convert the Home Assistant position percentage (0-100) to the BLE hex command."""
    match protocol:
        case _ if protocol == PROTOCOL_3L:
            # 3L tilt motors take a 1-byte angle from - to 180 degrees (0x00 to 0xB4)
            angle = int(round(max(0.0, min(100.0, float(user_percent))) * 1.8))
            return f"{CMD_POSITION_PREFIX_3L}{angle:02x}"

        case _ if protocol == PROTOCOL_TUISS:
            # Tuiss uses an inverted percentage (0=open, 100=closed)
            tuiss_percent = 100 - user_percent
        
            # Calculate the absolute position value (0-1000)
            total_val = int(round(tuiss_percent * 10))
        
            # Extract lower byte (position) and upper byte (group)
            position_value = total_val % 256
            group_value = total_val // 256
        
            # Format the position value as a two-character hex (e.g., 0A, FF)
            hex_val = f"{position_value:02x}"
            group_str = f"{group_value:02x}"
        
            # Build the final command
            return f"{CMD_POSITION_PREFIX_TUISS}{hex_val}{group_str}"

        case _:
            raise ValueError(f"Unsupported blind protocol: {protocol}")

def split_data(data: bytearray) -> list[int]:
    """Convert the byte response into a list of decimals."""
    return list(data)


def create_timer_command(index: str, days: list[str], time: str, position: float) -> str:
    """Create the hex command to program a timer slot."""
    # Convert days to bitmask
    day_map = {"sun": 1, "mon": 2, "tue": 4, "wed": 8, "thu": 16, "fri": 32, "sat": 64}
    day_bits = sum(day_map[day] for day in days if day in day_map)

    # Convert time to minutes since midnight
    time_parts = time.split(":")
    hours = int(time_parts[0])
    minutes = int(time_parts[1])

    # Convert position to fixed-point (e.g., multiply by 10)
    target_position_value = int(float(position) * 10)
    position_byte_1 = target_position_value % 256
    position_byte_2 = target_position_value // 256

    timer_index = int(index)

    hex_command = (
        f"{CMD_TIMER_CREATE_BASE}{timer_index:02x}{CMD_TIMER_CREATE_TYPE}"
        f"{day_bits:02x}{hours:02x}{minutes:02x}00"
        f"{position_byte_1:02x}{position_byte_2:02x}"
    )
    return hex_command


def build_timestamp_command(now: datetime.datetime) -> bytes:
    """Build the current timestamp command bytes."""
    timestamp_hex = (
        f"{CMD_TIMESTAMP_BASE}{now.year - 2000:02x}{now.month:02x}"
        f"{now.day:02x}{now.hour:02x}{now.minute:02x}{now.second:02x}"
    )
    return bytes.fromhex(timestamp_hex)

def resolve_favorite_position(
    raw_value: float,
    protocol: str = PROTOCOL_TUISS,
    unit: str | None = None,
) -> float:
    """Convert favorite position (degrees or percent) into a 0-100 HA percentage."""
    val = float(raw_value)
    if protocol == PROTOCOL_3L:
        effective_unit = unit or FAVORITE_UNIT_DEGREES
        if effective_unit == FAVORITE_UNIT_DEGREES:
            return round(
                (max(0.0, min(THREEL_MAX_ANGLE, val)) / THREEL_MAX_ANGLE) * 100.0, 1
            )
    return max(0.0, min(100.0, val))
