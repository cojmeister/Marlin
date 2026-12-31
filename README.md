# Ender 3 (Klipper): slicer profiles and printed parts

Companion to the `klipper-config` branch (Klipper/Moonraker config).

- `prusaslicer/`: PrusaSlicer 2.9.8 user presets (printer, print, filament,
  physical printer). Copy the folders into
  `~/Library/Application Support/PrusaSlicer/`. The printer profile's bed is
  limited to Y 216 to match `position_max` in printer.cfg.
- `imu-mount/`: MPU-6050 mounts for Klipper input shaping, modelled in Sculta
  (`npx -y sculta-3d`). `imu_bed_clamp.stl` (Y, bed front edge) and
  `imu_bracket_x.stl` (X, diagonal bar on two hotend-fan screws). See
  `imu-mount/design.md`; `./build.sh` rebuilds and checks every part. `v1/` is
  the superseded box design for a hole-less board.
