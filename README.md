# BLEBlinds2HA

This integration adds local Bluetooth Low Energy (BLE) control for **Tuiss SmartView** and **3L Smart Blinds** (including Blinds2Go wooden tilt blinds such as `WOOD50T`) in Home Assistant, providing a cloud-free alternative to the mobile apps. Forked from and building upon [pink88/Tuiss2HA](https://github.com/pink88/Tuiss2HA).

This integration allows you to operate one or more blinds, check battery status, set movement limits, set local timers, and control speeds (on supported models).

For best results, [ESPHome Bluetooth proxies](https://esphome.io/components/bluetooth_proxy.html) are strongly recommended over built-in Raspberry Pi / host Bluetooth adapters.

*This integration does not support RF control (used by the RF remote); for RF control you can use a device such as the [Sonoff RF Bridge](https://esphome.io/components/rf_bridge/).*

## Supported Hardware

- **Tuiss SmartView (`TS3000`, `TS5200`, `TS5300`, `TS2600`, `TS2900`, `TS5001`, `TS5101`)**: Roller and motorised blinds (including variable motor speeds on supported models).
- **3L Smart Blinds / Blinds2Go (`WOOD50T` and other `WOOD*` / `3L*` BLE tilt motors)**: Wooden Venetian tilt blinds (`0–180°` slat angle control, battery status, and limit calibration).

## Installation and Setup ##
*Note: Devices should be automatically discovered if they are in range of a Bluetooth adapter/proxy once you have completed steps 1-3. If your blinds are not discovered, they may be out of Bluetooth range. Please check that you can connect to them using their respective app from the exact location of your Bluetooth adapters, and adjust their positions accordingly. If they are still not discovered, you can add them manually by following the remaining steps below.*

1. Complete the setup of your blind in the relevant app.
2. Add the integration from the HACS marketplace ([instructions here](https://hacs.xyz/docs/configuration/basic)).
3. Restart Home Assistant if required.
4. Go to **Settings > Devices & Services**.
5. Click the **+ Add Integration** button.
6. Select **BLE Blinds** from the dropdown.
7. Enter the MAC address from the tag included with your blind, or written within the top bracket of the blind, close to where the battery is plugged in.
8. Give the blind a name.
9. Click **Submit**.

[![](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=j-quakC&repository=BLEBlinds2HA&category=Integration)

[![](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=bleblinds2ha)

## Configuration Options

From each blind's **Configure** menu you can set:

- **Favorite position & unit**: Set your favorite position in **Degrees (`0–180°`, default for 3L blinds)** or **Percent (`0–100%`)**.
- **Use favorite position for Open**: When enabled, pressing **Open** (or asking **Siri / HomeKit** to open the blind) moves directly to your Favorite Position instead of `100%`.
- **Reconnection attempts** & **Check position on restart**
- **Blind motor speed** (for supported Tuiss models: Standard, Comfort, Slow)
- **Limits**: Calibrate upper and lower motor limits with coarse movement and micro-step jog controls.
- **Battery check interval (days)** & **Delete all timers**

## Actions

All services are registered under the **`bleblinds2ha`** domain (e.g. `bleblinds2ha.get_battery_status`, `bleblinds2ha.get_blind_position`, `bleblinds2ha.set_blind_position`, `bleblinds2ha.simultaneous_blind_positioning`, `bleblinds2ha.save_preset`, `bleblinds2ha.apply_preset`, `bleblinds2ha.force_unlock`).
