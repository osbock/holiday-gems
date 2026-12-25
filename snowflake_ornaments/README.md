# Snowflake ornaments (tree size)

<img src="out/snowflake_ornament_v.png" width="280"> <img src="out/snowflake_ornament_lace.png" width="280"> <img src="out/snowflake_ornament_fern.png" width="280">

Run the commands from this folder; results go to `out/`.

```bash
../.venv/bin/python snowflake_ornament.py             # out/snowflake_ornament.stl + preview
../.venv/bin/python snowflake_ornament.py --size 80   # tip to tip in mm (default 100)
../.venv/bin/python snowflake_ornament.py --frame v   # out/snowflake_ornament_v.stl
../.venv/bin/python snowflake_ornament.py --design lace   # out/snowflake_ornament_lace.stl
../.venv/bin/python snowflake_ornament.py --design fern   # out/snowflake_ornament_fern.stl
```

A 99 × 100 × 3.4 mm snowflake with twelve arms: six strung with faceted beads and ending in a round gem, alternating with six needle arms that end in an open diamond. A hexagonal frame ties them to the hub. The back is flat, so it prints face up without supports. The top gem has a 3 mm hole for a hook or thread. `--size` scales the outline, bars and beads; the hole and heights stay put. Sizes other than 100 get their own file, such as `snowflake_ornament_v_70mm.stl`. At 70 mm the thinnest bars are 1.4 mm.

`--frame v` bends each side of the hexagon into a V pointing at the hub, so the frame becomes a six-pointed star. On the U1 it slices at about 40 minutes and 10 g, the same as the straight one.

Two more designs, same hole, thickness and flat back:

| design | look | U1 |
|---|---|---|
| `lace` | six ribbed leaves joined by two rings of pointed arches, with faceted drops between | 90 × 100 mm, about 33 min, 9 g |
| `fern` | six fern arms with twigs on every branch, spears between them, nested hexagons in the middle | 91 × 99 mm, about 34 min, 9 g |

The V-framed, lace and fern designs are also in `out/` at 70 and 125 mm (`--size 70`, `--size 125`), 3.4 mm thick like the rest. U1 slices:

| design | 70 mm | 125 mm |
|---|---|---|
| `--frame v` | 69 × 70 mm | 124 × 125 mm, 53 min, 15 g |
| `lace` | 63 × 70 mm, 26 min, 4.4 g | 113 × 125 mm, 43 min, 14 g |
| `fern` | 64 × 70 mm, 34 min, 4.7 g | 114 × 124 mm, 45 min, 13 g |

No bar goes under 1.25 mm, so the small lace and fern are slightly heavier in proportion.
