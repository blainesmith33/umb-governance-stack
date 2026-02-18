from capabilities.registry import Capability

# SteamOS (Steam Deck) is Arch-based and commonly has a read-only root unless disabled.
# These commands are chosen to be:
# - safe/read-only by default
# - not dependent on apt
# - useful on SteamOS
#
# Anything that mutates state should remain behind explicit approval + sudo allowance.

LINUX_STEAMOS_CAPABILITIES = {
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
        "description": "SteamOS-friendly power info / tuning (non-destructive by default)",
        "commands": [
            {
                "label": "Show current CPU frequency governor (if available)",
                "cmd": "command -v cpupower >/dev/null && cpupower frequency-info || true",
            },
            {
                "label": "Show current power profiles (if power-profiles-daemon is present)",
                "cmd": "command -v powerprofilesctl >/dev/null && powerprofilesctl get || true",
            },
            # NOTE: We intentionally do NOT try to install tlp on SteamOS:
            # - rootfs is often read-only
            # - SteamOS power management differs
            # If later you want an explicit "enable a known safe profile" we can add it.
        ],
    },

    Capability.SYSTEM_INTEGRITY: {
        "description": "SteamOS/Arch integrity checks (read-only)",
        "commands": [
            {
                "label": "List OS release info (identify SteamOS build)",
                "cmd": "cat /etc/os-release || true",
            },
            {
                "label": "Check for failed systemd units",
                "cmd": "systemctl --failed --no-pager || true",
            },
            {
                "label": "Scan journal for errors (current boot)",
                "cmd": "journalctl -b -p err..alert --no-pager | tail -n 200 || true",
            },
            {
                "label": "Verify installed packages (pacman -Qk) if available",
                "cmd": "command -v pacman >/dev/null && pacman -Qk 2>/dev/null | tail -n 200 || true",
            },
        ],
    },
}
