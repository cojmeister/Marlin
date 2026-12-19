# Ender 3 (SKR Mini E3 V2.0 + BLTouch) — Marlin → Klipper setup files

Klipper ignores this folder; it is here so everything is backed up with the config.

| File | What it is |
|---|---|
| `marlin-settings-2026-12-19.txt` | Raw `M115`/`M503`/`M114` dump of the old Marlin 2.1.1 firmware (source: github.com/cojmeister/Marlin, branch `myMarlin2.1.x`) |
| `klipper-values-from-marlin.md` | Marlin → Klipper value mapping. Values tuned since: `rotation_distance` 33.377 (measured), PID re-tuned, bltouch `z_offset` 0.315 (see printer.cfg) |
| `marlin_backup.py` | Read-only Marlin settings dump script (pyserial) |
| `power_watch.py` | Power/heater/USB watcher, started at boot by cron (`@reboot`), logs to `~/printer_data/logs/power-watch.log` |
| `make_first_layer_test.py` | Generates a 60×60 mm single-layer PLA test square using `PRINT_START`/`PRINT_END` |
| `prusaslicer/` | PrusaSlicer 2.9.x printer profile (`printer/`) and physical printer (`physical_printer/`) for this machine |

## Recovery after an emergency stop during homing/probing
Klipper's G28 can deadlock after an e-stop. Restart the service first, then the firmware:
1. `POST /machine/services/restart?service=klipper` (Mainsail: power menu → restart Klipper service)
2. `FIRMWARE_RESTART`

## Pi host MCU (`[mcu rpi]`, for the I2C accelerometer)
Installed as `/usr/local/bin/klipper_mcu` + `klipper-mcu.service`. Its build config is `klipper-host-mcu.config`.
**After every Klipper update, rebuild it** (or Klipper refuses to start with a version mismatch):
```
cd ~/klipper
cp ~/printer_data/config/setup/klipper-host-mcu.config .config.rpi
make KCONFIG_CONFIG=.config.rpi OUT=out_rpi/ olddefconfig && make KCONFIG_CONFIG=.config.rpi OUT=out_rpi/ -j4
sudo systemctl stop klipper-mcu && sudo cp out_rpi/klipper.elf /usr/local/bin/klipper_mcu && sudo systemctl start klipper-mcu
rm -rf out_rpi .config.rpi*
```
The board itself (SKR Mini E3 V2) also needs re-flashing after Klipper updates: build with `~/klipper/.config`, copy `out/klipper.bin` to the SD card as `firmware.bin`.
