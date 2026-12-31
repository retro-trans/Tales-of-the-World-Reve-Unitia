# Build and review the English patch

Use the project root in PowerShell. Keep one matching cartridge dump in the root. Check its SHA-256 with `Get-FileHash *.3ds` against the [supported input](../README.md#apply). The archive builder rejects other hashes. Use your own game and keep generated assets local.

## Prerequisites

The tested main interpreter is Python 3.8.2 with pyctr 0.7.6, Pillow 10.4.0 and NumPy 1.24.4. The texture helper invokes the Windows Python launcher separately. Its Python 3.11 environment has etcpak 0.9.15, texture2ddecoder 1.0.6 and Pillow 13.0.0. Install FFmpeg with libass on PATH. Put [MoflexTool v1.0.0](https://github.com/koori0831/MoflexTool/releases) at `work/source/moflex-cli/moflex.exe`.

```powershell
$env:PYTHONUTF8 = '1'
python -m pip install pyctr==0.7.6 Pillow==10.4.0 numpy==1.24.4
py -3.11 -m pip install etcpak==0.9.15 texture2ddecoder==1.0.6 Pillow==13.0.0
```

## First build

Extract the movies from your dump, render the included English captions and verify frame counts and audio packet hashes. Allow several gigabytes for intermediate files. Repeat this section after changing the captions.

```powershell
python tools/filmcheck.py --extract --write
python tools/subtitle.py --write
python tools/filmcheck.py --write
```

The movie manifest pins the local outputs. Keep the movie cache in place for text-only work.

## Edit and verify

- Edit `tools/main*.txt`, `tools/ex*.txt` and `tools/like*.txt` in UTF-8. Leave the row ID and each `@` in order. Each marker inserts one matching command from your game. Use `~` for a manual line break. The first two main chapters use manual line breaks. Other scenes also wrap automatically.
- Edit [UI strings](../tools/ui.txt) in table order. Keep separators, formatting codes and placeholders intact. [Battle Book](../tools/book.txt) entries use a title, a vertical bar and the body. The small font has a 265-pixel line budget and a 44-character guard. The matching IPS changes two Battle Book row size constants on the pinned executable.
- Use [the editorial record](editorial.md) for an accuracy pass, a voice and clarity pass, then final proofreading. Generated JSON is overwritten by the build.

```powershell
python tools/ru.py --write
python tools/ledger.py --write
python tools/verify_scenes.py --write
python tools/font_sim.py
```

The first command reads the dump and writes the English overlay ZIP under `work/output/`. The ledger compares the archive to the source and translations. The scene check enforces three lines and a 310-pixel budget. The font simulation decodes the packed glyphs. Check the affected screens in the game as well, especially substitutions, scrollable descriptions and nameplates.

To compare a line, run `python tools/check.py "sc_MainText0101/0/22/1"`. Keep bilingual output, the generated glossary, source tables, screenshots, archives and saves local. Never commit Japanese dialogue or game data.
