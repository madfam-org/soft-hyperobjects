"""Bead loom warp guide. Original flat construction study.

This non-cutting guide locates eight warp threads and two working-length stations.
Measure warp allowance separately. Beads and interlacing are not rendered or solver-
verified.
"""

import fc

SLUG = "bead-loom-warp-guide"
DEFAULT_L = 180
DEFAULT_W = 32


def PARAM(getter, default):
    try:
        return getter()
    except NameError:
        return default


L = float(PARAM(lambda: length, DEFAULT_L))  # noqa: F821
W = float(PARAM(lambda: width, DEFAULT_W))  # noqa: F821
if (
    not DEFAULT_L * 0.8 <= L <= DEFAULT_L * 1.2
    or not DEFAULT_W * 0.8 <= W <= DEFAULT_W * 1.2
):
    raise ValueError("Dimensions outside the reviewed study domain")
if L <= W:
    raise ValueError("Length must exceed width")
result = fc.PatternSet(SLUG)


def poly(name, points, sa=0, qty=1, marks=None):
    p = [fc.P(x, y) for x, y in points]
    edges = [
        fc.Edge("e" + str(i), [fc.Line(p[i], p[(i + 1) % len(p)])])
        for i in range(len(p))
    ]
    internals = [
        fc.Internal("mark-" + str(i), [fc.P(x, y) for x, y in line], kind="marking")
        for i, line in enumerate(marks or [])
    ]
    xmin = min(x for x, y in points)
    xmax = max(x for x, y in points)
    ymin = min(y for x, y in points)
    ymax = max(y for x, y in points)
    gx = (xmin + xmax) / 2
    gy = (ymin + ymax) / 2
    span = (xmax - xmin) * 0.1
    piece = fc.Piece(
        name,
        edges,
        seam_allowance=sa,
        cut=fc.CutSpec(quantity=qty),
        label=name,
        internals=internals,
        grainline=fc.Grainline(fc.P(gx - span, gy), fc.P(gx + span, gy)),
    )
    result.add(piece)
    result.bom.append(
        {
            "item": name,
            "qty": qty,
            "unit": "reference-guide",
            "note": (
                "Print or transfer as a positioning reference; do not cut textile from "
                "this guide"
            ),
        }
    )
    return piece


def rect(name, dx, dy, sa=0, qty=1, marks=None):
    return poly(name, [(0, 0), (dx, 0), (dx, dy), (0, dy)], sa, qty, marks)


rect(
    "guide",
    L,
    W,
    marks=[[(0, W * i / 9), (L, W * i / 9)] for i in range(1, 9)]
    + [[(L * 0.1, 0), (L * 0.1, W)], [(L * 0.9, 0), (L * 0.9, W)]],
)
result.metadata = {
    "length_mm": L,
    "width_mm": W,
    "making_qualified": False,
    "representation": "non-cutting positioning guide",
    "output_role": "reference-guide",
    "material_cutting_required": False,
    "warp_threads": 8,
    "working_length_mm": L * 0.8,
    "warp_cut_length_mm": None,
    "construction": (
        "This non-cutting guide locates eight warp threads and two working-length "
        "stations. Measure warp allowance separately. Beads and interlacing are not "
        "rendered or solver-verified."
    ),
}
