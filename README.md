# Tales of the World: Reve Unitia — translation project

An English fan translation of the Japanese Nintendo 3DS cartridge **CTR-P-ATUJ**. The project covers the Tern and Nacht stories, character conversations, menus, combat help, UI graphics and movie captions.

## Contribute

We welcome proofreaders and playtesters, especially for the Nacht route, later battles and the staff roll. Join the [Retro Trans Discord](https://discord.gg/nZBZfTDfCP) or [open an issue](https://github.com/retro-trans/Tales-of-the-World-Reve-Unitia/issues).

For a text or layout problem, include the build number, route, stage, screenshot and steps to reach the screen. A suggested correction helps. Please keep game files and Japanese script dumps out of reports.

## Play it

**No patch has been published.** Version 0.2.6 is a local test build. This repository contains translation sources and tools. The game, test ZIPs, movies and saves are excluded.

### Apply

| Supported input | Identification | Download |
| --- | --- | --- |
| Japanese 3DS cartridge dump, 1 GiB, `.3ds` | CTR-P-ATUJ · title ID `000400000012F500` | None yet |

Verified base SHA-256

```text
0BFA7DF944038A8B360D72C8E0078F5DA79732365032B1335EA95E00D17C86EB
```

If you build locally, back up your saves and close the game first. Use the matching `romfs` and `code.ips` together. A mismatched executable patch can truncate Battle Book entries.

- **Azahar** — Open the game's mods directory. Copy the contents of `luma/titles/000400000012F500/` from your build into it. Check that `romfs/`, `code.ips` and `exefs/icon.bin` are directly inside the mods directory. Start Tern's story and check that the first battle objectives appear in English.
- **Luma3DS** — With game patching enabled, place `romfs/` and `code.ips` in `luma/titles/000400000012F500/` on the SD card. The icon override is for Azahar. Physical hardware remains untested.

Ordinary saves and suspend data worked in the tested emulator sequences. Compatibility with every save, game update or DLC is unverified.

## Check the translation

After a local build, look up a line by its stable table, group, row and field ID.

```powershell
python tools/check.py "sc_MainText0101/0/22/1"
```

The terminal shows the source and translation from your local files. Compare the first line with [the English scene input](tools/main0101.txt). For layout review, run `python tools/font_sim.py` and open `work/ui/ofl-simulation.png`.

## Translate it

Follow the [editing and build guide](docs/build.md) for the first extraction and movie setup. Edit the English scene files, preserve each command marker, then rebuild and check the archive.

```powershell
python tools/ru.py --write
python tools/ledger.py --write
python tools/verify_scenes.py --write
python tools/font_sim.py
```

## What is here

| Path | Purpose |
| --- | --- |
| [tools](tools/) | English scripts, UI strings, artwork layouts, extraction and build code |
| [Movie captions](work/translation/en/subtitles/) | Four English subtitle tracks and the opening title strip |
| [Font files](tools/fonts/) | Lato and its license |
| [Editorial record](docs/editorial.md) | Terminology, voice and review decisions |
| [Scene counts](docs/scenes.json) · [Table coverage](docs/coverage.json) | Translation inventory |
| [Font measurements](docs/font-simulation.json) · [Movie checks](docs/movies.json) | Static layout and media verification |

## Using these tools

The tested Windows setup uses Python with pyctr, Pillow and NumPy, a Python 3.11 texture helper, FFmpeg with libass and MoflexTool. See [prerequisites and commands](docs/build.md) for versions, file locations and verification steps.

## Do not sell this

Supply your own copy of the game. Noncommercial forks and further translations are welcome with credit and the applicable notices. Original tools use PolyForm Noncommercial 1.0.0. Original translation and documentation contributions use CC BY-NC 4.0. See [LICENSE.md](LICENSE.md) for the scope and exclusions.

## Credits

- **pow** — Project lead.
- **OpenAI Codex** — AI assistance with translation, editing, tool development and emulator checks.
- **Łukasz Dziedzic** — [Lato](tools/fonts/README.md), under the SIL Open Font License 1.1.
- **Tools** — [pyctr](https://github.com/ihaveamac/pyctr), [Pillow](https://python-pillow.org/), [NumPy](https://numpy.org/), [etcpak](https://pypi.org/project/etcpak/), [texture2ddecoder](https://pypi.org/project/texture2ddecoder/), [FFmpeg](https://ffmpeg.org/), [MoflexTool](https://github.com/koori0831/MoflexTool) and [Azahar](https://github.com/azahar-emu/azahar).
- [Staff reading references](tools/credits_sources.json) document the sources used to check names.

## Status

Build 0.2.6 passed archive readback for **15,839 translated fields**, including **12,536 dialogue fields across 190 tables**. The project also includes 100 modified JTEX textures, one BCTEX texture and five captioned or relabeled movies. Static checks cannot establish that every screen renders correctly.

Earlier Azahar tests cleared three Tern stages, using reduced enemy HP on stages two and three. All 30 Battle Book pages were checked on 0.2.5. Version 0.2.6 corrected Natalia's nameplate and passed a replay of the Rufres Town item sequence.

Human proofreading coverage has not been measured. Twenty-one staff readings remain provisional. Full campaign playthroughs, late movie triggers, staff roll playback and physical 3DS testing remain open. See the [change log](CHANGELOG.md).
