# Toddler Dungaree

**FC-400 #321 · kids_baby · tier 2 · `fc` pattern kernel · hardware bridge → Yantra4D `overall-buckle`**

A bib-front dungaree for a toddler: a bib, crossing back straps on sliding overall
buckles, and full-length legs — drafted from child measurements, not a shrunk
adult.

## What it is

Four pieces: two mirrored front legs, two mirrored back legs, a bib on the CF
fold, and a crossing strap (cut 2). `target_piece` selects any one piece or the
full `set`.

## Why it earns its rank

`kids_baby` was one of the thinnest families (7 of 300). The everyday toddler
dungaree carries the family's bib/strap/buckle convention in a true child block.

## Child proportion, not a shrunk adult

Drafted from `bodies/child-6y`. `QUARTER_WAIST` is the hip quarter less a token
(no waist to draft to); the rise carries a nappy (`FRONT_RISE` shorter than
`back_rise`, the back fork deeper); the bib comes from the chest, clamped to the
waist; the hem is deep to let down as the child grows.

## Leg dimensions and review limits

Both legs use the hem as zero. `inside_leg` sets the vertical distance from
the hem to the crotch point. The front and back rises start there. The two
side seams end at the same height, with the centre back 30 mm higher.

At the defaults the crotch sits 340 mm above the hem and each side seam is
540 mm long. The two sloping inseams each measure 360.79 mm. Earlier drafts
placed the crotch points at waist height, so the leg outlines crossed. The
default fabric estimate rises from 210 mm to 420 mm on 1500 mm cloth.
Regenerate the pattern and check the layout before estimating yardage.

**Draft for review.** The original knee-patch rectangle is a placement
mark and can extend outside the leg, including at the defaults. Do not
use it as a patch cutting template. A patternmaker still needs to review
patch position and size, child fit and the finished garment. The bib
remains chest-derived. Changing `bib_width` alone does not resize it.

## What is actually solved (not assumed)

### 1. The strap cut to a MEASURED path, buckle travel centred

```
strap_path_measured_mm : bib_height + back_rise + shoulder arc
buckle_travel_mm       : centred on the path
```

A strap cut to a guessed length runs out of buckle in one season.

### 2. The bib clamped against the waist

```
bib_half_was_clamped : true at the extremes
```

An inverted bib is CCW-normalized into a healthy-looking piece. The inseams are
balanced to zero (`tol=0.5`). Rendered at the min *and* max of every parameter.

## Hardware bridge

`notion.hardware_ref` links to the Yantra4D `overall-buckle` solid. `strap_w` is
fed from `strap_width`, sizing both the buckle's slot and the strap.

## Provenance

Original draft for Fashion Cabinet (Innovaciones MADFAM). No third-party pattern
lineage. Commons licence: `CERN-OHL-W-2.0`.

## Render

```
python apps/api/services/engine/fc_runner.py \
  projects/toddler-dungaree/main.py out.json '{}' json
```

`target_piece` accepts `set` (default), `front_leg`, `back_leg`, `bib`, `strap`.
Presets: `eighteen-months`, `two-years`, `three-years`. Body preset:
`bodies/child-6y`.

![Leg outlines at the original scale with the corrected 340 mm fork height and unresolved patch placement](outline-comparison.png)
