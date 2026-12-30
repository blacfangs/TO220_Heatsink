"""Writes calculations/Thermal_Estimate.csv and Thermal_Design_Note.pdf (needs reportlab)."""
import csv, math, os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R_REF, DT_RATED, TA = 24.0, 75.0, 25.0
POWERS = [0.5, 1.0, 1.5, 2.0, 3.0]

rows = []
for p in POWERS:
    lin = p * R_REF
    # natural convection only: h ~ dT^0.25  =>  R(dT) = R_REF*(DT_RATED/dT)^0.25
    cor = (p * R_REF * DT_RATED ** 0.25) ** 0.8
    rows.append((p, lin, TA + lin, 40 + lin, cor, TA + cor))

with open(os.path.join(ROOT, "calculations", "Thermal_Estimate.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["power_W", "ref_Rth_C_per_W", "rise_linear_C", "sink_temp_at_25C_C", "sink_temp_at_40C_C",
                "rise_low_power_corrected_C", "sink_temp_corrected_at_25C_C", "basis"])
    for r in rows:
        w.writerow([r[0], R_REF] + ["%.1f" % v for v in r[1:]] + ["REFERENCE PRODUCT rating, not this design; untested"])

# rough, independent bracket for THIS geometry (rise 50 C, ambient 25 C, vertical)
AREA_TOTAL = 2034.05e-6                          # m2, from the CAD model
AREA_ENV = (2 * 19.05 ** 2 + 4 * 19.05 * 9.65) * 1e-6   # outer envelope, for radiation
LCH, DT, EPS, SIG = 0.01905, 50.0, 0.85, 5.67e-8
ts, ta = TA + DT + 273.15, TA + 273.15
h_r = EPS * SIG * (ts ** 2 + ta ** 2) * (ts + ta)
est = []
for label, c in (("Lower h: C = 1.42 (simplified vertical plate)", 1.42),
                 ("Higher h: C = 2.44 (small components)", 2.44)):
    h_c = c * (DT / LCH) ** 0.25
    r = 1 / (h_c * AREA_TOTAL + h_r * AREA_ENV)
    est.append((label, h_c, r))
    print(label, round(h_c, 1), round(r, 1))
print("h_r", h_r, rows)
fin_m = math.sqrt(2 * est[1][1] / (209 * 0.0012))
eta = math.tanh(fin_m * 0.00715) / (fin_m * 0.00715)
ra = 9.81 / (ta + DT / 2) * DT * LCH ** 3 / (1.8e-5 * 2.56e-5)
s_opt = 2.714 * LCH / ra ** 0.25 * 1000
print("eta", eta, "sopt", s_opt)

for n, f in (("DV", "DejaVuSans.ttf"), ("DVB", "DejaVuSans-Bold.ttf")):
    pdfmetrics.registerFont(TTFont(n, "/usr/share/fonts/truetype/dejavu/" + f))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
ss = getSampleStyleSheet()
for s in ss.byName.values():
    s.fontName = "DVB" if s.name.startswith(("Head", "Title")) else "DV"
body = ss["BodyText"]; body.fontSize, body.leading = 9.5, 13
story = []
H = lambda t: story.append(Paragraph(t, ss["Heading2"]))
T = lambda t: story.append(Paragraph(t, body))

def table(data, widths):
    t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DV", 8.5), ("FONT", (0, 0), (-1, 0), "DVB", 8.5),
                           ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6e6e6")),
                           ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    story.extend([Spacer(1, 4), t, Spacer(1, 6)])

