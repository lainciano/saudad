#!/usr/bin/env python3
"""make_pills.py [--force]: gera a base das pílulas coloridas a partir dos simbólicos. Não sobrescreve grades existentes sem --force."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from saudad.pills import build, read_bits

ROOT = Path(__file__).resolve().parents[1]
SKIP = {"go-previous", "go-next", "go-up", "go-down", "arrow-up", "arrow-down", "arrow-left", "window-close",
        "list-add", "list-remove", "object-select", "utilities-terminal", "web-browser", "battery-good"}
GRAY = {"network-wireless-offline", "bluetooth-disabled", "notification-disabled", "audio-volume-muted",
        "microphone-sensitivity-muted", "video-display-disabled", "network-wired-disconnected", "network-vpn-disabled",
        "location-disabled", "edit-paste-disabled", "battery-empty", "battery-missing", "weather-severe-alert",
        "emblem-link-broken"}
RED = {"dialog-error", "system-shutdown", "system-log-out", "edit-delete", "edit-clear-all", "battery-caution"}
YEL = {"dialog-warning", "weather-clear", "display-brightness", "preferences-color", "applications-engineering",
       "weather-few-clouds", "weather-windy", "weather-humidity", "weather-overcast", "weather-showers",
       "weather-clear-night", "battery-low"}
GOLD = {"notification", "audio-x-generic", "applications-multimedia"}
GREEN = {"battery-full", "battery-good-charging", "input-gaming", "media-playback-start", "media-playback-pause",
         "media-playback-stop", "media-skip-forward", "media-skip-backward", "network-wireless-signal-good",
         "network-wireless-signal-ok", "network-wireless-signal-weak", "network-wireless-signal-none"}
DARK_GLYPH = {"dialog-warning", "applications-engineering", "preferences-color", "weather-humidity", "battery-low"}


def color_of(name: str) -> str:
    for table, col in ((GRAY, "gray"), (RED, "red"), (YEL, "yellow"), (GOLD, "gold"), (GREEN, "green")):
        if name in table:
            return col
    return "blue"


def main() -> None:
    force = "--force" in sys.argv
    n = 0
    for f in sorted((ROOT / "src/symbolic/24").glob("*/*.txt")):
        ctx, name = f.parent.name, f.stem
        if name in SKIP:
            continue
        for size in (16, 24, 32, 48):
            dest = ROOT / "src" / str(size) / ctx / f"{name}.txt"
            if dest.exists() and not force:
                continue
            src = ROOT / "src/symbolic" / ("16" if size == 16 else "24") / ctx / f"{name}.txt"
            rows = build(size, read_bits(src), color_of(name), "U" if name in DARK_GLYPH else "w")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text("\n".join(rows) + "\n")
            n += 1
    print(n, "grades escritas")


main()
