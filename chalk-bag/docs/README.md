# Chalk Bag

The climber's chalk bag: a stiff fleece-lined cylinder worn at the small of the back, with a rolled fleece cuff at the mouth that keeps the dust in and a drawcord through a top casing that a cord-lock pinches shut between climbs. A brush loop and a belt loop finish it. FC-300 (technical & outdoor).

Part of the **Fashion Cabinet Commons** (FC-300, technical & outdoor).
Official visualizer and configurator: [Fashion Cabinet](https://fashioncabi.net).

The cord-lock is a **Yantra4D** hard good (`cord-lock`, via `notion.hardware_ref`) — point hardware with no sewn flange, so it needs no edge coupling; `cord_dia` drives its bore and the garment's mouth casing alike.

The base is drafted as a true 48-segment polygon (the house rule for circular pieces) and the wall run is **solved to that polygon's measured perimeter**, not to the ideal `2πr` — so the declared base seam verifies exactly instead of drifting by the polygon deficit.

> A chalk bag anyone can sew from scrap shell fabric and offcut fleece, closed by a cord-lock they can print, keeps a durable climbing accessory out of the throwaway-gear cycle and in the hands of the people who use it.

## Español
La bolsa de magnesio de escalada: un cilindro rígido forrado de polar que se lleva en la espalda baja, con un puño de polar enrollado en la boca que retiene el polvo y un cordón por una jareta superior que un tope cierra entre vías.

> Una bolsa de magnesio que cualquiera puede coser con retazos de tela técnica y sobrantes de polar, cerrada con un tope que puede imprimir, mantiene un accesorio durable de escalada fuera del ciclo del equipo desechable y en manos de quien lo usa.

## Français
Le sac à magnésie du grimpeur : un cylindre rigide doublé de polaire porté au creux des reins, avec un revers de polaire roulé à l'ouverture qui retient la poussière et un cordon dans une coulisse haute qu'un arrêt de cordon pince entre les voies.

> Un sac à magnésie que chacun peut coudre dans des chutes de tissu technique et de polaire, fermé par un arrêt de cordon imprimable, garde un accessoire d'escalade durable hors du cycle du matériel jetable et entre les mains de qui s'en sert.

## Drawcord casing

The casing uses the larger of the requested `casing_depth` and three times
`cord_dia`, following the minimum in the manifest. The mouth allowance and
the casing line move together. The finished wall height and cuff seam stay
fixed.

For a 22 mm casing, a 4 mm cord leaves the pattern unchanged. An 8 mm cord
requires a 24 mm casing. The manifest still warns about a shallow
request. The wall label shows the revised depth and the JSON summary records
`requested_casing_mm` and `effective_casing_mm` under `solved` when the depth
increases. These dimensions describe the draft only.

## Pieces
| Piece | Cut | Notes |
|---|---|---|
| `body` | 1 | Cylinder wall, unrolled; mouth casing, belt-loop and brush-loop placements |
| `base` | 1 | 48-gon base disc; rim sews to the wall's base run |
| `cuff` | 1 | Fleece mouth cuff, unrolled on the same run |

## Provenance
Original draft for Fashion Cabinet. `CERN-OHL-W-2.0`.

![The same 22 mm casing at 4 mm cord diameter and a 12 mm request increased to 24 mm for 8 mm cord](placement-comparison.png)