story.append(Paragraph("Thermal Design Note: EIE-HS-001 Rev A", ss["Title"]))
T("<b>Preliminary. No physical thermal testing has been carried out.</b> The 24 °C/W figure used below belongs to the Boyd 507302B00000G, a channel-style heatsink of different geometry. It is not a measured or guaranteed value for this design.")
H("1. Thermal resistance")
T("Thermal resistance R<sub>θ</sub> (°C/W) is the temperature rise per watt of heat flowing through a path:  <b>ΔT = P × R<sub>θ</sub></b>, with ΔT in °C, P in W and R<sub>θ</sub> in °C/W. For a heatsink, R<sub>θSA</sub> is taken from the mounting surface (S) to ambient air (A), so T<sub>S</sub> = T<sub>A</sub> + P × R<sub>θSA</sub>.")
H("2. Temperature rise using the reference rating (24 °C/W)")
T("Worked example: ΔT = 1.5 W × 24 °C/W = 36 °C; at T<sub>A</sub> = 25 °C the mounting surface is about 61 °C.")
data = [["P (W)", "ΔT = 24P (°C)", "Ts at 25 °C", "Ts at 40 °C", "Corrected ΔT (°C)", "Corrected Ts at 25 °C"]]
data += [["%.1f" % r[0]] + ["%.0f" % v for v in r[1:]] for r in rows]
table(data, [16, 30, 25, 25, 34, 38])
T("<b>About the corrected columns.</b> Boyd's catalogue states that its natural-convection ratings are based on a 75 °C heatsink rise. Natural convection weakens at smaller temperature differences (laminar: h ∝ ΔT<super>0.25</super>), so a single 24 °C/W figure can understate the rise at low power. Assuming all heat leaves by convection gives R<sub>θ</sub>(ΔT) = 24 × (75/ΔT)<super>0.25</super>, hence ΔT = (24 × 75<super>0.25</super> × P)<super>0.8</super>. This is an engineering estimate, not manufacturer data; radiation makes the real effect somewhat smaller. Use the more pessimistic of the two columns.")
H("3. Junction temperature")
T("T<sub>J</sub> = T<sub>A</sub> + P × (R<sub>θJC</sub> + R<sub>θCS</sub> + R<sub>θSA</sub>). Junction temperature is <b>not</b> stated here: R<sub>θJC</sub> depends on the chosen device's datasheet and R<sub>θCS</sub> on the interface material, insulator, flatness and screw torque. Neither has been fixed.")
H("4. Rough independent estimate for this geometry")
T("Conditions: ΔT = 50 °C, T<sub>A</sub> = 25 °C, fins and channels vertical, still air. Convection uses h = C(ΔT/L)<super>0.25</super> with L = 0.01905 m on the full CAD area (2034 mm²). Radiation uses emissivity 0.85 (assumed), h<sub>r</sub> = %.1f W/m²K, on the outer envelope area (%.0f mm²) only, since facing fin surfaces mostly radiate to each other. R<sub>θ</sub> = 1 / (h A + h<sub>r</sub> A<sub>env</sub>)." % (h_r, AREA_ENV * 1e6))
table([["Case", "h (W/m²K)", "Estimated R (°C/W)"]] + [[a, "%.1f" % b, "%.0f" % c] for a, b, c in est], [105, 28, 35])
T("The bracket is wide: this design could plausibly perform <b>worse</b> than the reference. The coefficients are standard textbook approximations that were not re-checked against a source for this note, and the area covered by the TO-220 is not deducted. Only a test can settle the value.")
H("5. Fin geometry checks")
T("Fin efficiency (straight fin, k = 209 W/mK, t = 1.2 mm, height 7.15 mm) is %.1f %%, so conduction along the fins is not the limit. The estimated optimum plate spacing for natural convection (s = 2.714 L / Ra<super>0.25</super>, ΔT = 50 °C) is about %.1f mm; the 3.125 mm gap is somewhat tighter, a compromise that fits two fins each side of the 8 mm screw channel." % (eta * 100, s_opt))
H("6. Factors that change the result")
T("<b>Airflow and orientation:</b> keep channels vertical with open ends; horizontal or fins-down mounting, or an enclosure, will be worse. Forced air helps considerably. <b>Contact:</b> flat clean faces and a controlled screw torque lower R<sub>θCS</sub>. <b>Interface material:</b> grease gives a low resistance; an insulating pad and shoulder washer add resistance but isolate a live tab. <b>Geometry and finish:</b> more area helps only while air can still pass; dark anodise improves radiation.")
H("7. Suggested use limit and test plan")
T("Treat about 1.5 W at 25 °C ambient as a provisional working limit; an example is a 12 V to 5 V linear regulator at 0.2 A (7 V × 0.2 A = 1.4 W, quiescent current ignored). At 2–3 W the surface can be hot enough to burn skin. To validate: heat a TO-220 at known V × I, fix a thermocouple next to the tab, wait for steady state, and compute (T<sub>S</sub> − T<sub>A</sub>)/P at several powers and orientations.")
SimpleDocTemplate(os.path.join(ROOT, "calculations", "Thermal_Design_Note.pdf"), pagesize=A4,
                  leftMargin=18 * mm, rightMargin=18 * mm, topMargin=15 * mm, bottomMargin=15 * mm,
                  title="Thermal Design Note EIE-HS-001").build(story)
