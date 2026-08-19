# Brush Converter

**English** | [中文](README.cn.md)

Extract material textures and parameters from brushes made for different painting apps — `.abr` (Photoshop), `.brushset` (Procreate), and `.sut` (Clip Studio Paint).

> Licensed under [CC BY-NC 4.0](LICENSE) — free to use with attribution, commercial use prohibited.

## What this does

This project **extracts and decodes** brush files — it does not (yet) repack them into another app's format:

- **`.brushset` (Procreate)** — [scripts/brushset-parser.py](scripts/brushset-parser.py) unzips the brushset, pulls out shape/grain texture PNGs (including Procreate's built-in textures, which aren't visible via a plain zip extraction), and decodes the `Brush.archive` plist into readable JSON parameters.
- **`.abr` (Photoshop)** — [scripts/abr_solver.py](scripts/abr_solver.py) parses the Photoshop brush format (following [this spec](http://fileformats.archiveteam.org/wiki/Photoshop_brush)) to recover sample/pattern images and the full parameter tree as JSON.
- **`.sut` (Clip Studio Paint)** — [scripts/sut-parser.py](scripts/sut-parser.py) reads the underlying SQLite database, dumps each table to JSON, and extracts BLOB fields (tar-decompressing them where applicable) to recover texture copies and parameters. Note: CSP's actual working textures are packed as `.layer` digital assets, which this does not yet decode.

Packing extracted data back into a brush file is **not yet supported** — Procreate's parameter dictionary is decoded well enough that round-tripping is theoretically possible, but since Procreate already has the richest brush ecosystem, there's little need to write back to it. The blocker for Photoshop/CSP is that their newer/internal formats (new `.abr` structures, CSP's `.layer` assets) aren't fully reverse-engineered yet.

## Usage

Requires Python 3. Install dependencies with:

```bash
pip install -r requirements.txt
```

Then, from a terminal, in the `scripts/` folder (or adjust paths accordingly):

```bash
python brushset-parser.py path/to/file.brushset
python abr_solver.py path/to/file.abr
python sut-parser.py path/to/file.sut
```

Output (extracted images, resolved JSON parameters) is written to a local `cache/` or `<input>-output/` folder next to where you run the script.

## Repository structure

```
scripts/          Python extractors: brushset-parser.py, abr_solver.py, sut-parser.py
docs/             Reference material (Photoshop .abr format spec)
samples/          Example input files for testing the parsers
Images/           Sample brush texture/thumbnail assets
requirements.txt  Python dependencies
```

## Security

Archive extraction (`.brushset` zip entries and `.sut`'s bundled tar blobs) is routed through [scripts/safe_extract.py](scripts/safe_extract.py), which rejects any archive member whose path would land outside the intended output directory (zip-slip / tar-slip protection). Unsafe entries are skipped with a warning instead of being written to disk.
