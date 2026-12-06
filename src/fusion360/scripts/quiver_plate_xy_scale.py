"""Scale a Quiver plate outline to 2/3 in X and Y. Direct Modeling only.

Switch the open 1111 / 1112 / 1113 design to Direct Modeling first
(browser → right-click the top component → Do not capture Design History).
Parametric Scale cannot non-uniform-scale an imported component.

Copies the imported solid into the root, then moves it by
diag(2/3, 2/3, 1) about the plate center.

Does not restore hole diameters and does not thicken 1111/1112.
Those are manual steps in ../README.md. A per-hole Offset fails on a few
hundred holes. Do not uniform-scale to get thickness or hole size.
"""

import traceback

import adsk.core
import adsk.fusion

SCALE = 2.0 / 3.0
PLATES = ("1111", "1112", "1113")


def _plate_id(name):
    for pid in PLATES:
        if pid in name:
            return pid
    return None


def _mm(body):
    box = body.boundingBox
    return (
        (box.maxPoint.x - box.minPoint.x) * 10.0,
        (box.maxPoint.y - box.minPoint.y) * 10.0,
        (box.maxPoint.z - box.minPoint.z) * 10.0,
    )


def _center(body):
    box = body.boundingBox
    return adsk.core.Point3D.create(
        (box.minPoint.x + box.maxPoint.x) / 2.0,
        (box.minPoint.y + box.maxPoint.y) / 2.0,
        (box.minPoint.z + box.maxPoint.z) / 2.0,
    )


def _source(design):
    root = design.rootComponent
    if root.bRepBodies.count == 1 and root.occurrences.count == 0:
        return root.bRepBodies.item(0)
    if root.occurrences.count < 1:
        raise RuntimeError("no imported occurrence and no single root body")
    occ = root.occurrences.item(0)
    if occ.component.bRepBodies.count != 1:
        raise RuntimeError("imported component does not have one body")
    return occ.component.bRepBodies.item(0)


def _scale_about_center(body):
    origin = _center(body)
    scale = adsk.core.Matrix3D.create()
    scale.setCell(0, 0, SCALE)
    scale.setCell(1, 1, SCALE)
    scale.setCell(2, 2, 1.0)
    to_origin = adsk.core.Matrix3D.create()
    to_origin.translation = adsk.core.Vector3D.create(-origin.x, -origin.y, -origin.z)
    back = adsk.core.Matrix3D.create()
    back.translation = adsk.core.Vector3D.create(origin.x, origin.y, origin.z)
    scale.transformBy(to_origin)
    back.transformBy(scale)
    return back


def run(_context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        design = adsk.fusion.Design.cast(app.activeProduct)
        if design is None:
            ui.messageBox("Open 1111, 1112, or 1113 first.")
            return
        pid = _plate_id(app.activeDocument.name)
        if pid is None:
            ui.messageBox("This script only runs on 1111, 1112, or 1113.")
            return
        if design.designType != adsk.fusion.DesignTypes.DirectDesignType:
            ui.messageBox(
                "Switch to Direct Modeling first.\n"
                "Browser → right-click the top component → "
                "Do not capture Design History."
            )
            return

        source = _source(design)
        before = _mm(source)
        body = source.copyToComponent(design.rootComponent)
        if body is None:
            raise RuntimeError("copyToComponent returned nothing")
        body.name = pid + "_xy067"

        bodies = adsk.core.ObjectCollection.create()
        bodies.add(body)
        moves = design.rootComponent.features.moveFeatures
        feature = moves.add(moves.createInput(bodies, _scale_about_center(body)))
        if feature is None:
            raise RuntimeError(
                "MoveFeature rejected the non-uniform scale. "
                "Use Modify > Scale in the README. Do not uniform-scale."
            )

        after = _mm(body)
        ui.messageBox(
            "%s outline scaled in X/Y only.\n"
            "Before: %.2f x %.2f x %.2f mm\n"
            "After:  %.2f x %.2f x %.2f mm\n\n"
            "Hole diameters shrank with the outline. Restore them and set\n"
            "thickness from README.md before you export. Do not ship this body."
            % (pid, before[0], before[1], before[2], after[0], after[1], after[2])
        )
    except Exception:
        ui.messageBox("Failed:\n%s" % traceback.format_exc())
