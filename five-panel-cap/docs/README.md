# Five-Panel Cap

A **made-to-measure five-panel cap** from the head girth: five crown **gores** (a
front, two side, two back — the side and back cut ×2 mirrored), a stiffened **peak**
(half-ellipse on the fold), and a **snap-back tab**. Fashion Cabinet owns the cap (the
five gores summing to the head girth, the crown height, the peak); the snap **solid** is
the Yantra4D [`snap-fit`](https://app.yantra4d.com) cartridge, bridged through
`notion.hardware_ref`.

Part of the **Fashion Cabinet Commons** (FC-200, Lane 3 — accessories). Official
visualizer and configurator: [Fashion Cabinet](https://fashioncabi.net).

## Modes

| Mode | Pieces | Description |
| :--- | :--- | :--- |
| **Five-Panel Cap** | `front-panel`, `side-panel`, `back-panel`, `peak`, `snap-tab` | Five gores + peak + closure. |

## Parameters

| Parameter | Default | Notes |
| :--- | :--- | :--- |
| `head_girth` | 580 mm | The five gores sum to this at the headband (bound to the `head_girth` landmark). |
| `crown_height` | 130 mm | Gore height from headband to apex. |
| `peak_length` | 70 mm | How far the peak projects. |
| `snap_dia` | 12 mm | Nominal snap bore diameter marked at each tab position. |
| `ease` | 8 mm | Added to the head girth. |

## The cross-commons bridge (`notion.hardware_ref`)

The cap maps `snap_dia` to `bore_dia` on the Yantra4D `snap-fit` cartridge.
That dimension applies to the annular snap. The bridge checks the parameter
name and leaves selection of the hardware mode to the maker.

## Drafting

Each gore spans `(head_girth + ease) / 5` at the headband and curves via two Bézier
edges to a shared apex, so all five seam smoothly into the crown. The peak is a
half-ellipse cut on its straight back edge and mirrored.

Cut two tabs. Each has one row of four crosses, 18 mm apart. The 24-segment
outline around each cross shows the nominal bore for reference only. It gives
neither a fabric punch size nor the receiver's outside diameter. Check the snap
and its mounting instructions before piercing the fabric. Adjacent receivers
can overlap even when their bore outlines fit on the tab.

## Provenance

Original draft for Fashion Cabinet. Commons license **CERN-OHL-W-2.0** (ruled FC1, 2026-08-25).

![The unchanged four snap positions with nominal annular bores of 8, 12 and 16 mm](placement-comparison.png)
