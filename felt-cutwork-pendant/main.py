"""Felt cutwork pendant. Original flat construction study.

Cut the outer outline and the marked triangular opening. The short upper mark locates
the hanging hole; choose its diameter and reinforce against the actual suspension
method.
"""

import fc

SLUG = "felt-cutwork-pendant"
DEFAULT_L = 60
DEFAULT_W = 40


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
            "unit": "count",
            "note": "Cut in selected textile; physical making unqualified",
        }
    )
    return piece


def rect(name, dx, dy, sa=0, qty=1, marks=None):
    return poly(name, [(0, 0), (dx, 0), (dx, dy), (0, dy)], sa, qty, marks)


poly(
    "pendant",
    [(0, W * 0.5), (L * 0.2, 0), (L * 0.8, 0), (L, W * 0.5), (L * 0.5, W)],
    0,
    marks=[
        [
            (L * 0.3, W * 0.25),
            (L * 0.5, W * 0.65),
            (L * 0.7, W * 0.25),
            (L * 0.3, W * 0.25),
        ],
        [(L * 0.48, W * 0.85), (L * 0.52, W * 0.85)],
    ],
)
result.metadata = {
    "length_mm": L,
    "width_mm": W,
    "making_qualified": False,
    "representation": "native flat pattern or construction guide",
    "construction": (
        "Cut the outer outline and the marked triangular opening. The short upper mark "
        "locates the hanging hole; choose its diameter and reinforce against the actual "
        "suspension method."
    ),
}
