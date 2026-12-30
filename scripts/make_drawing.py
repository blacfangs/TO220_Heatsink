"""Builds drawings/TO220_Heatsink_Drawing.svg and .pdf (A3) from the hidden-line
projections of the CAD model (scripts/projections.json). Needs cairosvg."""
import json, math, os
import cairosvg

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = json.load(open(os.path.join(ROOT, "scripts", "projections.json")))
W, L, H, TB, TF, WC, D = 19.05, 19.05, 9.65, 2.5, 1.2, 8.0, 3.4
GAP = (W - WC) / 2 - 2 * TF
svg = []
add = svg.append

def line(x1, y1, x2, y2, w=0.18, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ""
    add('<line x1="%.3f" y1="%.3f" x2="%.3f" y2="%.3f" stroke="#000" stroke-width="%s"%s/>' % (x1, y1, x2, y2, w, d))

def rect(x, y, w, h, sw=0.35, fill="none"):
    add('<rect x="%s" y="%s" width="%s" height="%s" fill="%s" stroke="#000" stroke-width="%s"/>' % (x, y, w, h, fill, sw))

def text(x, y, s, size=3.2, anchor="start", bold=False, rot=None):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    t = ' transform="rotate(%s %.3f %.3f)"' % (rot, x, y) if rot is not None else ""
    add('<text x="%.3f" y="%.3f" font-family="DejaVu Sans, Arial, sans-serif" font-size="%s" text-anchor="%s"%s%s>%s</text>'
        % (x, y, size, anchor, ' font-weight="bold"' if bold else "", t, s))

def arrow(x, y, ang, n=2.4):
    a = math.radians(ang)
    p = [(x, y)]
    for da in (-0.17, 0.17):
        p.append((x - n * math.cos(a + da), y - n * math.sin(a + da)))
    add('<polygon points="%s" fill="#000"/>' % " ".join("%.3f,%.3f" % q for q in p))

def view(name, ox, oy, s, hidden=True):
    for kind, w, dash in (("hidden", 0.25, "1.8,0.9"), ("smooth", 0.13, None), ("visible", 0.5, None)):
        if kind == "hidden" and not hidden:
            continue
        for poly in P[name][kind]:
            pts = " ".join("%.3f,%.3f" % (ox + s * u, oy - s * v) for u, v in poly)
            d = ' stroke-dasharray="%s"' % dash if dash else ""
            add('<polyline points="%s" fill="none" stroke="#000" stroke-width="%s" stroke-linecap="round"%s/>' % (pts, w, d))

def centre(x1, y1, x2, y2):
    line(x1, y1, x2, y2, 0.18, "6,1.2,1,1.2")

def hdim(x1, x2, y_obj1, y_obj2, y, label, outside=False, tx=None):
    """Horizontal dimension at height y between x1 and x2."""
    for x, yo in ((x1, y_obj1), (x2, y_obj2)):
        sign = 1 if y > yo else -1
        line(x, yo + sign * 1, x, y + sign * 1.8)
    if outside:
        line(x1 - 5, y, x2 + 5, y)
        arrow(x1, y, 0); arrow(x2, y, 180)
    else:
        line(x1, y, x2, y)
        arrow(x1, y, 180); arrow(x2, y, 0)
    text(tx if tx is not None else (x1 + x2) / 2, y - 1.2, label, 3.2, "middle")

def vdim(y1, y2, x_obj, x, label, outside=False):
    """Vertical dimension; y1 is the upper point on the page."""
    for y in (y1, y2):
        sign = 1 if x > x_obj else -1
        line(x_obj + sign * 1, y, x + sign * 1.8, y)
    if outside:
        line(x, y1 - 5, x, y2 + 5)
        arrow(x, y1, 90); arrow(x, y2, -90)
    else:
        line(x, y1, x, y2)
        arrow(x, y1, -90); arrow(x, y2, 90)
    text(x - 1.2, (y1 + y2) / 2, label, 3.2, "middle", rot=-90)

def leader(px, py, ex, ey, lines, side=1):
    line(px, py, ex, ey)
    line(ex, ey, ex + side * 3, ey)
    arrow(px, py, math.degrees(math.atan2(py - ey, px - ex)))
    for k, s in enumerate(lines):
        text(ex + side * 4, ey + 1.1 + 4 * k, s, 3.2, "start" if side > 0 else "end")

add('<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297">')
add('<rect width="420" height="297" fill="#fff"/>')
rect(10, 10, 400, 277, 0.7)
S = 5.0
# ---- top view (third angle: above the front view)
tx, ty = 102, 92
view("top", tx, ty, S)
hw, hl = S * W / 2, S * L / 2
centre(tx - 13, ty, tx + 13, ty); centre(tx, ty - 13, tx, ty + 13)
hdim(tx - hw, tx, ty - hl, ty - 13, ty - hl - 7, "9.525")
vdim(ty, ty + hl, tx - hw, tx - hw - 8, "9.525")
line(tx - 13, ty, tx - hw - 9.8, ty)
vdim(ty - hl, ty + hl, tx - hw, tx - hw - 19, "19.05")
ang = math.radians(-35)
leader(tx + S * D / 2 * math.cos(ang), ty + S * D / 2 * math.sin(ang), 156, 62,
       ["Ø3.40 +0.15/0 THRU", "0.20 × 45° BOTH FACES", "(M3 CLEARANCE)"])
text(tx, ty + hl + 8, "TOP VIEW (FIN SIDE)", 3.5, "middle", True)
# ---- front view (end profile)
fx, fy = 102, 222
view("front", fx, fy, S)
X = lambda u: fx + S * u
Z = lambda v: fy - S * v
centre(fx, fy + 5, fx, Z(H) - 4)
hdim(X(-W / 2), X(W / 2), fy, fy, fy + 9, "19.05", tx=fx + 18)
vdim(Z(H), fy, X(-W / 2), X(-W / 2) - 9, "9.65")
vdim(Z(TB), fy, X(W / 2), X(W / 2) + 9, "2.50")
top_obj = Z(H - 0.25)
ydim = Z(H) - 8
hdim(X(-W / 2), X(-W / 2 + TF), top_obj, top_obj, ydim, "4× 1.20", True, tx=X(-W / 2) - 9)
hdim(X(-W / 2 + TF), X(-WC / 2 - TF), top_obj, top_obj, ydim, "(%.3f)" % GAP)
hdim(X(-WC / 2), X(WC / 2), top_obj, top_obj, ydim, "8.00", tx=fx + 8)
leader(X(WC / 2 - 0.5 * 0.29), Z(TB + 0.5 * 0.29), X(1.0), Z(6.3), ["6× R0.50"], -1)
leader(X(W / 2 - 0.12), Z(H - 0.12), 160, 166, ["8× 0.25 × 45°"])
text(fx, 242, "FRONT VIEW (EXTRUSION PROFILE)", 3.5, "middle", True)
# ---- right side view
rx, ry = 247, 222
view("right", rx, ry, S)
centre(rx, ry + 5, rx, ry - S * H - 4)
text(rx, 242, "RIGHT SIDE VIEW", 3.5, "middle", True)
# datum A on the mounting face and flatness control
ax = rx + 28
add('<polygon points="%s,%s %s,%s %s,%s" fill="#000"/>' % (ax - 2, ry, ax + 2, ry, ax, ry + 3))
line(ax, ry + 3, ax, ry + 8); rect(ax - 3, ry + 8, 6, 6); text(ax, ry + 12.4, "A", 3.5, "middle", True)
lx = rx - 30
line(lx, ry, lx, ry + 10.5); arrow(lx, ry, -90); line(lx, ry + 10.5, lx + 5, ry + 10.5)
rect(lx + 5, ry + 7.5, 7, 6); rect(lx + 12, ry + 7.5, 12, 6)
add('<polygon points="%s,%s %s,%s %s,%s %s,%s" fill="none" stroke="#000" stroke-width="0.3"/>'
    % (lx + 6.5, ry + 12, lx + 8.5, ry + 9, lx + 11, ry + 9, lx + 9, ry + 12))
text(lx + 18, ry + 11.8, "0.10", 3.2, "middle")
text(rx + 52, ry - 2, "MOUNTING FACE", 3.0)
# ---- isometric
view("iso", 322, 101, 4.0, hidden=False)
text(322, 142, "ISOMETRIC VIEW — SCALE 4:1", 3.5, "middle", True)
# ---- preliminary banner
rect(232, 150, 100, 13, 0.6)
text(282, 155.5, "PRELIMINARY — FOR DESIGN REVIEW", 3.8, "middle", True)
text(282, 160.5, "NOT APPROVED FOR MANUFACTURE", 3.2, "middle")
# ---- notes
notes = [
    "NOTES:",
    "1. ALL DIMENSIONS IN MILLIMETRES. DO NOT SCALE FROM DRAWING.",
    "2. GENERAL TOLERANCES ISO 2768-m: 0.5–6 ±0.1; OVER 6 UP TO 30 ±0.2.",
    "3. MATERIAL: ALUMINIUM ALLOY EN AW-6063 (AA 6063), TEMPER T5.",
    "4. FINISH: BLACK SULPHURIC ANODISE, 10–20 µm, SEALED. DIMENSIONS APPLY AFTER FINISH.",
    "5. EXTRUDE PROFILE ALONG THE 19.05 LENGTH, CUT, DRILL, DEBURR, THEN ANODISE.",
    "6. BREAK REMAINING SHARP EDGES 0.2 MAX. ANODISE IS NOT A RELIABLE ELECTRICAL INSULATOR.",
    "7. (  ) = REFERENCE DIMENSION. EXTRUSION SUPPLIER TO CONFIRM PROFILE TOLERANCES.",
]
for k, n in enumerate(notes):
    text(14, 252 + 4.6 * k, n, 3.0, bold=(k == 0))
# ---- title block (x 232..410, y 237..287)
x0, y0 = 232, 247
rect(x0, y0, 178, 40, 0.5)
for y in (257, 267, 277):
    line(x0, y, 410, y, 0.3)
for x, a, b in ((321, 257, 287), (366, 267, 287)):
    line(x, a, x, b, 0.3)

def cell(x, y, label, value, size=3.4):
    text(x + 1.5, y + 3, label, 2.0)
    text(x + 1.5, y + 8, value, size, bold=True)

cell(x0, 247, "TITLE", "TO-220 EXTRUDED HEATSINK, 19.05 × 19.05 × 9.65", 4.0)
cell(x0, 257, "DRAWING NUMBER", "EIE-HS-001")
cell(321, 257, "REVISION / DATE", "A   2026-12-30")
cell(x0, 267, "MATERIAL", "AL 6063-T5")
cell(321, 267, "SCALE (A3)", "5:1 (ISO 4:1)", 3.0)
cell(366, 267, "UNITS / MASS", "mm / 4.2 g (calc.)", 3.0)
cell(x0, 277, "SURFACE FINISH", "BLACK ANODISE 10–20 µm", 3.0)
cell(321, 277, "SHEET", "1 OF 1")
cell(366, 277, "PROJECTION", "THIRD ANGLE", 2.3)
# third-angle symbol: circles on the left, cone (narrow end left) on the right
cx, cy = 396, 280.8
for r in (2.6, 1.3):
    add('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#000" stroke-width="0.25"/>' % (cx - 3, cy, r))
add('<polygon points="%s,%s %s,%s %s,%s %s,%s" fill="none" stroke="#000" stroke-width="0.25"/>'
    % (cx + 2, cy - 1.3, cx + 9, cy - 2.6, cx + 9, cy + 2.6, cx + 2, cy + 1.3))
add("</svg>")

out = os.path.join(ROOT, "drawings", "TO220_Heatsink_Drawing")
open(out + ".svg", "w", encoding="utf-8").write("\n".join(svg))
cairosvg.svg2pdf(url=out + ".svg", write_to=out + ".pdf")
