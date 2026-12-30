# Manufacturing notes (proposal only, not production-validated)

**Material:** EN AW-6063-T5. It extrudes well into thin fins, conducts heat well (about 209 W/m·K)
and anodises cleanly. 6061 is stronger but less conductive, and strength is not the driver here.

## Proposed route
1. Extrude the constant cross-section (the front view) through a custom die, then age to T5.
2. Stretch straighten; saw to length, 19.05 ±0.2 mm.
3. Drill Ø3.4 (+0.15/0) from the mounting face in a fixture that supports the base.
4. Chamfer both hole edges 0.2 x 45°; remove saw burrs.
5. Black sulphuric anodise, 10-20 µm, sealed.
6. Inspect.

The R0.5 roots and 0.25 mm tip chamfers are part of the die profile, not machining operations.
The narrowest tongue of the die is the 3.125 mm gap at 7.15 mm depth (ratio about 2.3).

**Small quantities:** a new die is hard to justify. A prototype could be CNC-milled from 6061 or 6063
bar (R0.5 internal corners need a cutter of 1 mm diameter or less with 7.15 mm reach, so ask the
machinist about relaxing it to R1.0). Or choose an existing stock extrusion and redraw to suit it.

## Inspection points
| Feature | Requirement | Method |
|---|---|---|
| Envelope | 19.05 ±0.2, 9.65 ±0.2 | Caliper |
| Fin thickness | 1.20 ±0.1 | Micrometer |
| Hole | 3.40 +0.15/0, central ±0.2 | Pin gauge, caliper |
| Mounting face flatness | 0.10 | Surface plate and indicator |
| Finish | Uniform, no bare mounting face | Visual; thickness gauge |

The extrusion supplier must confirm the profile tolerances. ISO 2768-m on the drawing may be
tighter or looser than their standard extrusion tolerance (see EN 755-9).

## Assembly (suggested)
M3 x 8 screw, flat washer (Ø7) and nut through the TO-220 tab and the base. The 8 mm channel leaves
a 7.0 mm flat floor between the root radii, just enough for the Ø7 washer. An M3 nut is about
6.0 mm across corners; holding it with a socket in the channel is tight, so put the screw head
(pan head, about Ø5.5) in the channel and the nut on the TO-220 side if the board allows.

**The TO-220 tab is often electrically live.** Use an insulating pad and shoulder washer where the
heatsink must be isolated; do not rely on anodising.
