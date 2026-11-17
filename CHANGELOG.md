# Changelog

## v0.3.0 — 2026-11-18
- **Editor-UI story carrier** (the approved Proxy reel): `examples/proxy-editor-ui/` (v4 approved comp, v6 with all creator notes, plan, reference study, face track, SFX builder).
- **RULES #39–#46**: copy motion/type/story not colours; story carrier; build on the template; varied rubber entrances + digital FX; a cursor that plays; face tracking (box only as a 1–2 s accent); never fix delivered videos; no fake monitor wrap.
- **`scripts/render_gpu.py`**: render.py variant with `--gpu` (Chromium ANGLE/D3D11 GPU raster), `--nvenc` (h264_nvenc encode) and default workers = all logical cores. onetake's render.py stays unchanged. Measured: GPU raster only ~4 % faster (capture + shutter averaging are CPU-bound), NVENC halves the encode step.
- GOTCHAS: CPU-only Chromium path, spring overshoot on big morphs, picture-only renders.

## v0.2.0 — 2026-10-20

### Merged from onetake (engine synced to feitangyuan/onetake 4157581, 2026-10-12)
- **Looks shipped**: `looks/looks.json` (six measured looks: paper, dusk, tabletop, ultramarine, riso, ember) + `looks/fonts/` (OFL faces and their licences). `scripts/look.py` was already included but had nothing to read.
- **Move gallery shipped**: `gallery/gallery.html` (one live demo per move) + `gallery/sheets/*.png` (six frames + speed graph per move, plus `looks.png`), needed by `scripts/gallery.py`.
- **Operated camera** rule (key the subject ~0.1 s ahead on sineInOut, key the landing before an expoInOut whip, `OM.shake` on landings, `__meta.inFrame`) → RULES #16.
- **Curves by t80**: soft S-curves for glass morphs, snaps/springs for landings; never one curve everywhere → RULES #15.
- **Never carry the last film's look**; looks are picked by name in the concept round → RULES #30.
- **Sound** from the domino and infra case notes: foley high-passed ~220 Hz, +5 dB from 3 kHz, ~4 LU under the music; a single sub hit; measure the music's kick offset against the beat grid; master −16 LUFS / −4 dBTP; royalty-free music by default; energy must rise after the hook; no picture freezes on beats → RULES #34-#35, TECHNIQUES.
- **Pacing measured against the reference** (still % and cut count), **low-quality 3D is worse than good 2D**, **real photos + SVG filters instead of canvas**, **FPV ride + stepped pull-back** in dense 3D runs → RULES #32, WORKFLOW 5, TECHNIQUES, REFERENCES.
- `requirements.txt`: added `scipy`, `matplotlib`, `opencv-python` (used by onetake's verify / analyze / gallery scripts).
- onetake's `lib/`, `scripts/`, `references/`, `templates/` were checked file by file: already identical to the latest upstream, so they are unchanged.

### New rules from the user's corrections (Oct 2026)
- **Construction law** (RULES #23-#25): no prefilled cards; dependency order text → container → objects travel in → labels/details; a word → action table per beat; a technical PASS is not approval.
- **Fast, larger than life** (#26): slams, floods, irises, whips, punches, shakes; no slow drifts; a rest-leg FAIL under this is intended and reported.
- **Layer mix** (#27): speaker full-screen / overlays / big text behind the speaker via person mattes; face-tracked rounded squares instead of circle crops.
- **Richness bar** (#28): lists, rankings, node graphs, tables, real logos, carrier objects; plain shapes and empty slides are a step down.
- **Blood red = impact only** (#29): ~0.8 s background tint on a negative word, person untouched, recipe for a non-muddy dark red.
- **Safe zones per format** (#31): full-frame centred mode, strict Instagram mode, project-specific mode, 16:9 title-safe; measure DOM bounds after building.
- **Format first** (#32): confirm 9:16 vs 16:9; 16:9 launch films want real 3D depth and a fast camera.
- **SFX always a separate WAV** (#4, #33): varied samples per event, peaks on the hits, licence checks.
- **HD draft before 4K** (#3, #36), **paste-ready VO scripts** (#37), **a running NOTES.md per project** (#38).
- SKILL.md protocol, non-negotiables and WORKFLOW.md rewritten around these; CORRECTIONS / TECHNIQUES / GOTCHAS / REFERENCES got the matching entries.

### Housekeeping
- Version recorded in SKILL.md frontmatter (`metadata.version`) and here.
- Personal export path in RULES #3 generalised to `export_4K/<reel>_<topic>_4K.mp4`.
- `.gitattributes` (`* -text`) so a Windows clone is byte-identical to the installed skill (no CRLF conversion on checkout).

## v0.1.1 — 2026-10-10
- Renamed to Pro-Motion Editor (skill id `pro-motion-editor`). Same contents as v0.1.0 plus README / installer updates.

## v0.1.0 — 2026-10-08
- First release (as SaaS Video Editor): onetake engine + glyph.js, rules from reels 1-5, Juno, Screenlark, DDR.
