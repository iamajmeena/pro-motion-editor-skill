# WORKFLOW — a new video, start to finish (what Claude does)

0. Read `RULES.md`, `GOTCHAS.md`, and the project's own AGENTS.md / RULES.md (they win). Everything is built in onetake style (comp.html pure f(t) + OM moves + shutter render).
   Confirm the format (9:16 reel / 16:9 YouTube) and pick the safe-zone row from RULES #31. Open `NOTES.md` in the project and log every instruction as it comes.
1. `python scripts/new_reel.py <Name> <source>`  -> project + face frames + audio + transcript (+ flags.txt).
2. Show the cleaned transcript with timestamps. Resolve every line in `flags.txt` (lost speech / stretched words).
3. Beat plan: per time range -> layer (speaker full-screen / overlay on speaker / text behind speaker / rounded-square face window / split / full-width recording / tilted cards), what is built, which spoken word triggers it, where the camera goes, how each beat CARRIES into the next. Hook = densest beat. Mark the negative words that get the blood-red impact (RULES #29).
4. Ask the user ONE message: product names (confirm spellings), links, screenshots/recordings, real logos to fetch, style / house colours, format + safe zone.
5. Reference deconstruction if the user gave refs: `python scripts/analyze_ref.py ref.mp4 --out ana/` (read sheets, not 60 frames). Note still % and cut count: a draft at 62 % still against a reference at 8.5 % was rejected as slow.
6. Three concepts that differ in their central idea, each with its look (`python scripts/look.py sheet`, or the product's colours, or the project's house style). The user picks.
7. Word -> action table for beat 1 (every spoken word = reveal / draw / assemble / move / connect / populate / emphasize / negate / transform; RULES #24).
8. Build BEAT 1 only: edit `<Name>/comp.html` (start from the starter), `python scripts/vstills.py` contact sheet of early / mid / final construction frames -> fix -> 5-9 s trial
   `render.py --width 1080 --height 1920` -> `make_preview.py` -> user approves -> next beat. Log every correction in `CORRECTIONS.md` at once.
9. Sound: SFX from the user's library (varied per event, peaks on the hits; RULES #33-#35) mixed to a separate `sfx-<name>.wav` aligned to frame 0. The video keeps only the original voice.
10. Full render in Full HD -> approval -> 4K (`--scale 2` / `--final`), exported with a clear name; original audio untouched; SFX WAV beside it.
11. `verify_promo.py` before showing; report its legs plainly (a rest-leg FAIL under the fast-pacing rule is expected). A PASS is not approval: look at the frames.

Voice-over scripts (ElevenLabs): plain text + [emotion tags] only, one code block + a .txt (RULES #37).

YouTube / 16:9: same loop with `--width 1920 --height 1080`; use `templates/comp.html` (landscape) as the base, chapters as beats, title-safe 5 %.
Launch films in 16:9 want real 3D depth, a fast operated camera, slams and creative transitions (RULES #32). Add what you learn to `RULES.md`.
