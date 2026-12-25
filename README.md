# Holiday gems

Faceted holiday shapes for a 0.4 mm nozzle: small gems, earrings, and tree-size snowflake ornaments. They are flat on the bottom and print without supports. The STLs, 3MFs and previews are included, so you can print without running any code.

<img src="gems/out/snowflake_dendrite.png" width="200"> <img src="gems/out/santa_cap.png" width="200"> <img src="gems/out/treecake_gem.png" width="200"> <img src="gems/out/gingerbread.png" width="200">


| Folder | What's in it |
|---|---|
| [gems](gems/README.md) | snowflakes, Christmas trees, ornament balls, Santa cap, tree-cake gem, gingerbread man, menorahs |
| [earrings](earrings/README.md) | snowflakes, Santa cap, tree cake and gingerbread man with a hanging ring |
| [snowflake_ornaments](snowflake_ornaments/README.md) | 70–125 mm snowflakes for the tree: beaded, lace and fern |

Each folder has its scripts, a README and an `out/` folder with the models. `gemlib.py` holds the pieces they share. The snowflake, Santa cap and gingerbread scripts are in `gems` and write their earrings to `earrings/out`.

## Making your own

Needs Python 3.10 or later.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cd gems
../.venv/bin/python snowflakes.py --size 25
```

Colour-change heights in the READMEs are for a Snapmaker U1 profile with a 0.25 mm first layer and 0.2 mm layers. The print commands use `print3d` from [printer-tools](https://github.com/osbock/printer-tools); any slicer works.

## License

[Artistic License 2.0](LICENSE)
