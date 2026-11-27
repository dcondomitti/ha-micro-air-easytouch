"""Constants for MicroAirEasyTouch parser"""
from homeassistant.components.climate import HVACMode

UUIDS = {
    "service":    '000000FF-0000-1000-8000-00805F9B34FB', #ro
    "passwordCmd": '0000DD01-0000-1000-8000-00805F9B34FB', #rw
    "jsonCmd":    '0000EE01-0000-1000-8000-00805F9B34FB', #rw
    "jsonReturn": '0000FF01-0000-1000-8000-00805F9B34FB',
    "unknown":    '00002a05-0000-1000-8000-00805f9b34fb',
}

# Map EasyTouch modes to Home Assistant HVAC modes
HA_MODE_TO_EASY_MODE = {
    HVACMode.OFF: 0,
    HVACMode.FAN_ONLY: 1,
    HVACMode.COOL: 2,
    HVACMode.HEAT: 4,
    HVACMode.DRY: 6,
    HVACMode.AUTO: 11,
}
EASY_MODE_TO_HA_MODE = {v: k for k, v in HA_MODE_TO_EASY_MODE.items()}

# The thermostat has more than one heating mode, one per heat source. Mode 4 is
# the one this integration has always written for "heat"; mode 5 is what a unit
# with a heat pump reports when its mode is set to Heat Pump (seen 2026-11-26 on
# an Airstream: mode_num 5, current_mode_num 5, heat_sp as the setpoint). Both
# are HVACMode.HEAT to Home Assistant. Without this, a zone in heat pump mode
# matched nothing and was reported as off.
EASY_HEAT_MODES = (4, 5)
EASY_MODE_TO_HA_MODE.update({mode: HVACMode.HEAT for mode in EASY_HEAT_MODES})

# The heat sources as climate presets, so Home Assistant can show and choose which
# one "heat" means. Mode 4 was confirmed as the furnace on the same Airstream
# (2026-11-26: selecting Furnace at the thermostat reported mode_num 4).
EASY_HEAT_PRESETS = {"Furnace": 4, "Heat pump": 5}
EASY_HEAT_PRESETS_REVERSE = {v: k for k, v in EASY_HEAT_PRESETS.items()}

# Fan mode mappings (general and mode-specific)
FAN_MODES_FULL = {
    "off": 0,
    "manualL": 1,
    "manualH": 2,
    "cycledL": 65,
    "cycledH": 66,
    "full auto": 128,
}
FAN_MODES_FAN_ONLY = {
    "off": 0,
    "low": 1,  # manualL
    "high": 2,  # manualH
}
FAN_MODES_REVERSE = {v: k for k, v in FAN_MODES_FULL.items()}