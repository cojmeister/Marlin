#!/bin/sh
# Rebuild and verify every IMU-mount v2 part. Each script include()s
# params.sculta (and the assemblies include the board and the part).
# Any failing assert makes `sculta eval --strict` exit non-zero and stops this.
set -eu
cd "$(dirname "$0")"
run() { # run <label> <file.sculta> <sculta eval args...>
  label=$1; f=$2; shift 2
  echo "== $label"
  if ! out=$(npx -y sculta-3d eval --strict "$@" "$f" 2>&1); then
    echo "$out" | grep -v '^query'; echo "FAILED: $label"; exit 1
  fi
  echo "$out" | grep -E '^(OK|ERR|- |lint|wrote|exported)' || true
}
Q="--view quad --size 1000"
run clamp       imu_bed_clamp.sculta        --critique --profile print --out imu_bed_clamp.stl --render imu_bed_clamp.png $Q
run bracket     imu_bracket_x.sculta        --critique --profile print --out imu_bracket_x.stl --render imu_bracket_x.png $Q
run board       imu_board.sculta
run clamp-asm   imu_clamp_assembly.sculta   --scene --render imu_clamp_assembly.png $Q
run bracket-asm imu_bracket_assembly.sculta --scene --render imu_bracket_assembly.png $Q
# section views through boss B (x=+5.5); MCP render mode, the CLI has no --mode flag
node section_render.mjs imu_clamp_section_boss.png right section imu_clamp_section.sculta | grep -E 'rendered|ERR'
node section_render.mjs imu_bracket_section_boss.png right section imu_bracket_section.sculta | grep -E 'rendered|ERR'
echo "ALL OK"
