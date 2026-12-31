# IMU mount: box + toolhead bracket (design, short)

Date: 2026-12-26. Bed clamp comes later (waiting on the bed-stack thickness).

## Why
Run Klipper input shaping (`SHAPER_CALIBRATE`) on the Ender 3 with the IMU from a
BaseCam gimbal (no mounting hole). The IMU must sit rigidly on the moving part:
toolhead for X, bed for Y. A rattle or soft mount shows up as fake resonance peaks,
so rigidity beats everything else. It's a test fixture: quick to swap matters more
than looks.

## Goals / non-goals / anti-goals
- Goal: board held without play; swap X to Y by removing 2 screws, board untouched.
- Non-goal: permanent mounting, looks, cable management.
- Anti-goal: anything that lets the board move (loose slot, tape, magnets), or
  blocks the hotend fan's airflow.

## Approaches (picked: A)
- **A. One box + bolt-on brackets** (picked): board lives in the box; box bolts to
  a fan bracket (X) or bed clamp (Y) with 2 M3 screws into inserts.
- B. Two holders each with a slot: fewer screws, but sliding the board in and out
  at every swap wears the slot.
- C. Magnet/tape box: rejected, not rigid.

## Inputs (measured by the user)
- Board 16.2 x 14.1 mm, 1.35 mm thick. Connector along a 16.2 mm edge.
- Components on one side only: 2.2 mm total incl. board; connector 5.0 mm total.
- Heat-set inserts M3, 4 mm hole.
- Toolhead: printed shroud with a 40 mm fan, 4 M3 screws, 32 mm spacing.

## Design
**Box** (prints flat, no supports):
- Floor under the board (its back is component-free, so it lies flat).
- Pocket 16.5 x 14.4 mm (0.15 mm clearance per side), board component side up.
- Two lips 0.8 mm wide over the board's 14.1 mm edges, leaving a 1.55 mm slot,
  so the board can't lift. The board slides in along its 14.1 mm direction,
  connector edge last.
- Connector end stays open. A printed end cap closes it, with a notch for the
  cable. The cap screws into one M3 insert and pushes the board against the back
  wall, so no screw ever presses on the board.
- Two M3 inserts in the box back, 10 mm apart, to bolt it to a bracket.
- Expected size around 24 x 22 x 10 mm.

**Toolhead bracket**:
- A 3 mm plate under the top two fan screws (32 mm apart, 3.4 mm clearance
  holes). Those two screws need to be 3 mm longer.
- Half-circle cut-out (about 38 mm across) so it doesn't cover the fan opening.
- A tab rising above the fan; the box bolts onto its front with 2 M3 screws.

## My calls (correct me)
- Clearance 0.15 mm per side; tune after a first print.
- The lips need about 0.8 mm without components along both 14.1 mm edges on
  the component side. If the board has parts that close to the edge, the lips
  get notches.
- Tab height 22 mm above the fan screws. Needs free space above the fan, clear
  of the Bowden tube and cables (to check on the printer).
- Material PETG or PLA, 0.2 mm layers, 4 walls (thin parts should be solid).

## Left to the builder
Exact wall thicknesses, fillets, cap geometry, insert boss sizes; verify with
Sculta assertions (slot sizes, hole spacing) and preview renders before slicing.
