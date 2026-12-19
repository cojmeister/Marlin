# Marlin → Klipper values (from marlin-settings-2026-12-19.txt)

Firmware on board: Marlin 2.1.1 (custom build, Oct 11 2022), MACHINE_TYPE Ender-3, BLTouch/ABL enabled.

| Marlin | Value | Klipper |
|---|---|---|
| M92 X/Y | 80 steps/mm | `rotation_distance: 40` |
| M92 Z | 400 steps/mm | `rotation_distance: 8` |
| M92 E | 93 steps/mm | `rotation_distance: 34.409` (3200 / 93) |
| M203 X/Y/Z/E | 500 / 500 / 10 / 60 mm/s | `max_z_velocity: 10`; extruder `max_extrude_only_velocity: 60` |
| M201 X/Y/Z/E | 500 / 500 / 100 / 5000 mm/s² | `max_accel: 500`; `max_z_accel: 100`; `max_extrude_only_accel: 5000` |
| M204 P/R/T | 500 / 500 / 500 | covered by `max_accel: 500` |
| M205 J | 0.08 junction deviation | `square_corner_velocity: 9.8` (≈ sqrt(0.08·500/(√2−1))) |
| M301 hotend PID | P21.73 I1.54 D76.55 | `control: pid`, `pid_Kp: 21.73`, `pid_Ki: 1.54`, `pid_Kd: 76.55` |
| M304 bed PID | not present: bed was bang-bang | `control: watermark`, or run `PID_CALIBRATE HEATER=heater_bed TARGET=60` |
| M851 probe offset | X-48 Y-10 Z-0.445 | `[bltouch] x_offset: -48`, `y_offset: -10`, `z_offset: 0.445` (Klipper's sign is the opposite of Marlin's); re-check with `PROBE_CALIBRATE` |
| M420 | S0 (off), fade Z10, 5×5 mesh | `[bed_mesh] fade_end: 10`, `probe_count: 5,5`; re-probe with `BED_MESH_CALIBRATE` (Marlin mesh not importable) |
| M906 | X290 Y290 Z580 E650 mA | `run_current: 0.29 / 0.29 / 0.58 / 0.65` (X/Y look low vs. typical 0.58) |
| M569 S1 | stealthChop on all axes | `stealthchop_threshold: 999999` |
| M900 | K0 | `pressure_advance: 0` (tune later) |
| Bed size | 235 × 235 × 250 | `position_max: 235 / 235 / 250` |
