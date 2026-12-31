<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/hero-narrow.svg">
  <img src="assets/readme/hero-wide.svg" width="100%" alt="TO-220 aluminium heatsink, 19.05 by 19.05 by 9.65 mm. Parametric design, not manufactured or tested.">
</picture>

<div align="center">

# TO-220 Aluminium Heatsink

`EIE-HS-001` &nbsp; `Rev A`

<img src="https://img.shields.io/badge/CAD-FreeCAD%201.1.3-F3722C?style=flat-square&logo=freecad&logoColor=white" alt="CAD: FreeCAD 1.1.3"> <img src="https://img.shields.io/badge/alloy-6063--T5-7B2D8E?style=flat-square" alt="alloy: 6063-T5"> <img src="https://img.shields.io/badge/thermal%20test-not%20performed-B5402A?style=flat-square" alt="thermal test: not performed">

</div>

> [!WARNING]
> A mechanical design exercise for a proposed electronics test fixture. It was **not manufactured or deployed**. The model and calculations are preliminary, with no physical thermal validation.

A compact extruded heatsink for a TO-220 package with four fins, a central screw channel and one M3 clearance hole. It was designed to practise the whole path from requirement to CAD, drawing, calculation and process choice on a small part with a real function.

<table align="center">
<tr>
<td align="center"><h3>19.05 × 19.05 × 9.65</h3>envelope, mm</td>
<td align="center"><h3>≈ 4.2 g</h3>calculated mass</td>
<td align="center"><h3>22 to 33 °C/W</h3>rough estimate, 50 °C rise</td>
</tr>
</table>

**Deliverables:** [A3 drawing](drawings/TO220_Heatsink_Drawing.pdf) · [thermal note](calculations/Thermal_Design_Note.pdf) · [STEP](exports/TO220_Heatsink.step) · [STL](exports/TO220_Heatsink.stl) · [FreeCAD model](freecad/TO220_Heatsink.FCStd) · [manufacturing notes](docs/Manufacturing_Notes.md)

## Intended application

A TO-220 linear regulator or transistor in a proposed compact power-supply test fixture, in still air with the fin channels vertical. Assumed example load: 12 V to 5 V at 0.2 A, about **1.4 W**.

## Specification

| Property | Value |
|:--|:--|
| Envelope (W × L × H) | 19.05 × 19.05 × 9.65 mm |
| Base and fins | 2.5 mm base; 4 fins, 1.2 mm thick, 7.15 mm high |
| Fin gap and centre channel | 3.125 mm and 8.0 mm |
| Hole | Ø3.4 +0.15/0 mm, central, 0.2 × 45° both faces |
| Root radius and tip chamfer | R0.5 and 0.25 × 45° |
| Volume, area, mass | 1539 mm³, 2034 mm², about 4.2 g (calculated) |
| Material and finish | 6063-T5, black anodise 10 to 20 µm |

<a href="drawings/TO220_Heatsink_Drawing.pdf"><img src="drawings/TO220_Heatsink_Drawing.svg" width="100%" alt="Preliminary A3 drawing of the TO-220 heatsink, third-angle projection"></a>

## Thermal picture

$$\Delta T = P \times R_\theta$$

**Reference part:** Aavid/Boyd `507302B00000G`, a black-anodised narrow-base TO-220 channel heatsink of the same envelope, rated 24 °C/W in natural convection. It set the envelope and a benchmark. Its geometry was not copied, and **its thermal rating does not apply to this design**.

<p align="center"><img src="assets/readme/reference-rise.svg" width="720" alt="Temperature rise at the reference rating of 24 degrees C per watt, linear and low-power corrected"></p>

| Power (W) | 0.5 | 1.0 | 1.5 | 2.0 | 3.0 |
|:--|--:|--:|--:|--:|--:|
| ΔT linear (°C), reference rating | 12 | 24 | 36 | 48 | 72 |
| ΔT low-power corrected (°C), reference rating | 17 | 30 | 42 | 52 | 73 |

A rough estimate for **this** geometry gives 22 to 33 °C/W at 50 °C rise, so it may be worse than the reference. Junction temperature is not calculated, as it needs R<sub>θJC</sub> and R<sub>θCS</sub>. Method, assumptions and test plan are in the [thermal note](calculations/Thermal_Design_Note.pdf); sources are in [reference/SOURCES.md](reference/SOURCES.md).

## Design decisions

| Choice | Reasoning |
|:--|:--|
| **Base 2.5 mm** | Stays flat when clamped and spreads heat to the outer fins without taking much fin height |
| **Fins 1.2 mm** | Comfortable for a small extrusion; fin conduction loss is negligible |
| **Gap 3.125 mm** | What remains with two fins each side. A little under the estimated optimum (about 4 mm); more, thinner fins would choke airflow |
| **Fin height 7.15 mm** | Uses the whole envelope |
| **Channel 8 mm** | Room for an M3 head or Ø7 washer. It costs fin area: the main compromise |
| **Hole Ø3.4** | M3 medium clearance, under the 3.75 to 3.85 mm hole in the TO-220 tab |
| **Edges** | Radii and chamfers built into the extrusion profile, plus a hole deburr |
| **6063-T5** | Usual extrusion alloy, about 209 W/m·K, anodises well. Copper is heavier, dearer and unnecessary here |

> [!NOTE]
> **Fit limitation.** With the hole central the tab is fully supported, but a TO-220 body reaches about 13 mm below the hole centre while the heatsink reaches 9.5 mm, so about **3.6 mm of moulded body overhangs**. Check lead bends and nearby parts; an off-centre hole is an alternative.

## Proposed manufacture

Extrude, saw, drill, deburr, anodise. Not production-validated. See the [manufacturing notes](docs/Manufacturing_Notes.md).

## Working with the model

Built and checked with **FreeCAD 1.1.3**.

- Open `freecad/TO220_Heatsink.FCStd`. Edit column B of the `Parameters` spreadsheet, then recompute (<kbd>F5</kbd>).
- To rebuild, keep the folder structure, open `freecad/TO220_Heatsink.FCMacro` and press Execute. **It overwrites** the FCStd, STEP and STL.
- Origin is the centre of the mounting face: X width, Y extrusion, Z fins.
- The drawing does **not** update automatically. After an edit, save, then run from the project root:

```sh
freecadcmd scripts/verify_and_project.py
python scripts/make_drawing.py          # needs cairosvg
```

Dimension labels and title-block mass in that script are fixed text and must be edited to match.

```mermaid
flowchart LR
    A[Sketch_ExtrusionProfile] --> B[Pad_ExtrudedProfile] --> C[Sketch_MountingHole] --> D[Pocket_MountingHole] --> E[Deburr_MountingFace] --> F[Deburr_FinSide]
```

| Path | Content |
|:--|:--|
| `freecad/` | Parametric model and the macro that recreates it |
| `exports/` | Exact solid (STEP); mesh for viewing or printing (STL) |
| `drawings/` | A3 drawing, third-angle, preliminary |
| `calculations/` | Thermal note (PDF) and table (CSV) |
| `reference/SOURCES.md` | Sources and dimension provenance |
| `scripts/` | Verification, drawing and thermal-note generators |

## Limitations and next steps

No prototype, test, CFD or FEA, and no vibration or clamp-force analysis. Die feasibility, extrusion tolerances and cost have not been checked with a supplier.

Next: prototype and measure R<sub>θ</sub> in several orientations, compare with the reference part, run a thermal simulation, and study an offset hole, a narrower channel or a longer cut length.
