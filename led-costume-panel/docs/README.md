# LED Costume Panel

A rectangular costume panel with marked strip positions, a hem bus and a
driver pocket reference. Fashion Cabinet drafts the textile layout.
Yantra4D owns the separate printable channel.

Part of the **Fashion Cabinet Commons** (FC-200, Lane 5 — e-textile). Official visualizer
and configurator: [Fashion Cabinet](https://fashioncabi.net).

## Reading the layout

Each vertical centreline runs from 8% to 92% of the panel height. The two
parallel marks around it show the selected `strip_w` in millimetres. They
represent the strip only. The original centreline, corner trim, hem bus
and pocket marks stay fixed when the width changes.

The printed label begins with **LED!** and lists the applicable warnings.

| Warning | Meaning |
| :--- | :--- |
| `gap` | The strip width equals or exceeds the distance between lane centres. Only the centrelines are shown. |
| `size` | The linked channel limits strip width to 20 mm and length to 400 mm. At least one requested dimension exceeds its limit. |
| `pocket` | The pocket reference extends below the finished hem. On the default 400 mm panel it extends 4 mm below that line. |

The width marks describe the rectangular panel before any optional corner
trim. They make no allowance for the channel walls, intersections with
other marks or a particular enclosure. This drawing establishes neither
component fit nor electrical suitability.

## The cross-commons bridge

`notion.hardware_ref` maps `strip_w` to `led-channel.strip_width` and the full
`panel_h` to `led-channel.length`. The marked lane is shorter than the full
panel height. The bridge does not size the pocket. The JSON summary reports
the requested strip width, whether its edges were marked, each channel
limit and the pocket warning separately.

## Provenance
Original draft for Fashion Cabinet. `CERN-OHL-W-2.0`.

![Nominal lane markings at three widths with a crowded layout and the panel warnings](placement-comparison.png)
