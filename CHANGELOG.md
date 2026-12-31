# Change log

## 0.8.0 — First public English release

- Packaged a full xdelta for the original Japanese CTR-P-ATUJ cartridge dump. It reconstructs the tested 0.2.6 overlay ZIP without changing the game image.
- Added the Nintendo 3DS title ID to the Retro Trans game library. The release includes a build manifest, SHA-256 checksums and a round-trip report.
- No previous public edition, upgrade route or DLC package applies. Hardware testing and full playthroughs remain open.

## 0.2.6 — Natalia’s status name

- Moved the lettering into the original 156 × 11 area so both capital Ls in Natalia L.K. Lanvaldear retain their bottom strokes. Only Name_015natalia.jtex changed in the ZIP.
- Replayed the Rufres Town item sequence without assists. Verified Stats, Profile and Panacea Bottle.
- Archived 0.2.5 as a verified xdelta.

## 0.2.5 — Full-width Battle Book

- Reflowed the Battle Book using measured OFL glyph widths. Preserved the words and manual paragraph breaks. Turn Order now uses six lines instead of nine.
- Raised the two Battle Book row limits in the revision-specific code.ips. Install it with the new RomFS. Older code patches truncate the text.
- Archived 0.2.4 as a verified xdelta. Added a per-line screenshot check.

## 0.2.4 — OFL English typeface

- Switched runtime Latin text, generated English graphics, subtitles and the opening strip to Lato Bold. Bundled the SIL OFL notice. Original game logos, Japanese glyphs and existing decorative art remain.
- Added ZIP font simulation and screenshot comparison. Corrected the small-font simulation to use five-pixel spaces. Verified glyph coverage in 15,839 fields, checked all 19 subtitle cues for inclusion and preserved original movie audio.
- Rebuilt twice with identical hashes. Archived 0.2.3 as a verified xdelta. Physical 3DS testing remains outstanding.

## 0.2.3 — Save records, world map and profiles

- Shortened record labels and restored numeric counters and time punctuation. Reflowed 42 summaries and 44 biographies and shortened the notes prompt.
- Verified B01–B06 on an unassisted boot. Tested three stages in Azahar, using reduced enemy HP for the last two in a disposable profile. Added the playtest driver, replay notes and evidence index.
- Retained verified deltas for 0.2.1 and 0.2.2. The 0.2.3 ZIP contains no gameplay assist.

## 0.2.2 — Battle Book and defeat screen

- Fitted all 30 help pages to the in-game text area and aligned the final word of the defeat message. These changes received their visual checks in 0.2.3.

## 0.2.1 — English text and artwork follow-up

- Added 38 staff name renderings. Parallel credits support 17. The other 21 are provisional and listed by ID in tools/credits_sources.json. Updated credit artwork, font notices and the series name.
- Translated the title strip, illustrator credits, town map, status buttons, legacy stat sheets, battle labels, debug menu and dummy text. Removed cropped Japanese fragments. Verified 15,839 table fields, 97 JTEX files and one BCTEX file.
- Added 19 fixed strings in a revision-specific code.ips for battle conditions, alternative objectives, toggles and mode labels. The previous RomFS-only installation left “Defeat all foes” and “Party wiped out” in Japanese. Added Azahar title metadata.
- Localized the opening movie's title card and preserved the original audio packet hash and all 2,661 frames. No lyrics were added.
- Archived 0.2.0 as an xdelta after verifying reconstruction. Local test only.


## 0.2.0 — local English test build

- Completed the active dialogue in 34 main, nine EX and 147 affinity tables. Added profiles, artes, Battle Book entries, world map summaries, boss text and credits. Verified 15,763 edited fields and retained 38 staff names in Japanese pending confirmation.
- Expanded localized artwork to 92 textures including the notice, tutorial illustrations, skills, nameplates, save information and staff headings. Fixed spacing in battle descriptions after observing Demon Fang in Azahar.
- Added 19 English captions to four story clips. Verified frame counts and original audio packet hashes. Left both opening assets unchanged.
- Added script, credit and movie checks, a per-field ledger and 24 indexed captures. Tested both introductions, battle actions and an ordinary save and reload. See [remaining checks](README.md#status).
- Archived 0.1.0 as a delta against the pinned cartridge image. No release published.


## 0.1.0 — local English test build

- Added read-only RomFS extraction and LZ11 compression with IdxRes string relocation, source fingerprints, glossary and per-table coverage.
- Inserted 1,859 fields across 49 tables. Includes the first two Tern story scripts, battle and system menus, options, item and equipment text, skills, map names, arena mission text, character and enemy names.
- Added 43 localized JTEX resources including 34 tutorial pages, status headings, story selection, dialogue help and confirmation labels. Some examples within the tutorial images retain Japanese.
- Added native font previews, ZIP verification, a muted Azahar launcher and a frame-based replay. Retained original fonts and code.
- Corrected clipped Defaults label, long dialogue lines, duplicate scene skip wording and tutorial page navigation during testing.

This is an incomplete patch. See README.md#status for outstanding translation and testing.


