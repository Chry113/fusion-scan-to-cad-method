"""Snippet verificati per Fusion 360 (Python API) usati nel metodo scan-to-CAD.

Unita' dell'API: centimetri. Qui le funzioni accettano millimetri dove indicato.
Ogni funzione e' stata eseguita con successo su un progetto reale; adattala al tuo caso.
"""
import math
import adsk.core
import adsk.fusion


def design_root():
    app = adsk.core.Application.get()
    des = adsk.fusion.Design.cast(app.activeProduct)
    return app, des, des.rootComponent


def timeline_to_end(des):
    """Da chiamare prima di aggiungere feature: evita di inserirle a meta' cronologia."""
    tl = des.timeline
    tl.markerPosition = tl.count


def make_symmetry_plane(root, offset_mm, name="PIANO_SIMMETRIA"):
    """Piano parallelo a YZ a offset_mm dall'origine (x = offset_mm)."""
    inp = root.constructionPlanes.createInput()
    inp.setByOffset(root.yZConstructionPlane, adsk.core.ValueInput.createByReal(offset_mm / 10.0))
    plane = root.constructionPlanes.add(inp)
    plane.name = name
    return plane


def mirror_features(root, des, feature_names, plane, name="SPECCHIO"):
    """Specchia un elenco di feature (per nome) sul piano dato."""
    tl = des.timeline
    col = adsk.core.ObjectCollection.create()
    for n in feature_names:
        item = [tl.item(i) for i in range(tl.count) if tl.item(i).name == n][0]
        col.add(item.entity)
    mf = root.features.mirrorFeatures.add(root.features.mirrorFeatures.createInput(col, plane))
    mf.name = name
    return mf


def polar(x_mm, y_mm, cx_mm, cy_mm):
    """Angolo (gradi) e raggio rispetto al centro: angolo = atan2(dx, -dy)."""
    dx, dy = x_mm - cx_mm, y_mm - cy_mm
    return math.degrees(math.atan2(dx, -dy)), math.hypot(dx, dy)


def rim_envelope_from_edges(body, cx_mm, cy_mm, phi_min, phi_max, bin_deg=1.0, min_z_mm=3.0):
    """Quota massima del bordo per fasce di angolo, campionando gli SPIGOLI del corpo.
    Piu' affidabile dei nodi della mesh sulle facce piane (che hanno pochi nodi)."""
    result = {}
    for e in body.edges:
        if e.boundingBox.maxPoint.z * 10 < min_z_mm:
            continue
        ev = e.geometry.evaluator
        s, t = ev.getParameterExtents()[1:3]
        n = int(min(600, max(4, e.length * 10 / 0.4)))
        for k in range(n + 1):
            _, p = ev.getPointAtParameter(s + (t - s) * k / n)
            x, y, z = p.x * 10, p.y * 10, p.z * 10
            phi, _r = polar(x, y, cx_mm, cy_mm)
            if not (phi_min <= abs(phi) <= phi_max):
                continue
            key = (1 if phi > 0 else -1, int(round(abs(phi) / bin_deg)))
            if key not in result or z > result[key]:
                result[key] = z
    return result


def mesh_nodes_mm(body, tolerance=0.01):
    mc = body.meshManager.createMeshCalculator()
    mc.surfaceTolerance = tolerance
    a = mc.calculate().nodeCoordinatesAsFloat
    return [(a[i] * 10, a[i + 1] * 10, a[i + 2] * 10) for i in range(0, len(a), 3)]


def thicken_copy(root, des, surface_name, thickness_expr="-3 mm", new_name="GUSCIO_SPESSO_COPIA"):
    """Copia solida di una superficie (Thicken) da usare come guscio per le intersezioni."""
    surf = [b for b in root.bRepBodies if b.name == surface_name][0]
    col = adsk.core.ObjectCollection.create()
    col.add(surf)
    inp = root.features.thickenFeatures.createInput(
        col, adsk.core.ValueInput.createByString(thickness_expr), False,
        adsk.fusion.FeatureOperations.NewBodyFeatureOperation, False)
    feat = root.features.thickenFeatures.add(inp)
    feat.name = new_name
    body = feat.bodies.item(0)
    body.name = new_name
    return body


def combine(root, target, tool, operation, keep_tool=False, name=None):
    tc = adsk.core.ObjectCollection.create()
    tc.add(tool)
    ci = root.features.combineFeatures.createInput(target, tc)
    ci.operation = operation
    ci.isKeepToolBodies = keep_tool
    f = root.features.combineFeatures.add(ci)
    if name:
        f.name = name
    return f


def extrude_all_profiles(root, sketch, symmetric_len_cm, operation=adsk.fusion.FeatureOperations.NewBodyFeatureOperation,
                         min_area_mm2=1.0, name=None):
    """Estrude (simmetrico) TUTTI i profili dello schizzo che formano la regione.
    Gli spigoli proiettati nello schizzo possono dividere il profilo: filtra per area
    e raccogli quelli che servono (qui: tutti sopra min_area_mm2)."""
    col = adsk.core.ObjectCollection.create()
    for p in sketch.profiles:
        if p.areaProperties().area * 100 >= min_area_mm2:
            col.add(p)
    inp = root.features.extrudeFeatures.createInput(col, operation)
    inp.setSymmetricExtent(adsk.core.ValueInput.createByReal(symmetric_len_cm), True)
    f = root.features.extrudeFeatures.add(inp)
    if name:
        f.name = name
    return f


def cut_flat_base(root, z_cut_mm, xy_box_mm=((-1000, -1000), (3000, 3000)), name="BASE_PIANA"):
    """Taglia tutto il materiale sotto z = z_cut_mm con un utensile a scatola."""
    P = adsk.core.Point3D.create
    sk = root.sketches.add(root.xYConstructionPlane)
    (x0, y0), (x1, y1) = xy_box_mm
    sk.sketchCurves.sketchLines.addTwoPointRectangle(P(x0 / 10, y0 / 10, 0), P(x1 / 10, y1 / 10, 0))
    inp = root.features.extrudeFeatures.createInput(
        sk.profiles.item(0), adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
    inp.startExtent = adsk.fusion.OffsetStartDefinition.create(adsk.core.ValueInput.createByReal(-0.5))
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(z_cut_mm / 10 + 0.5))
    tool = root.features.extrudeFeatures.add(inp).bodies.item(0)
    main = [b for b in root.bRepBodies if b.isSolid and b.name != tool.name][0]
    combine(root, main, tool, adsk.fusion.FeatureOperations.CutFeatureOperation, name=name)
    sk.isLightBulbOn = False


def export_stl(des, body, path):
    em = des.exportManager
    opt = em.createSTLExportOptions(body, path)
    opt.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
    return em.execute(opt)


def save_new_version(app, name, description=""):
    """Salva come nuovo file (mai sovrascrivere)."""
    return app.activeDocument.saveAs(name, app.data.activeProject.rootFolder, description, "")
