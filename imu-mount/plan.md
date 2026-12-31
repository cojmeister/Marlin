# IMU mount (box + cap + toolhead bracket) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Printable STLs for a rigid IMU box, its locking cap and a bracket that clamps under the top two 40 mm fan screws of the toolhead.

**Architecture:** One Sculta script per part in `imu-mount/`, sharing dimensions from one params file. Each script ends with `assert` lines that pin the key dimensions; strict eval must pass; every part is rendered and exported as STL in mm.

**Tech Stack:** Sculta CLI via `npx -y sculta-3d` (read `npx -y sculta-3d spec` and `spec --topic stdlib` first), `units("mm")`, STL output.

**Spec:** `imu-mount/design.md`

## Global Constraints
- Units: millimetres (`units("mm")` in every script). Z is up; every part sits on z=0 in its print orientation (flat, no supports).
- Board: 16.2 (X, connector edge) x 14.1 (Y, slide direction) x 1.35 thick; top components 0.85 above the board; connector 3.65 above the board, at the front (trailing) edge.
- Clearance 0.15 per side → pocket 16.5 x 14.4; slot height 1.55.
- Heat-set inserts: hole dia 4.0, depth 5.5, at least 2.0 wall around the hole.
- M3 clearance holes 3.4; M3 pan/socket head counterbore dia 6.2, depth 3.2.
- Fan: 40 mm fan, screw spacing 32.0, fan opening dia 38, fan centre 16.0 below the top screw line.
- Minimum wall/feature 1.2 (3 perimeters at 0.4 nozzle).
- Output files: `imu_box.stl`, `imu_cap.stl`, `imu_bracket_x.stl` and one `*.png` quad render each, in `imu-mount/`.

## Review Focus
1. Board can't be inserted: the lips or cap collide with the connector at the open end (lips must stop 4.0 short of the open end).
2. Board rattles: cap doesn't press the board's front edge (cap tongue must reach 0.1–0.3 into the pocket past the board edge position 14.1).
3. Bracket blocks the fan: plate material inside the 38 mm fan circle.
4. Screw heads behind the tab hit the shroud: heads must sit flush (counterbored) with the bracket's back face.
5. Inserts too close to an edge or the pocket (wall < 2.0) and split when pressed in.

---

### Task 1: Box + cap (`imu_box.sculta`, `imu_cap.sculta`)

**Files:** Create `imu-mount/params.sculta` (shared numbers above), `imu-mount/imu_box.sculta`, `imu-mount/imu_cap.sculta`; outputs `imu_box.stl/.png`, `imu_cap.stl/.png`.

**Interfaces:** Produces the box's mounting pattern for Task 2: two vertical inserts entering from the box's underside, 10.0 apart along X, centred in a solid back block behind the pocket. Task 2 needs their exact X/Y positions relative to the box's outline: print them in a comment at the top of `imu_box.sculta`.

Geometry (builder chooses anything not listed):
- Floor 1.6 under the pocket; pocket 16.5 x 14.4 (Y measured from the back block); slot top at 1.6 + 1.55 = 3.15.
- Lips 0.8 wide over both long (Y) sides, from z 3.15 up to the box top, ending 4.0 before the open end. Area between the lips open to the top (components, 0.85 tall, must not touch anything).
- Back block at least 7.0 deep (Y), holding the two inserts (vertical, from the bottom, depth 5.5).
- Open end at the front; the cap closes it with one M3 screw into one heat-set insert (place it where it has 2.0 wall). The cap has a tongue at board height (z 1.6–3.15) that reaches 14.2 from the back block face (presses the board's 14.1 edge), and a cable notch at least 12 wide over the connector.

- [ ] **Step 1:** Write the asserts first in each script: pocket width 16.5, pocket depth 14.4, slot height 1.55, lip end 4.0 from the open end, insert hole dia 4.0 / depth 5.5, insert spacing 10.0, min wall around each insert >= 2.0 (use `clearance()`/`features()`), `grounded(part, z=0)`, watertight. Run `npx -y sculta-3d eval --strict` → expect failures (geometry missing).
- [ ] **Step 2:** Model the box and cap until strict eval passes with all asserts.
- [ ] **Step 3:** Fit check in an assembly script `imu_fit_check.sculta`: a board proxy (16.2 x 14.1 x 1.35 + 0.85 component block inside a 1.0 margin + connector block 3.65 tall along the front edge, depth 3.0) placed in the pocket, plus the cap in place. Assert: board-to-box clearance >= 0.1 everywhere except the cap tongue, which contacts the board (<= 0.05); components and connector clear the lips and cap by >= 0.2. Run `sculta lint` and `sculta render --mode section`.
- [ ] **Step 4:** Export STL + quad PNG for box and cap.

### Task 2: Toolhead bracket (`imu_bracket_x.sculta`)

**Files:** Create `imu-mount/imu_bracket_x.sculta`; outputs `imu_bracket_x.stl/.png`.

**Interfaces:** Consumes the box's insert positions from Task 1.

Geometry:
- Plate 3.0 thick, about 44 wide, back face flat (it rests on the fan face). Two 3.4 holes 32.0 apart on the top screw line.
- No material inside the 38 mm circle centred 16.0 below the screw line.
- A tab rising from the plate so the box's lower edge starts about 4 above the screw line; overall tab height about 22 above the screw line. Tab thickened to 6.0 where the box mounts; two 3.4 holes at 10.0 matching the box inserts, counterbored 6.2 / 3.2 from the back so the screw heads sit flush with the back face.
- Prints flat on its back face.

- [ ] **Step 1:** Asserts first: hole spacing 32.0, hole dia 3.4, box-hole spacing 10.0, no intersection with a 38 mm disc proxy at the fan centre, back face planar at z=0, counterbore depth 3.2, min wall >= 1.2. Expect failures.
- [ ] **Step 2:** Model until strict eval passes.
- [ ] **Step 3:** Assembly check `imu_x_assembly.sculta`: bracket + box (from Task 1) bolted on + a 40x40x10 fan proxy behind the plate. Assert the box doesn't overlap the fan circle when viewed along Y, and screw holes line up with the box inserts (<= 0.05). Render iso + front.
- [ ] **Step 4:** Export STL + quad PNG.

### Task 3: Review (separate agent)
Fresh reviewer re-runs every script with `--strict`, reads the asserts against `design.md` and this plan's Global Constraints and Review Focus, inspects the renders and the section views, and reports defects with file and value. Builder fixes; reviewer re-checks.
