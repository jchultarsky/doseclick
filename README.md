# DoseClick

[![Status: P4 bench prototype](https://img.shields.io/badge/status-P4%20bench%20prototype-b45309)](#bench-test-and-reset)
[![License: MIT or Apache 2.0](https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-245579)](#license)
[![Sliced for Prusa MINI+](https://img.shields.io/badge/sliced%20for-Prusa%20MINI%2B-d15416)](#print-the-full-assembly)
[![Material: PLA](https://img.shields.io/badge/material-PLA-087f72)](#print-one-channel-first)

**“Did I already take today’s pills?”**

The phone rings halfway through breakfast. You come back to the kitchen, look at the pill organizer and try to remember where you left off. DoseClick started with a smaller question a mechanical device can actually answer. **Has today’s compartment been opened?**

DoseClick is an open-source, 3D-printable prototype for a seven-day pill dispenser. The goal is to make each day’s routine easier to follow and give you a visible cue when you come back after an interruption.

Imagine it’s Wednesday. Press **WED** and a little door swings down, releasing the compartment’s contents into a pull-out tray. The button springs back, but the door stays open. Press Wednesday again and there’s no second portion waiting behind it. Reset the door by hand when you refill.

![DoseClick showing rounded gold keys, navy hopper, teal side panels, broad feet and an ivory pull-out drawer](renders/DoseClick.png)

> [!WARNING]
> **P4 is a bench prototype. Use inert test pieces only. Do not use it for medication.** An open door shows that the compartment was opened. It cannot confirm that every piece fell through or that someone took a dose. P4 has been modeled and sliced, but has not been physically tested. There is no day lockout, tray sensor, positive open lock or child-resistant closure. Medication contact, hygiene and storage conditions have not been evaluated. Keep small parts away from children.

## Build one day first

The most interesting part fits on a single print bed. A thin PLA spring, a latch and gravity do the work without electronics or metal hardware. [Print one working channel](#print-one-channel-first) in about three hours with 77 g of PLA. Try it with a dummy bead. Does the button feel right? Can you tell at a glance that the door opened? Those are the questions this prototype is here to test.

[Try one key](#print-one-channel-first) · [Print all parts](#print-the-full-assembly) · [Assemble](#assembly) · [Test and reset](#bench-test-and-reset) · [CAD and checks](#cad-and-checks)

## How the press works

![Side section showing the gold key bending, latch releasing, floor opening under gravity and rear lever resetting the floor](renders/operation.gif)

A rounded pad bends a 1.6 mm printed PLA spring. Its short nose moves away from the front edge of the floor. The floor pivots about the printed axle and can strike the rear crossbar at 89°. The release and impact are intended to produce a tactile break and a click. The floor can settle back a few degrees. The force, sound and return action need a physical test. The [section image](renders/section.png) and GIF illustrate the geometry. Motion and bead timing are approximate.

- **No slider travel at the front.** The keys sit inside the outline of the feet. Estimated travel at the pad center is 1.8 mm to release and 3.7 mm to the molded stop. Press down gently at the center. Never force the stop.
- **Capacity** — Each opening measures 15 × 38 mm with about 34 mm of usable depth, roughly 19.3 mL. The STEP check fit ten 10 mm diameter × 5 mm dummy discs per compartment in three stacks of 4, 3 and 3. Loose pieces can bridge the 15 mm width or bounce out. Verify mixed shapes separately.
- **All moving parts print in PLA.** No metal springs, elastic bands, screws or purchased axle are required. Use a PLA-compatible adhesive for fixed interfaces after dry fitting.
- **New mechanism** — P4 replaces the P2 sliding gates. Use the complete matching set. The assembled body measures approximately 213 × 150 × 130 mm. Leave at least 120 mm in front for drawer removal and room behind for the reset levers.

## Print one channel first

[Single-key 3MF](print/test.3mf) · [Single-key STL](exports/plate-test.stl) · 154.5 × 170 mm · 77.1 g · about 3 h 03 min

This optional eight-piece jig reproduces the center channel. It is separate from the five production plates and does not include the full-width feet or drawer. **Secure the sample to a bench before pressing.** It cannot establish stability for the full device.

1. Place the two short sides with ledges inward, 27 mm apart between their inner faces. Dry-fit the shortened front keybed and rear stop on the matching ledges. The front keybed has one socket and a raised front rib.
2. Seat the printed key with its rounded pad forward and thin leaf behind it. Slip the short pin through the hopper ears and the floor. The short diagonal tail goes behind the hopper and points down when the floor is closed.
3. Set the hopper on the sides with the door hanging open. Secure fixed faces, keeping moving parts clear. Test the [reset sequence](#bench-test-and-reset) empty. Use a catch mat below the opening.
4. Try at least 50 unloaded press/reset cycles before printing the complete device. Look for whitening, cracks, a permanent bend, dragging hinges or a key that fails to spring back. Stop if any occur. Check that the latch carries the closed floor without slipping. Save the jig for future tests.

## Print the full assembly

![Five layouts for the frame, side walls, lid and tray, seven keys and seven hinged floors](renders/plates.png)

Use a [Prusa MINI+](https://www.prusa3d.com/en/product/original-prusa-mini/) or another printer that can accommodate these layouts. Start with **0.4 mm nozzle, 0.20 mm layers, PLA, 100% scale, grid infill, three solid layers at the top and bottom**. Print each plate once, using either its 3MF or its STL. The individual meshes in [exports](exports/) are spares. Files beginning with `jig-` belong only to the sample.

| Job | Printable files | Parts | Footprint (mm) | Perimeters / infill | PLA | Time |
|---|---|---|---|---|---:|---:|
| 1 · Navy | [3MF](print/navy.3mf) · [STL](exports/plate-navy.stl) | Hopper, two feet, keybed, backstop, axle | 172 × 172 | 2 / 8% | 122.2 g | 4 h 45 |
| 2 · Teal | [3MF](print/teal.3mf) · [STL](exports/plate-teal.stl) | Left and right sides | 172 × 134 | 3 / 10% | 52.0 g | 1 h 50 |
| 3 · Ivory | [3MF](print/ivory.3mf) · [STL](exports/plate-ivory.stl) | Lid and tray | 165 × 170 | 2 / 8% | 63.5 g | 2 h 11 |
| 4 · Gold | [3MF](print/keys.3mf) · [STL](exports/plate-keys.stl) | Seven keys | 153 × 105 | 3 / 10% | 46.8 g | 1 h 59 |
| 5 · Gold | [3MF](print/doors.3mf) · [STL](exports/plate-doors.stl) | Seven hinged floors | 160.5 × 75.3 | 3 / 10% | 37.9 g | 1 h 30 |
| Optional jig | [3MF](print/test.3mf) · [STL](exports/plate-test.stl) | One test channel | 154.5 × 170 | 3 / 10% | 77.1 g | 3 h 03 |

**Five production plates total about 322.4 g and 12 h 15 min.** The estimated saving is 36.9 g (10.3%) relative to the 359.3 g full-frame P4 draft before geometry and profile changes. The jig, purges, failures and reprints are extra. Estimates come from PrusaSlicer with Original Prusa MINI & MINI+ Input Shaper, 0.20mm SPEED @MINIIS 0.4 and Generic PLA @MINIIS. Actual results depend on your equipment.

### Single nozzle and plate settings

1. Select your printer, PLA and layer preset. Open the **3MF** with its object settings intact. Perimeter count, top and bottom layers, infill pattern and density are saved on the object. The global settings can still show their defaults. If using STL, enter the values in the table yourself.
2. Keep the parts in the supplied orientation. The keys and doors print on their sides, so the flexure bends in the layer plane. The pin has a flat face for the bed. The hopper and lid print inverted, and the side walls print exterior down. Start without supports or brim. Check the skirt, bed margins, key gaps, hinge bores, first-layer flare and drawer grooves in preview. Do not scale a single mating part.
3. One spool works for every plate. To reproduce the colors, finish a complete plate, let the sheet cool and remove the parts. Use **Filament → Unload filament** and **Load filament** on the [MINI+](https://help.prusa3d.com/article/lcd-menu-mini-mini_207531). Purge until the new color runs clean. Keep gold loaded for jobs 4 and 5. No mid-print swaps are needed.
4. Keep the thin springs free of strings. The side walls have recessed inner panels and solid load paths around the ledges. The keybed has a full-width stiffening rib. Openings in the grip and feet save material while preserving the outer footprint. If a sample fails, inspect layer adhesion, orientation and clearances before increasing infill. See [Prusa's PLA guide](https://help.prusa3d.com/article/pla_2062) for material limits.

## Assembly

![Assembly order showing the feet and side panels, both crossbars, spring keys, hinged floors, drawer and lid](renders/assembly.gif)

Work on a level surface. Dry-fit the entire mechanism before bonding. Use the [native assembly](cad/DoseClick-Assembly.sc) or [STEP](cad/DoseClick.step) to check orientation. The animation separates parts for visibility.

1. **Base.** Put the two 150 mm feet parallel with their centers 188 mm apart. The side walls stand on the inner solid strips with their flat outer faces outward. Leave 1 mm between each foot's inner edge and the inner face of its wall. Leave 10 mm of foot ahead of the wall and 6 mm behind. The inside spacing between the flat walls should be 165 mm at both ends. The long rails face inward.
2. **Crossbars.** Seat the wide keybed on the front shoulders with the seven sockets up and the rib toward you. Set the square backstop on the rear shoulders. Both bars seat against the little vertical locating tabs. Check that both feet sit flat.
3. **Keys.** Seat all seven rectangular roots in the shallow sockets. The curved caps face forward. The small fixed post under each pad limits overtravel. The narrow spring and latch nose sit behind it. Center each root in its socket.
4. **Hinges.** Assemble the hopper off the frame. Thread the printed pin through alternating hinge ears and doors. The long flat leaves reach forward under the pockets. The short tails point down behind the pin when closed. Center the pin with both ends inside the outer ears. Check that each floor can fall freely on its own.
5. **Hopper.** With all floors hanging down, lower the hopper onto the side walls. Align its outer edges flush with the outside faces. The hopper front sits 55 mm behind the front edge of each side wall. Check the latch engagement at every key. A floor should rest on its latch and open without rubbing the next one.
6. **Bond fixed interfaces only.** Follow the adhesive instructions and cure time. Secure the feet, ledges, stationary crossbars, key roots and hopper seats. Keep adhesive away from springs, catches, pivot bores and slide rails. The side walls retain the pin. Leave the lid and tray removable.
7. **Finish.** Slide the drawer onto its rails. Fit the lid with MON on the left when viewed from the keys. The lid can be reversed. Confirm the day order before every trial. Reset each floor empty.

## Bench test and reset

- **Reset empty only.** Hold the front key down. With the other hand, press its matching rear lever down until the floor is horizontal. Let the front key return **before** releasing the rear lever. Confirm the floor is supported. Keep fingers clear of hinge gaps.
- **Release.** Put one inert test piece in each compartment. Seat the tray fully. Press the center of a key straight down just until the door drops. Release the key. Check the actual compartment and recovered piece. The key returns even when a piece remains trapped. Empty and reseat the tray before the next test.
- **Check stability.** First test empty on a level, rigid, nonslip surface. Watch both feet as you gently press the middle key and each outer key. Repeat with unequal dummy loads and an empty device with the tray removed. Stop at any rocking, sliding, permanent flex or lifting. Never lean on the device or press sideways.
- **Check capacity.** Run at least ten complete cycles, then try 7, 8, 9 and 10 inert replicas per day. Count every piece, including any bounced out or trapped by the floor. Record the shape, orientation and any neighboring release. Test over a catch mat.

### Remove the drawer

![Lift the drawer, pull it clear of the guides and slide it back under the frame](renders/drawer.gif)

Support the drawer with both hands. Lift it about 1.2 mm to clear the two shallow detents and pull straight out. The rails release after about 60 mm. Continue until the rear edge clears the front of the body. Brush out test debris, wipe the detached tray with a damp cloth and dry fully. Avoid heat. This is not a sanitation process. To reinstall, hold the drawer slightly raised until it contacts both rear stops, then lower it into the recesses.

## CAD and checks

The [SolidCraft assembly](cad/DoseClick-Assembly.sc) contains 24 placements of 11 part designs. Each weekday is a revolute joint about the common pin. The backstop limits travel to 89°. The tray uses a planar joint with rotation locked. Drive local Y to 1.2 mm before driving X up to 120 mm, then reverse to reinstall. The lid slides up. The rigid CAD model fixes the key roots. It does not deform the keys or simulate latch contact during a joint drive.

**Engineering assumptions.** A constant-curvature beam estimate using 3 GPa and a 30.5 mm free length gives about 4.8 N at release and 0.61% nominal outer strain at the travel stop. This simplified calculation omits friction, root stress concentrations, creep and layer variation. The click, durability, and required force are unmeasured. The static press line stays at least 8.2 mm inside a conservative foot contact boundary for a downward press within 10° of vertical anywhere on a pad. This assumes flat, firmly attached feet and does not cover a moving table, impacts, sliding or pulling on the drawer.

The [capacity check](scripts/check_capacity.py) verifies that ten cylindrical dummy discs (10 mm diameter, 5 mm thick) fit in each closed compartment in stacks of 4, 3 and 3. Each compartment has a 15 × 38 mm opening and roughly 34 mm of usable depth (19.3 mL). Mixed shapes can jam. Static fit does not establish delivery.

### Reproduce the files

From the project root with Python 3.12, [uv](https://docs.astral.sh/uv/), PrusaSlicer and an available graphics context, run the following. Set `PRUSA_SLICER` to the executable path if it is outside PATH. The reference build uses macOS and Arial.

```sh
uv venv --python 3.12
uv pip sync requirements.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/plates.py
.venv/bin/python scripts/projects.py
.venv/bin/python scripts/mechanics.py
.venv/bin/python scripts/check_capacity.py
.venv/bin/python scripts/render.py
```

The native assembly is maintained separately in SolidCraft. Reimport the STEP and reapply its joints after regenerating the geometry. Run `.venv/bin/python scripts/check_assembly.py` after exporting the native file. It checks the exact embedded STEP, including export metadata. A new STEP export changes the file hash even if the geometry is unchanged.

[Report a test](https://github.com/jchultarsky/doseclick/issues) with your printer, filament, profile, revision and observed behavior. Photos of latch engagement, hinge clearance and first-layer problems are especially helpful.

## License

Copyright © 2026 Julian Chultarsky. The original project code, CAD designs, printable models, documentation and illustrations are available under either the [MIT License](LICENSE-MIT) or the [Apache License 2.0](LICENSE-APACHE), at your option. Dependencies retain their respective licenses.

SPDX license expression `MIT OR Apache-2.0`.
