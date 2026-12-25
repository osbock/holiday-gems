# Earrings

Gems with a small ring for a jump ring and an ear wire. `treecake.py` lives here. The snowflake, Santa cap and gingerbread earrings are options of the scripts in [gems](../gems/README.md), which write their earrings to this folder's `out/`. Run the commands from this folder.

## Snowflakes

```bash
../.venv/bin/python ../gems/snowflakes.py --earring    # classic, plate and dendrite
```

`--earring` puts a ring on the tip of one long arm (the same ring as the Santa cap's: 2.2 mm hole, 1.1 mm walls, 1.6 mm thick), turned so it hangs ring-up. On `plate` the ring's tab bridges the two prongs of the fork. On `dendrite` the ring overlaps the arm by 0.9 mm, so the arm's tip fills part of the hole and leaves a 1.3 mm clear opening; the number per design is in `EARRING`, and each run prints the clear opening. It writes `snowflake_<name>_earring.stl/.png` and `snowflake_earrings_all.stl`. Only `classic`, `plate` and `dendrite` are in `EARRING` by default; name others to try them. The ring keeps its size when `--size` changes.

## Santa cap

```bash
../.venv/bin/python ../gems/santa.py --earring    # out/santa_cap_earring.stl + preview
```

This is the same cap with a ring on its crown for a jump ring and an ear wire. The ring is 1.6 mm thick, low enough not to stand above the cap, with a 2.2 mm hole, 1.1 mm walls and a 0.3 mm chamfer round its top edge. It sits on a teardrop tab that sinks about 1 mm into the cap, and the hole stays 0.9 mm clear of the cap edge. The ring is below the colour change, so it prints red, and it keeps its size when `--size` scales the cap. The whole piece is 24 × 22.8 × 5 mm. Use the same change at Z 2.85; a pair slices to about 7¼ minutes and 2.4 g on the U1:

```bash
print3d print u1 out/santa_cap_earring.stl out/santa_cap_earring.stl --tool 3 --change-at 2.85:2 --start
```

For the cap with red and white side by side all the way through, use `--parts --earring`; see [the gems README](../gems/README.md#two-colours-all-the-way-through).

## Tree-cake earring (three colours all the way through)

```bash
../.venv/bin/python treecake.py                 # out/treecake_earring.3mf + preview
../.venv/bin/python treecake.py --height 28     # overall height, ring included (default 30)
../.venv/bin/python treecake.py --tools 2,3,1   # filaments for white,red,green
```

A snack-cake Christmas tree: a white iced tree with four stepped tiers and a short trunk stub, five rows of gently wavy red drizzle, green sprinkles, and the Santa cap's ring at the tip. It is a thin slab, 20.2 × 30 × 2.4 mm. The tier tips are rounded to 1 mm and the notches to 0.6 mm, and the top edge has a 0.4 mm chamfer in two 0.2 mm steps. The outline is `SIDE`, the right half as fractions of the tree height. The drizzle is 1.2 mm wide with round ends that stop 1.3 mm short of the edge. The sprinkles are 1.4 × 0.85 mm capsules placed at random (fixed seed `SEED`) at least 0.35 mm clear of the drizzle, the edge and each other.

The drizzle and sprinkles are vertical prisms cut out of the slab, so all three colours run from the bed to the top and sit side by side. The 3MF has one object with three parts, `white cake`, `red drizzle` and `green sprinkles`, set to filaments 2, 3 and 4 by default. Load those colours on tools 2, 3 and 4, or pass `--tools`. A pair slices to about 24½ minutes and 3.8 g on the U1:

```bash
print3d print u1 out/treecake_earring.3mf out/treecake_earring.3mf --start
```

## Gingerbread man

```bash
../.venv/bin/python ../gems/gingerbread.py --earring    # out/gingerbread_earring.3mf + preview
../.venv/bin/python ../gems/gingerbread.py --earring --tools 1,2   # filaments for brown,white
```

**Earring: brown and white all the way through.** 31.9 × 38.2 × 2.7 mm, ring included (the Santa cap's ring on top of the head). The icing is cut out of the cookie and fills the cuts as a second part, and all heights are scaled by 0.7 (`EARRING_Z`) to keep it light. The 3MF has two parts, `brown cookie` and `white icing`, set to filaments 1 and 2 by default. A pair slices to about 15 minutes and 3.3 g on the U1:

```bash
print3d print u1 out/gingerbread_earring.3mf out/gingerbread_earring.3mf --start
```
