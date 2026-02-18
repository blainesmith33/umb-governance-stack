from capabilities.registry import Capability

WINDOWS_CAPABILITIES = {
    Capability.BATTERY_STATUS: {
        "description": "Collect battery and power information",
        "commands": [
            "powercfg /batteryreport",
            "powercfg /energy",
        ],
    },

    Capability.SYSTEM_INTEGRITY: {
        "description": "Check Windows system integrity",
        "commands": [
            "sfc /scannow",
            "DISM /Online /Cleanup-Image /RestoreHealth",
        ],
    },
}
