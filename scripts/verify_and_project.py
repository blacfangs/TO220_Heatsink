"""Run with: freecadcmd scripts/verify_and_project.py
Re-opens the saved FCStd, checks STEP/STL consistency, tests a parameter edit
(without saving) and writes hidden-line projections for the drawing."""
import os, sys, json
import FreeCAD as App, Part, TechDraw, Mesh

ROOT = os.environ.get("HS_ROOT", os.getcwd())
def out(*a):
    sys.stdout.write(" ".join(str(x) for x in a) + "\n"); sys.stdout.flush()

doc = App.openDocument(os.path.join(ROOT, "freecad", "TO220_Heatsink.FCStd"))
doc.recompute()
body = doc.getObject("Heatsink_Body")
shape = body.Shape.copy()
out("FCStd reopen: valid", shape.isValid(), "solids", len(shape.Solids), "vol %.3f area %.3f" % (shape.Volume, shape.Area))

step = Part.read(os.path.join(ROOT, "exports", "TO220_Heatsink.step"))
out("STEP: valid", step.isValid(), "solids", len(step.Solids), "vol %.3f" % step.Volume, step.BoundBox)
m = Mesh.Mesh(os.path.join(ROOT, "exports", "TO220_Heatsink.stl"))
out("STL: solid", m.isSolid(), "nonmanifold", m.hasNonManifolds(), "facets", m.CountFacets, "vol %.3f" % m.Volume)

# hidden-line projections: rows of the matrix are screen-right, screen-up, towards viewer
r2, r6 = 2 ** 0.5, 6 ** 0.5
views = {
    "front": ((1, 0, 0), (0, 0, 1)),
    "top":   ((1, 0, 0), (0, 1, 0)),
    "right": ((0, 1, 0), (0, 0, 1)),
    "iso":   ((1 / r2, 1 / r2, 0), (-1 / r6, 1 / r6, 2 / r6)),
}
result = {}
for name, (u, v) in views.items():
    U, V = App.Vector(*u), App.Vector(*v)
    N = U.cross(V)
    mat = App.Matrix(U.x, U.y, U.z, 0, V.x, V.y, V.z, 0, N.x, N.y, N.z, 0, 0, 0, 0, 1)
    s = shape.copy()
    s.transformShape(mat)
    comps = TechDraw.projectEx(s, App.Vector(0, 0, 1))
    layers = {"visible": [], "smooth": [], "hidden": []}
    for idx, comp in enumerate(comps):
        kind = {0: "visible", 3: "visible", 1: "smooth", 5: "hidden", 8: "hidden"}.get(idx)
        if kind is None:   # seams, iso-lines, hidden tangent edges
            continue
        for e in comp.Edges:
            pts = e.discretize(Deflection=0.003) if e.Length > 1e-6 else []
            if pts:
                layers[kind].append([[round(p.x, 4), round(p.y, 4)] for p in pts])
    allp = [p for l in layers["visible"] + layers["smooth"] for p in l]
    xs, ys = [p[0] for p in allp], [p[1] for p in allp]
    sb = s.BoundBox
    out(name, "projected bbox", min(xs), max(xs), min(ys), max(ys), "| expected", round(sb.XMin, 3), round(sb.XMax, 3), round(sb.YMin, 3), round(sb.YMax, 3))
    result[name] = layers
json.dump(result, open(os.path.join(ROOT, "scripts", "projections.json"), "w"))

# parametric edit test (not saved)
sheet = doc.getObject("Parameters")
for label, cells in (("Length=25", {"Length": "25"}), ("FinT=1.0, Height=11", {"FinT": "1.0", "Height": "11", "Length": "19.05"})):
    for alias, val in cells.items():
        sheet.set(sheet.getCellFromAlias(alias), val)
    doc.recompute()
    s = body.Shape
    bad = [o.Name for o in doc.Objects if "Invalid" in o.State or "Error" in o.State]
    out("edit", label, "-> valid", s.isValid(), "bbox %.2f x %.2f x %.2f" % (s.BoundBox.XLength, s.BoundBox.YLength, s.BoundBox.ZLength), "vol %.1f" % s.Volume, "errors", bad)
App.closeDocument(doc.Name)
