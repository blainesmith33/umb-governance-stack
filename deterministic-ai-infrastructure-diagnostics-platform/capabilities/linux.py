from capabilities.registry import Capability

LINUX_CAPABILITIES = {
    Capability.BATTERY_STATUS: {
        "description": "Collect battery and power information",
        "commands": [
            {
                "label": "Collect detailed power and battery report (upower)",
                "cmd": "upower -d",
            },
            {
                "label": "Collect battery status via ACPI (if installed)",
                "cmd": "command -v acpi >/dev/null && acpi -V || true",
            },
        ],
    },

    Capability.POWER_TUNING: {
        "description": "Enable safe power management defaults",
        "commands": [
            {
                "label": "Install TLP power management tools (if missing)",
                "cmd": "command -v tlp >/dev/null || sudo apt install -y tlp",
            },
            {
                "label": "Enable TLP service at system startup",
                "cmd": "sudo systemctl enable tlp",
            },
            {
                "label": "Start TLP power management service now",
                "cmd": "sudo systemctl start tlp",
            },
        ],
    },

    Capability.SYSTEM_INTEGRITY: {
        "description": "Check system package integrity",
        "commands": [
            {
                "label": "Update package index",
                "cmd": "sudo apt update",
            },
            {
                "label": "Install package integrity checker (debsums)",
                "cmd": "sudo apt -y install debsums",
            },
            {
                "label": "Verify installed packages for corruption (debsums)",
                "cmd": "sudo debsums -s || true",
            },
        ],
    },
}
