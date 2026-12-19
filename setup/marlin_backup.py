#!/usr/bin/env python3
"""Read-only Marlin settings dump: sends only M115, M503, M114.

Usage: ~/printer-backup/venv/bin/python marlin_backup.py [port]
Writes ~/printer-backup/marlin-settings-<date>.txt and a copy next to this script.
"""
import glob
import shutil
import sys
import time
from datetime import datetime
from pathlib import Path

import serial

# Only these commands are ever sent. Nothing that moves, heats or writes EEPROM.
READ_ONLY_COMMANDS = ("M115", "M503", "M114")
BAUDS = (115200, 250000)


def find_port():
    ports = sorted(glob.glob("/dev/cu.usbmodem*") + glob.glob("/dev/cu.usbserial-*"))
    if not ports:
        sys.exit("No /dev/cu.usbmodem* or /dev/cu.usbserial-* port found. Is the printer plugged in?")
    if len(ports) > 1:
        print(f"Several ports found, using the first: {ports}")
    return ports[0]


def read_for(ser, seconds):
    out, end = [], time.time() + seconds
    while time.time() < end:
        line = ser.readline()
        if line:
            out.append(line.decode(errors="replace").rstrip("\r\n"))
            end = max(end, time.time() + 0.5)
    return out


def send(ser, cmd, timeout=15):
    assert cmd in READ_ONLY_COMMANDS, cmd
    ser.reset_input_buffer()
    ser.write((cmd + "\n").encode())
    ser.flush()
    lines, end = [], time.time() + timeout
    while time.time() < end:
        raw = ser.readline()
        if not raw:
            continue
        line = raw.decode(errors="replace").rstrip("\r\n")
        lines.append(line)
        if line.strip() == "ok" or line.startswith("ok "):
            return lines, True
    return lines, False


def main():
    port = sys.argv[1] if len(sys.argv) > 1 else find_port()
    for baud in BAUDS:
        print(f"Opening {port} at {baud}...")
        with serial.Serial(port, baud, timeout=1) as ser:
            time.sleep(0.2)
            banner = read_for(ser, 5)  # board may reset on connect
            m115, ok = send(ser, "M115")
            if not ok or not any("FIRMWARE_NAME" in l for l in m115):
                print(f"No valid M115 reply at {baud}.")
                continue
            m503, ok503 = send(ser, "M503", timeout=20)
            m114, ok114 = send(ser, "M114")
            break
    else:
        sys.exit("Printer did not respond at any baud rate.")

    stamp = datetime.now()
    text = [
        f"# Marlin settings backup  {stamp.isoformat(timespec='seconds')}",
        f"# Port: {port}  Baud: {baud}",
        f"# Commands sent: {', '.join(READ_ONLY_COMMANDS)} (read-only)",
        "", "===== Startup banner =====", *banner,
        "", "===== M115 =====", *m115,
        "", "===== M503 =====" + ("" if ok503 else "  (WARNING: no 'ok' received)"), *m503,
        "", "===== M114 =====" + ("" if ok114 else "  (WARNING: no 'ok' received)"), *m114, "",
    ]
    dest = Path.home() / "printer-backup" / f"marlin-settings-{stamp:%Y-%m-%d}.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(text))
    copy = Path(__file__).resolve().parent / dest.name
    shutil.copy2(dest, copy)
    print("\n".join(text))
    print(f"Saved: {dest}\nCopy:  {copy}")


if __name__ == "__main__":
    main()
