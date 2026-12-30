# Sources

Accessed 30 December 2026. Links may move.

## Reference heatsink: Aavid/Boyd 507302B00000G
A small, narrow-base, low-profile **channel-style** TO-220 heatsink in black-anodised aluminium.
It is used here only as a size and thermal benchmark. This design is a different, extruded-fin geometry.

| Ref | Source | Used for |
|---|---|---|
| S1 | [Boyd datasheet, Low Profile Channel](https://info.boydcorp.com/hubfs/Thermal/Air-Cooling/Boyd-Board-Level-Cooling-Low-Profile-Channel.pdf) (manufacturer) | 19.05 x 19.05 x 9.65 mm, aluminium, black anodise, screw-and-nut attachment, horizontal or vertical mounting |
| S2 | [Boyd Board Level Heatsinks catalogue](https://info.boydcorp.com/hubfs/Thermal/Air-Cooling/Boyd-Board-Level-Heatsinks-Catalog.pdf) (manufacturer) | 24.0 °C/W natural convection, rating basis of 75 °C rise |
| S3 | [DigiKey listing](https://www.digikey.com/product-detail/en/aavid-thermalloy/507302B00000G/HS115-ND/5849) (distributor) | Cross-check: 24 °C/W, 2.5 W at 60 °C rise |
| S4 | [Farnell listing](https://uk.farnell.com/aavid-thermalloy/507302b00000g/heatsink-to-220-24-c-w/dp/1611415) (distributor) | Cross-check: lists height as 9.67 mm |

Notes on the evidence:
- Height differs: 9.65 mm (manufacturer) against 9.67 mm (S4). 9.65 mm is used.
- Forced-air figures disagree between distributors (10 °C/W quoted at 100 or at 200 LFM), so none is used.
- The catalogue text indicates 1.27 mm aluminium sheet for this family. The drawing graphic itself was
  **not** inspected (only extracted text), so the reference hole size, hole position and channel
  details are unconfirmed and were **not** copied. Check the drawing in S2 yourself.

## TO-220 package
- S5: [ST STP65N045M9 datasheet](https://www.st.com/resource/en/datasheet/stp65n045m9.pdf), TO-220 type A table:
  E 10.00-10.40, D 15.25-15.75, H1 6.20-6.60, F (tab thickness) 1.23-1.32, Q 2.65-2.95, hole 3.75-3.85 mm.
  TO-220 variants differ; use the datasheet of the actual device.

## Material
- S6: [Atlas Steels 6063 data sheet](https://atlassteels.com.au/wp-content/uploads/2021/08/Aluminium-Alloy-6063-Data-Sheet-11-08-21.pdf):
  thermal conductivity 209 W/m·K, density 2700 kg/m³ (typical values).

## Standards and correlations named but not consulted
ISO 2768-1 (general tolerances), ISO 273 (clearance holes), ISO 4032 (nuts), EN 755-9 (extrusion
tolerances) and the natural-convection correlations in the thermal note come from general engineering
knowledge. Verify them against the originals before relying on them.

## Where each dimension comes from
| Item | Value (mm) | Category |
|---|---|---|
| Envelope | 19.05 x 19.05 x 9.65 | Manufacturer reference (S1), adopted |
| Reference sheet thickness | 1.27 | Manufacturer reference (S2), **not** used |
| TO-220 hole-to-tab-top distance | 2.65-2.95 | Inferred: Q read as this distance from the package drawing convention |
| Base thickness | 2.5 | Chosen |
| Fins | 4 x 1.2 thick, 7.15 high | Chosen (height follows from envelope and base) |
| Fin gap / centre channel | 3.125 / 8.0 | Chosen |
| Mounting hole | Ø3.4 | Chosen (M3 clearance) |
| Root radius / tip chamfer / hole deburr | 0.5 / 0.25 / 0.2 | Chosen |

No dimensions were measured or scaled from the reference manufacturer's drawing.
