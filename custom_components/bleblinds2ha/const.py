"""Constants for the BLEBlinds2HA integration."""

# name for the integration.
DOMAIN = "bleblinds2ha"

CONF_BLIND_HOST = "host"
CONF_BLIND_NAME = "name"
CONF_PROTOCOL = "protocol"

PROTOCOL_TUISS = "tuiss"
PROTOCOL_3L = "3l"
PROTOCOL_LIST = [PROTOCOL_TUISS, PROTOCOL_3L]

SPEED_CONTROL_SUPPORTED_MODELS = ["TS5200","TS5101","TS5001","TS2600"]

TIMEOUT_SECONDS = 120
TRAVERSAL_UPDATE_THRESHOLD = 5
BLIND_NOTIFY_CHARACTERISTIC = "00010304-0405-0607-0809-0a0b0c0d1910"
UUID = "00010405-0405-0607-0809-0a0b0c0d1910"

# Protocol-specific Connection & Reactivation Commands
CONNECTION_MESSAGE_TUISS = "ff03030303787878787878"
CONNECTION_MESSAGE_3L = "ff03030303010203040506"

CMD_BLIND_REACTIVATE_TUISS = "ff02020202787878787878"
CMD_BLIND_REACTIVATE_3L = "ff02020202010203040506"

# Shared BLE Protocol Commands
INITIALIZATION_MESSAGE = "ff78ea41d10301"
CMD_HEARTBEAT = "ff010101010101"
CMD_STOP = "ff78ea415f0301"
CMD_SPEED_STANDARD = "ff78ea41f202"
CMD_SPEED_COMFORT = "ff78ea41f201"
CMD_SPEED_SLOW = "ff78ea41f200"
CMD_LIMITS_INIT_2 = "ff78ea41210301"
CMD_LIMITS_STEP_UP = "ff78ea41220301"
CMD_LIMITS_STEP_DOWN = "ff78ea41230301"
CMD_LIMITS_MOVE_UP = "ff78ea41cf0301"
CMD_LIMITS_MOVE_DOWN = "ff78ea411f0301"
CMD_LIMITS_SET = "ff78ea41410301"
CMD_TIMER_REQUEST = "ff78ea4104"
CMD_TIMESTAMP_BASE = "ff78ea410200"
CMD_TIMER_DELETE_BASE = "ff78ea410301"
CMD_TIMER_RESET = "ff04040404"
CMD_TIMER_CREATE_BASE = "ff78ea410300"
CMD_TIMER_CREATE_TYPE = "b23f"

# Protocol-specific Commands
CMD_BATTERY_STATUS_TUISS = "ff78ea41f00301"
CMD_BATTERY_STATUS_3L = "ff78ea41e30301"
CMD_STATUS_3L = "ff78ea4105"
CMD_POSITION_PREFIX_TUISS = "ff78ea41bf03"
CMD_POSITION_PREFIX_3L = "ff78ea41f904"

# Notification Opcode & Angle Scaling Constants
NOTIFY_OPCODE_STATUS = 209          # 0xD1
NOTIFY_OPCODE_MOVE_COMPLETE = 210   # 0xD2
BATTERY_LOW_THRESHOLD = 10          # 0x0A
THREEL_MAX_ANGLE = 180.0            # 0xB4 (0-180 degrees)

OPT_RESTART_POSITION = "blind_restart_position"
DEFAULT_RESTART_POSITION = False

OPT_RESTART_ATTEMPTS = "blind_restart_attempts"
DEFAULT_RESTART_ATTEMPTS = 4

#Start uo constants
STARTUP_MAX_CONCURRENT = 2
STARTUP_FETCH_TIMEOUT = 45.0
STARTUP_FETCH_ATTEMPTS = 5

OPT_BLIND_SPEED = "blind_speed"
DEFAULT_BLIND_SPEED = "Standard"
BLIND_SPEED_LIST = ["Standard", "Comfort", "Slow"]

OPT_FAVORITE_POSITION = "blind_favorite_position"
OPT_FAVORITE_UNIT = "blind_favorite_unit"
FAVORITE_UNIT_PERCENT = "percent"
FAVORITE_UNIT_DEGREES = "degrees"
DEFAULT_FAVORITE_POSITION_DEGREES = 90
DEFAULT_FAVORITE_POSITION = 50

OPT_USE_FAVORITE_FOR_OPEN = "use_favorite_for_open"
DEFAULT_USE_FAVORITE_FOR_OPEN = False

#Exceptions
OPT_BATTERY_CHECK_DAYS = "blind_battery_check_days"
DEFAULT_BATTERY_CHECK_DAYS = 0

class CannotConnect(Exception):
    """Error to indicate we cannot connect."""


class InvalidHost(Exception):
    """Error to indicate there is an invalid hostname."""


class InvalidName(Exception):
    """Error to indicate there is an invalid device name."""


class DeviceNotFound(Exception):
    """Error to indicate the device is not found."""


class ConnectionTimeout(Exception):
    """Error to indicate a connection timeout."""


class NoConnectableBluetoothAdapter(Exception):
    """Error to indicate no Bluetooth adapter can connect (e.g. Shelly is passive-only)."""
