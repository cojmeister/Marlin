# IMU mount v2: screw-on board, bed clamp + toolhead bracket (design, short)

Date: 2026-12-26. Replaces v1 (box + cap for the hole-less BaseCam IMU, kept in v1/).

## Why
Run Klipper input shaping (`SHAPER_CALIBRATE`) on the Ender 3. The IMU must sit
rigidly on the moving part: toolhead for X, bed for Y. A rattle or soft mount
shows up as fake resonance peaks, so rigidity beats everything else. Test
fixture: quick swap matters more than looks.

## Change from v1
The user switched to a generic MPU-6050 breakout (I2C) with two mounting holes.
Box and cap are dropped: the board screws straight onto two bosses. That removes
the v1 issues about press-fit preload and unreachable box screws.

## Goals / non-goals / anti-goals
- Goal: board held without play; swap X <-> Y = 2 screws, reachable from the front.
- Non-goal: permanent mounting, looks.
- Anti-goal: anything that lets the board move, blocks hotend-fan airflow, or
  hits the nozzle / frame in normal travel.

## Inputs (measured by the user)
- Board 17.2 x 16.65 x 1.85 mm. Components on one side; back solder joints
  barely protrude. 5-pin header along one 17.2 mm edge, wires soldered in and
  leaving over that edge.
- Holes 3.0 mm dia, 8.0 mm apart edge to edge -> 11.0 mm centre to centre,
  symmetric about the board's centre line, on a line parallel to the header
  edge. From the photo the hole line is ~5.5 mm from the edge opposite the
  header (estimate; affects only overhang, not the screw pattern).
- Heat-set inserts M3, 4.0 mm hole; length unknown (common 5.7).
- Bed: 4.25 mm aluminium + ~1.0 mm magnetic sheet/steel = ~5.25 mm stack.
- Toolhead: printed shroud, 40 mm hotend fan, fan screws M3 at 32 mm pitch.
  No frame measurements needed (the bracket sits on the fan face).

## Design
**Board interface (identical on both parts):** two round bosses 11.0 mm apart,
2.0 mm tall above the mounting face, 7.5 mm dia, each with an M3 insert hole
(4.0 dia, depth = insert length + 1 = 6.7, 0.4 mm chamfer at the mouth). Board
sits on the bosses, component side out; M3 x 8 screws through the board into the
inserts (holes are 3.0: M3 is snug, M2.5 + washer is the fallback). Board
outline must not overhang anything it could rub on. A zip-tie slot near the
header edge for strain relief on the wires.

**Bed clamp (Y):** C-clamp on the bed's front edge, centred in X (clear of the
corner knobs). Jaw gap 6.5 mm (bare 4.25 up to ~6 with the sheet on). Clamp 30 wide;
upper jaw 4 mm thick, reaching 8 mm over the bed; 1 mm 45° chamfers at both
inside corners. Lower jaw holds one M3 insert (through hole, insert flush from
below) with the screw axis 4 mm from the bed edge; an M3 x 10 from below presses
up on the bed underside. Skirt ends 7.95 below the aluminium underside; zip-tie
window on a side ear. The board mounts on the clamp's front vertical face
(bosses pointing forward), so only the 4 mm upper jaw sits above the bed surface.
Printed on its side (C profile in the layer plane), no supports.

**Toolhead bracket (X):** straight diagonal bar across the front of the 40 mm
hotend fan, held by two diagonally opposite fan screws, (-16,-16) and (+16,+16),
45.25 mm apart. Bar 10 wide x 5 thick, r4 round ends on the screws (inside the
fan's +-20 square), 3.4 holes, back face flat on the fan face, nothing behind
it. Centre pad 5.9 thick (6.7 insert + 1.2 floor) carries the two bosses; the
board sits with its edges on X/Y, header edge up, and a zip-tie tunnel runs
along X through a tab above the header (the tie wraps the pad's front strap).
Bar section >= 50 mm2 between screws and pad. SHAPER_CALIBRATE runs with the
hotend cold, so blocking part of the fan is fine; remove the bar before printing.
Printed back face down, no supports.

**Hardware:**
- 5 x M3 heat-set inserts, 5.7 long (2 clamp bosses, 1 clamp screw, 2 bracket bosses).
- 2 x M3 x 8 board screws (they move with the board between X and Y).
- 1 x M3 x 10 clamp screw (lowest point 13.0 below the aluminium underside;
  a button head brings it to ~11.7).
- 2 x fan screws 5 mm longer than the stock ones (bar thickness).

## My calls (correct me)
- Boss 2.0 mm tall: joints barely protrude, plus margin.
- Clamp centred on the bed front edge; board facing forward.
- Toolhead bracket on two diagonal fan screws, test-only (removed before printing).
- PETG, 0.2 mm layers, 4 walls, 100% infill on these small parts.
