# Printed Epaulette

A **Yantra4D-bridged notion** for the additive-manufacturing frontier of trims — a 3D-printed rigid structured shoulder board (tapered plate + rim + button post) for a uniform or costume shoulder line.
Fashion Cabinet owns the fashion (sizing to the wearer, the sewable-edge placement
guide); the printed part itself is the Yantra4D
[`epaulette-board`](https://app.yantra4d.com) solid, referenced through `notion.hardware_ref`.

Part of the **Fashion Cabinet Commons** (FC-200, Lane 2 — AM-fashion). Official
visualizer and configurator: [Fashion Cabinet](https://fashioncabi.net).

## What this cartridge produces

The **Placement Guide** is a rectangle with a straight sewn edge of length
`shoulder_len`. Its lower edge spans the shoulder seam (`wide_w`). The upper
edge faces the collar. Two internal lines show where to place the sides of
the tapered board. Transfer these lines as marks and keep the rectangular
cut outline and seam allowance.

With the default 60 mm shoulder and 40 mm collar, the lines start at the two
shoulder corners and finish 10 mm in from each collar corner. Try setting
`narrow_w` to 30 mm. The marks then finish 15 mm in from each corner while
the sewn edge stays 140 mm long.

Like the linked plate, the guide limits the collar width to `wide_w`.
When both ends have the same width, the sides of the rectangle already
show the board position and no extra lines are drawn. The JSON export
reports the effective collar width in `metadata.collar_w_mm`.

![The 15 and 40 mm collars have taper marks. At 60 mm the stitch lines show the board edges.](placement-comparison.png)

## The cross-commons bridge (`notion.hardware_ref`)

Linked to the Yantra4D `epaulette-board` cartridge. The bridge is **dimensional**: the guide's
sewn edge and the printed part's `flange` cdg_interface share driving parameters, so
`verify_hardware_links` enforces name resolution **and** the shared-dimension handshake.

## Provenance

Original draft for Fashion Cabinet. Commons license **CERN-OHL-W-2.0** (ruled FC1, 2026-08-25).
