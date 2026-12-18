# DoseClick

**A seven-day, push-button pill dispenser prototype for the workbench.** Each weekday has a separate pocket and a sliding floor. Press a button to drop that pocket’s contents into the removable tray. The recessed button gives a visible cue that the slider has moved.

![DoseClick in navy, teal, gold and ivory with Wednesday pushed in and the tray seated](renders/DoseClick.png)

> [!WARNING]
> **Test with inert dummy pieces only. Do not use this prototype to store or dispense medication.** The mechanism has been checked in CAD and sliced, but has not been printed or physically tested. A pressed button cannot confirm delivery or ingestion. A partial press can release some pieces, and a second press on another day can mix compartments. There is no day lockout, positive latch, tray sensor or child-resistant closure. Keep small test pieces away from children.

[Print](#printing-with-pla) · [Assemble](#assembly) · [Test](#bench-test) · [Explore the CAD](#cad-and-development) · [License](#license)

## Larger pockets and removable drawer

**P2 is a matched set.** Reprint the full mechanism if upgrading from the original prototype. The housing, sliders, lid, guide, legs and drawer have changed. The assembled footprint is 172 × 157 mm with all buttons forward. Leave extra space in front to remove the drawer.

Each of the seven pockets has a 15 × 38 mm opening with 2 mm corner radii and 34 mm of clear depth beneath the lid plugs. That gives about **19.3 mL per day**, up from roughly 7.8 mL. The design target is 7–10 pieces per pocket. Ten 10 mm diameter, 5 mm thick dummy discs fit in a planned arrangement of three stacks of 4, 3 and 3. The STEP fit check placed 70 such discs across all seven closed pockets without overlap. Loose pieces may settle differently or fail to discharge together. Long or irregular shapes can bridge the 15 mm width. Test the actual range of shapes with inert replicas.

## How it works

The solid portion of each slider supports the contents of one pocket. Pushing the slider about 42 mm brings its window into alignment with the guide opening. Gravity does the rest. Pulling the button forward closes the floor again. There is no spring return or click detent on the buttons in this revision.

![Animated side section showing a gold sliding floor uncovering an outlet, a red test bead falling, and the tray moving forward](renders/operation.gif)

The section follows one channel through the printed meshes. Bead motion and timing are illustrative. The [still section](renders/section.png) shows the open position.

## Printing with PLA

Start with ordinary PLA and a 0.4 mm nozzle. One spool is enough. For the pictured finish, print four separate jobs with one filament loaded at a time. All 13 pieces fit across the chosen set of plates on a [Prusa MINI+](https://www.prusa3d.com/en/product/original-prusa-mini/) with a 180 × 180 × 180 mm build volume.

**Choose one print plan.** The assembled STEP and SolidCraft files are for inspection. Print the STL plates at 100% scale.

### Four colors on a single nozzle

![Four top views of the print beds showing three navy parts, one teal hopper, seven gold buttons and two ivory parts](renders/plates.png)

| Job | Download | Parts | Footprint |
|---|---|---|---|
| 1 | [Navy PLA](exports/plate-navy.stl) | Guide and two legs | 172 × 166 mm |
| 2 | [Teal PLA](exports/plate-teal.stl) | Seven-pocket hopper | 165 × 48 mm |
| 3 | [Gold PLA](exports/plate-gold.stl) | Seven identical push buttons | 163.8 × 107 mm |
| 4 | [Ivory PLA](exports/plate-ivory.stl) | Lid and catch tray | 165 × 170 mm |

1. Load the first color. Open one plate in PrusaSlicer and preserve its orientation and spacing. The disconnected shells print as separate pieces.
2. Slice and preview the first layer. Check for a clear bed perimeter and gaps between parts. Print the whole plate in one color.
3. Let the sheet cool and remove the parts. Use **Filament → Unload filament** followed by **Load filament** on the [MINI+ LCD](https://help.prusa3d.com/article/lcd-menu-mini-mini_207531). Follow the prompts until the previous color has cleared.
4. Repeat with the next plate. All color changes happen **between jobs**. No layer pauses, multi-material unit or second nozzle are needed.

To emphasize the recessed weekdays on a single-color build, add contrasting paint to the outside lettering after printing. Keep it off sliding surfaces. Preserve the text and button positions as cues even when using distinct colors.

### One spool, three jobs

| Download | Contents | Footprint |
|---|---|---|
| [Plate 1](exports/plate-1.stl) | Guide and both handed legs | 172 × 166 mm |
| [Plate 2](exports/plate-2.stl) | Seven sliders and hopper | 165 × 159 mm |
| [Plate 3](exports/plate-3.stl) | Lid and drawer | 165 × 170 mm |

### Slicer settings and fit

- **Test-sliced presets** — Original Prusa MINI & MINI+ Input Shaper, 0.20mm SPEED @MINIIS 0.4 and Generic PLA @MINIIS. All seven layouts produced G-code locally. Select the profile matching your printer and filament. No G-code is distributed.
- **Orientation** — Use the provided flat faces. The lid prints lettering down. Print each leg on its flat outer face with the rail upward. Print the drawer floor down. Check the short groove overhangs for sag before assembly. Start without supports or a brim. Preview the narrow slider rails and lid lettering. The widest part leaves 4 mm at each side when centered. A large brim can merge adjacent parts or exceed the bed.
- **First fit check** — Print one [button](exports/button.stl), the [guide](exports/guide.stl) and [hopper](exports/hopper.stl) before committing to all seven sliders. Reuse those parts and print only the remaining quantities from [individual STLs](exports/). Each channel allows 0.4 mm per side and 0.5 mm vertically.
- **Material limits** — Keep PLA prototypes away from high heat. See [Prusa’s PLA guide](https://help.prusa3d.com/article/pla_2062). Filament additives, layer grooves, nozzle residues, adhesives, moisture protection and cleaning have not been evaluated for medication contact.

## Assembly

Lay out the 13 printed parts, a flat work surface, a deburring tool and a PLA-compatible adhesive for the fixed frame. Dry-fit everything first. The removable lid and tray and all seven sliders must stay free.

![Five animated assembly steps showing leg placement, seven sliders, the hopper, the tray and the lid](renders/assembly.gif)

1. **Stand the guide on its legs.** Face the row of openings toward you, ribs up, with the broad shelf behind. Stand the [left](exports/leg-left.stl) and [right](exports/leg-right.stl) legs 32 mm tall under the guide. Set the outer faces flush with its edges along the full 96 mm depth. Both rails face inward, with the tall stops toward the rear. Check for 165 mm between the flat inner faces at both ends before bonding.
2. **Install the sliders.** Lower one into each channel with PUSH facing up at the front and the short stop behind the ribs. Pull each forward to the stop. Check that every opening is covered by a solid floor.
3. **Seat the hopper.** Rest it on the eight rib tops, flush with the front, centered with 3.5 mm of guide showing at each side. Hold it in place and exercise each button. The rear stop must clear the back edge. Resolve binding before bonding.
4. **Fit the tray.** With the raised grip toward you, slide the open ends of both side grooves onto the front rail tips. Hold the [drawer](exports/tray.stl) level and slightly raised until it touches both rear stops. Lower it into the detents. Look down each open pocket to verify the tray covers every outlet.
5. **Fit the lid.** Seat its seven plugs with MON on the left and the text upright. The lid is reversible, so check orientation each time it goes back on.

**After a successful dry fit**, remove the tray and lid. Bond the legs to the guide and the hopper to the rib tops only. Apply adhesive sparingly following its instructions and keep it out of the channels. Bonding the hopper traps the sliders and limits access for cleaning. Let the joints cure before testing, then reinstall the tray and lid.

## Drawer removal and cleaning

![Side section of the right guide showing a shallow ramp, lift, withdrawal past the end of the rail and reseating against the stop](renders/drawer.gif)

The blue rails support the drawer 2 mm above the worktop. The design allows 0.5 mm of lateral clearance per side. Each rail has a 0.8 mm raised ramp that nests in a shallow recess in the groove roof. The drawer's weight seats it without a spring or a fragile PLA snap tab. The [section view](renders/rail.png) exaggerates the vertical scale.

1. Keep the frame steady and hold the drawer level. Lift the drawer about **1.2 mm**, just enough to clear both ramps. Pull straight toward you while supporting its weight. After **60 mm** both grooves clear the rails. There is no retaining catch beyond this point.
2. For bench cleanup, remove dummy pieces and brush debris out of the grooves. Wipe the detached tray with a damp cloth and dry it fully. Avoid high heat. This procedure does not sanitize printed surfaces.
3. To reinstall, engage both grooves at once, slide back slightly raised until both rear stops meet, then lower. Confirm the drawer sits squarely without rocking and covers every outlet. Never force it or pull on one corner.

Before bonding, cycle the empty drawer at least ten times. It should slide equally on both sides, settle consistently and lift free without bending the legs. If it binds, inspect the groove roofs for drooping strands, check leg spacing and remove stray plastic. Preserve the raised ramps. If the drawer creeps out when seated, check that both recesses are clear and the frame is level.

## Bench test

1. Start empty over a catch mat. Pull all sliders forward. Confirm that the seven floors are closed. Each pocket measures 15 × 38 mm with rounded corners and about 34 mm of usable height.
2. Put a 6 mm dummy bead in each pocket, install the lid and check the tray is in position. Verify nothing drops before a press.
3. Press one button to the stop. Check for exactly one bead in the tray, an empty matching pocket and six unchanged neighboring sliders. Empty and reseat the tray before the next press.
4. Repeat through Sunday. Empty the mechanism before resetting the buttons. Run ten cycles and record misses, unintended releases and sticking by day. Then load 7, 8, 9 and 10 inert replicas per pocket in separate trials. Count everything recovered and inspect every pocket for trapped pieces. Repeat with mixed shapes in random orientations. Record incomplete drops or spillover as failures. Try partial strokes and gently bump the frame to expose failure modes.

| Symptom | Check |
|---|---|
| Button binds | Look for flared first layers, strings, adhesive or a warped guide. Remove the obstruction before applying more force. |
| A bead stays behind | Inspect the gate at full travel for misalignment or bridging. Empty the device before resetting it. |
| Pieces miss the tray | Check tray depth and lateral alignment. A missing or displaced tray does not block a press. |
| A slider moves by itself | Stop testing and record the failure. The design needs a retention feature if friction is insufficient. |

## CAD and development

Open [DoseClick-Assembly.sc](cad/DoseClick-Assembly.sc) in SolidCraft to exercise the joints. The [STEP assembly](cad/DoseClick.step) preserves seven component definitions and thirteen placements. Use the native file for motion constraints.

| Component | Quantity | Assembly behavior |
|---|---:|---|
| Guide | 1 | Grounded reference |
| Hopper and legs | 1 + 2 | Three rigid joints to the guide |
| MON through SUN | 7 | Independent sliders, 0–42 mm along +Y |
| Tray | 1 | Planar joint with rotation locked. Lift 1.2 mm along +Z and withdraw along −Y |
| Lid | 1 | Lift up to 45 mm along +Z |

The seven buttons share one definition. The two rail legs are mirror images. All nine moving joints were exercised in SolidCraft and reset to zero. For the **Tray** joint drive local Y to 1.2 first, then local X to 60 for removal (80 mm available). Reverse the sequence for insertion. The planar joint allows these two motions independently and does not enforce the sequence. Driving X alone through the seated detent would cause interference. The lid lift limit is illustrative.

### Rebuild from source

The [CadQuery script](scripts/build.py) defines the geometry. The native file adds assembly constraints to imported geometry. Rebuilding the STEP does not automatically update the SolidCraft joints. Preserve the old file until the new assembly has been checked.

From the repository root with [uv](https://docs.astral.sh/uv/) and Python 3.12, run the following. The tested environment was macOS with Arial installed. Rendering needs an available graphics context.

```sh
uv venv --python 3.12
uv pip sync requirements.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/render.py
.venv/bin/python scripts/check_assembly.py
.venv/bin/python scripts/check_capacity.py
```

The build checks solid validity, mesh closure, static intersections, sampled button travel, drawer lift and withdrawal, detent and stop interference, outlet coverage, plate spacing and bed bounds. The native assembly check reads the saved joint definitions and closed positions. These checks cannot predict real print tolerances, friction or reliable release.

### Contributing

Please [report a test result](https://github.com/jchultarsky/doseclick/issues) with the revision, printer, nozzle, filament, slicer profile, dummy-piece dimensions and observed behavior. Include a picture of any interference. Priorities are a two-position button detent, a keyed lid and a tray interlock.

## License

Copyright © 2026 Julian Chultarsky. The original project code, CAD designs, printable models, documentation and illustrations are available under either the [MIT License](LICENSE-MIT) or the [Apache License 2.0](LICENSE-APACHE), at your option. Third-party tools and dependencies retain their respective licenses.

SPDX license expression `MIT OR Apache-2.0`.
