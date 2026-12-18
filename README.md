# DoseClick · MINI+ prototype 01

A tabletop push-to-drop mechanism with seven independently operated compartments. Each gold slider is both a floor and an indicator. Press the button to align its window with the outlet. A recessed button means the slider has moved. It cannot prove the contents fell out or were taken.

![Wednesday open, tray pulled slightly forward](renders/DoseClick.png)

**Bench testing only. Use inert dummy pieces.** No physical tests have been performed. The mechanism has no positive latch, click detent, day lockout, tray sensor or child-resistant closure. Partial presses can release some pieces. A second button can mix days. Printed surfaces, adhesives, moisture protection and cleaning have not been evaluated for medicine contact.

## Print

The [Prusa MINI+](https://www.prusa3d.com/en/product/original-prusa-mini/) has a 180 × 180 × 180 mm build volume. Both sets were sliced locally with the Original Prusa MINI & MINI+ Input Shaper preset, 0.20mm SPEED @MINIIS 0.4 and Generic PLA @MINIIS. Check the first layer, skirt and gaps in preview. Keep scale at 100%. Print one of each plate, preserving arrangement. Do not also print the individual files unless replacing a part.

| STL in exports | Contents | Envelope in mm |
|---|---|---|
| plate-1 | Guide, hopper, lid and two legs | 165 × 170 × 26 |
| plate-2 | Seven buttons and tray | 163.8 × 145 × 17 |

For a cheaper fit check, slice guide.stl, hopper.stl and button.stl first. The lid prints lettering down. The render colors identify functions. For separate colors use the individual meshes. The STEP is an assembled reference, unsuitable as a single print.

## Assemble

1. Dry fit on a flat surface. Remove first-layer flare and strings from all sliding surfaces. The guide has seven outlets near the front and a broad rear shelf. Set it ribs up.
2. Place the seven sliders flat between ribs with PUSH up and facing forward. The short raised stops go behind the ribs. Pull the sliders forward until the rear stops meet the back of the ribs. Check that solid floors cover all openings.
3. Set the hopper on the eight rib tops with the outer edges flush and all seven outlets centered. Slider side clearance is 0.4 mm per side and vertical play is 0.5 mm. Test the full stroke before bonding. The long windows face forward.
4. For a permanent bench prototype only, bond the hopper to the rib tops with a minimal amount of PLA-compatible adhesive. Keep it off sliders and outlets. This traps the sliders and limits cleaning. Bond the two 65 mm legs under the outer edges of the guide, flush front and rear, 32 mm tall. Let the adhesive fully cure per its instructions.
5. Center the tray between the legs, pull tab forward. Align the rear of the tray about 23 mm forward of the rear of the guide. Verify every outlet is over the tray. Fit the lid with MON on the left when viewed from the buttons. Rub contrasting paint into recessed lettering for a bench demonstration. The lid can be reversed, so verify its orientation at every refill.

## Test with inert pieces

- Each pocket is 15 × 22 mm with rounded corners and about 24 mm usable height. Start with one 6 mm dummy bead per compartment and work over a catch mat. Keep small parts away from children.
- With every slider forward, confirm no drops. Press just one button fully to its stop, about 26 mm. Verify the tray count, inspect the empty pocket and confirm the six neighboring sliders and their contents stayed in place. Empty and replace the tray between tests.
- Repeat across all seven days for ten cycles. Record failures by day, piece size and count. Repeat with mixed shapes. Test partial strokes, bumps, two adjacent presses and a displaced tray. Treat leaks, bridging, pieces trapped in the slider, ambiguous positions or unintended releases as failures. Never force a jam.
- Empty the device before pulling buttons forward for a reset. For the next revision prioritize a two-position detent, a keyed lid and a tray interlock. Bench tests alone cannot establish suitability for medication.

## Rebuild

The editable design source is scripts/build.py. The native SolidCraft file is a STEP import. Reimport after a geometry change. From the repository root on macOS with Arial available, run the following.

~~~sh
uv venv --python 3.12
uv pip sync requirements.txt
.venv/bin/python scripts/build.py
.venv/bin/python scripts/render.py
~~~

The build checks solid validity, watertight meshes, assembly intersections, sampled travel, aperture coverage and plate bounds. It does not simulate friction, gravity or manufacturing errors. The preview shows Wednesday depressed and the tray slightly forward. The CAD assembly starts with every slider closed.
