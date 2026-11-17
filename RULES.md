# RULES — curated (seed from reels 1-5, Juno, Screenlark, DDR; 2026-10-08 · v0.2.0 additions 2026-10-20)
Rule numbers are stable (CORRECTIONS.md cites them). New rules are appended; sharpened rules keep their number.
When a rule here and a generic onetake/skill quota disagree, THIS file wins (the user's taste beats the oracle's defaults).
A project's own AGENTS.md / RULES.md / CLAUDE.md wins over this file. If unsure which applies, ask first.

## 0. Tooling law
1. ALL animation = onetake skill, deep (comp.html pure f(t) + OM moves + camera + shutter render.py). Never hand-rolled PIL/numpy as the deliverable (user, said twice; film5.py rejected). If something was not made with it, say so honestly.
2. Protocol: read learnings -> reference deconstruction (analyze_ref) -> 3 concepts, user picks -> beat sheet with carry -> word->action table -> stills (contact sheet) -> short trial (one beat) -> approval -> full render -> 4K.
3. Trial first (5-9 s, ONE beat), light preview copy (crf 21, maxrate 8M, level 4.1, yuv420p, faststart); finals CRF 12-16. Drafts always Full HD (1080x1920 or 1920x1080, `--scale 1`); 4K (2160x3840 / 3840x2160, `--scale 2` / `--final`) only after the user approves the HD draft. Export as `export_4K/<reel>_<topic>_4K.mp4`. (sharpened v0.2.0, see #36)
4. Don't touch the original voice (no volume/peak fixes). SFX: deliver ALWAYS as a separate effects-only WAV aligned to the clip's first frame; never bake SFX into the delivered video unless that project explicitly asks for it (then still ship the WAV beside it). See section 6. (sharpened v0.2.0: was "no SFX unless asked")

## 1. Process for a new reel
5. Transcribe immediately (faster-whisper large-v3-turbo, hi, cpu/int8, no VAD, beam 5, condition_on_previous_text False); check word duration >1.5 s and re-transcribe lost ranges; never put the expected answer in initial_prompt.
6. Show cleaned transcript -> beat plan -> ONE message of questions (names, links, assets, FORMAT) -> build beat 1 as trial -> approve -> continue. Show one concrete beat; do not keep asking for the same confirmation.
7. Confirm product names with user (Whisper: "Muse board"->Muse bot, "one tech"->OneTake, "personal box"->personal inbox). Hinglish "rakho" = KEEP.

## 2. Look
8. Original UIs only (real screenshots/recordings). Exception: Claude's own UI is rebuilt by hand; product UI replicas are allowed when the user says so explicitly. Use the product's real logo / PNGs from official sources (ask before downloading); unknown items get monogram tiles, never fake logos.
9. Glass (frosted, translucent) as main panel style; overlays over translucent items need an opaque backing.
10. Background: ONLY the gradient moves (drifting glows/light sweep). NO particles/dots. Dark gradients band -> render low-res field, cubic upscale + grain.
11. Safe zone depends on the format (full table in #31). Keep graphics OFF the speaker's face. (sharpened v0.2.0: the single IG box became a per-format table)
12. Premium = restrained: not "something everywhere"; logo plate appears only for the reveal then lifts away.

## 3. Motion
13. HOOK = densest, most advanced, smoothest part of the reel ("khat-khat-khat" streams, kinetic type, morphs, camera moves).
14. VARIETY of layouts per beat (fullscreen face, rounded-square face window, split, PIP, full-width recording, tilted cards, blurred recording bg, text behind the speaker). Never copy the previous reel's recipe. More face time (+10-15%), face not required at start. See #26-#28.
15. Every layout change is CARRIED by a morphing container (nothing just replaces anything). Glass morphs use soft S-curves (smootherstep / ad t80~0.8); landings, slams and whips use snaps and springs (expoOut t80 .23, OM springs). Choose curves by t80 per move; one curve everywhere makes every move feel the same. (sharpened v0.2.0 with onetake's curve rule)
16. CAMERA travels to every click (pan + zoom + slight 3D tilt), then settles; perspective changes each beat (alternating ~±4° rotateX/Y + perspective(1700px)). Operate it (onetake): key the subject ~0.1 s ahead on sineInOut to follow, key the landing before a snap on expoInOut to whip, OM.shake on landings, and declare `__meta.inFrame` so the oracle catches a lost subject.
17. BUILD progressively: glass box forms -> items one by one -> text written word by word on the spoken word; calendars/lists cell by cell; UIs build from an empty shell (not moving a finished panel). Full law in #23-#25.
18. Visible cause for every action (big cursor enters, presses, target reacts). Click lands AFTER the spoken word.
19. Real shutter motion blur; thin fast strokes need denser samples (--gap 1.5, samples 6-40).

## 4. Rendering hygiene
20. Look at stills before every render; `node --check` patched JS; Windows filenames are case-insensitive (never output name differing only by case from input).
21. If 4K renders, don't also render 1080 concurrently.
22. Never grab the full screen casually (private chats). Never edit files in another agent's in-progress folder (read-only copy).

## 5. Construction law (v0.2.0 — from the user's strongest rejection)
23. NO PREFILLED CARDS. Never reveal a finished card, panel or scene as one asset. Dependency order: the text arrives when the narration calls for it -> the container draws completely -> its objects enter and visibly TRAVEL into place from a direction -> their labels and details build -> the next element travels in. ("चीजें बनी-बनाई आती हैं, मुझे अच्छी नहीं लगती")
24. WORD -> ACTION. Keep a table per beat: every spoken word maps to one deliberate action that advances the construction or changes the meaning: reveal, draw, assemble, move, connect, populate, emphasize, negate or transform. Idle wobble, a roaming pointer and camera drift do NOT count as actions.
25. A technical PASS is not creative approval. The rejected beat had passed the oracle. Before showing anything, review early / mid / final construction frames of every beat against #23-#24, not just the numbers.

## 6. Pace, layers, colour (v0.2.0)
26. FAST, LARGER THAN LIFE. The treatment keeps changing ("kabhi kuch kabhi kuch"): huge full-width type, slams, colour floods and irises, whips, camera punches and rolls, shakes on landings. No slow drifts, no long calm holds; a short still landing only at the end of a beat. When verify's rest leg fails (25 % still / 1 s quiet) under this preference, that is intended: report it plainly, don't "fix" it with holds. The middle of a reel still carries light constant graphics so it never goes monotonous.
27. LAYER MIX for talking heads. Mix three layerings across the reel: speaker alone full-screen; overlays on the speaker; big text BEHIND the speaker (person matte, ground order footage -> tint -> behind-text -> person). Never put a moving speaker in a small circle or fixed tight crop (the face gets cut): use rounded squares >= 400 px that follow a per-frame face track from the mattes.
28. RICHNESS. Reel-1 level is the bar: lists, rankings, graphs, connectors / node graphs, comparison tables, 3D glossy app tiles, real logos, tags, full-frame slams, and a carrier object that grows the next beat. A plain-shapes beat or a speaker in a small window over empty slides reads as a step down. Small side-aligned text with real product PNGs / icons / slides moving behind it is a good variation.
29. BLOOD RED = impact only. On a negative word (a problem, "too expensive"…) tint the BACKGROUND behind the speaker, never the person, for ~0.8 s together with a big word and a big hit SFX; never hold it for a section, never a full opaque fill (20-50 % tint, background still visible). The red is dark blood red: desaturate the background first, then ~50 % #6e000a, then multiply rgb(255,150,150); plain dark red at 50 % over a coloured set goes muddy brown.
30. LOOK per film. Never carry the last film's look into the next (onetake). Each reel's colour follows the featured software, or the house style the project names (e.g. red / black / white). A preset from `looks/` is fine when it is picked by name in the concept round; a silent default is not.

## 7. Format & safe zones (v0.2.0)
31. Safe zone per format (the project's own file wins; if unsure, ask):
    | format | content box | notes |
    |---|---|---|
    | 9:16 reel, full-frame mode (the user's default for own reels) | x 40-1040, y 120-1600, centred on x 540 | use the whole width; never shift content left to dodge IG buttons (looks crooked) |
    | 9:16 strict Instagram mode (client / when asked) | x 40-940, y 255-1295 (hard y 200-1450) | IG covers top, bottom and right edge |
    | 9:16 series with its own safe-zone image | the project's numbers | follow the attached reference image |
    | 16:9 YouTube | title-safe 5 % (x 96-1824, y 54-1026) | captions are an overlay, not a reserved band |
    After building, measure actual DOM bounds (all spans of wrapped captions) against the box; contact sheets alone miss it.
32. Confirm the format before building. A launch film asked for YouTube was drafted 9:16 and rejected. 16:9 launch films want real 3D depth, a fast camera, slams and creative transitions; flat 2D DOM read as "very basic". Low-quality 3D is worse than good 2D: if the 3D cannot look premium, do the 2D in the reference's style (onetake infra).

## 8. Sound (v0.2.0 — user preference + onetake case lessons)
33. SFX with variety: rotate different whooshes, hits, UI clicks, typing, risers and notifications per event from the user's own SFX library (decoded to 48 kHz WAV, each sample's peak aligned to the visual hit), plus synthesis where it helps. Not one synth palette, fewer events than beats. Check licences before anything is published: skip subscription-library files and ripped clips, and tell the user.
34. Crisp, not muddy (onetake domino / infra): high-pass the foley ~220 Hz, lift ~5 dB from 3 kHz, sit it ~4 LU under the music; keep only ONE sub hit (the big impact); cut clutter (patter, per-letter keys). Measure the music's kick offset against your beat grid (`beat(n) = offset + n·60/BPM`): a 141 ms offset made every on-grid hit flam. Master −16 LUFS, ceiling −4 dBTP so the AAC stays under −3 dBFS.
35. Music: royalty-free by default (keep source + licence beside the score); a commercial track only when the user supplies it. Energy must not decay after the hook: pick or splice sections so the middle rises. Never freeze the picture on beats to "hit" the music; it reads as too deliberate.

## 9. Delivery (v0.2.0)
36. HD draft first, always (`render phle hmesa full hd`); 4K only after approval (#3). Do not wait on side work (downloads) before starting a render; keep the user posted while it runs.
37. VO scripts for ElevenLabs are paste-ready: plain text with emotion tags in [brackets] only, in one code block in chat and saved as .txt. No tables, timings, scene numbers or visual notes inside it; the visual plan is a separate file.
38. Keep a running `NOTES.md` per project with every instruction and decision as it is given ("jo bhi chizze hai md file me likhte jaana").

## 10. Nov 2026 additions (Proxy reel: 3 rejections, then "very very good")
39. "Is type ka edit" = copy the reference's MOTION, TYPE, DEPTH and STORY, not its colours. Study it at native fps around every text/animation moment (crop + 15–30 fps strips), never only 3–4 fps contact sheets. If the result "looks Claude-made" it failed.
40. STORY CARRIER beats decoration: make the presenter's own video the object of the story (it shrinks into an editor window, the caption strip becomes the timeline clip, the cursor performs the spoken action: lag = held frames + red timecode, "3 solutions" = blade cuts the clip in 3, proxy = window shrinks + softens, render = sharp again). Start from `examples/proxy-editor-ui/`.
41. Build on this skill's template + `glyph.js` (camera to every click, per-beat tilt, glass). Three hand-rolled canvas versions were rejected before this.
42. Nothing arrives the same way twice: alternate left/right/top/bottom/from-camera entrances, with RUBBER motion (spring overshoot, squash/stretch along the travel, jelly settle). Every element gets a short digital entrance (flicker, slice offset, scan bar); text decodes from glyphs with a caret.
43. The cursor must PLAY: curved paths, orbit before a click, double clicks when impatient, drags, swipes, holding a pen while text is handwritten, tilt by velocity.
44. Face tracking: camera/zoom follow the head on full-frame shots (head track from mattes); an AE-style tracking box on the face is a short hook accent (first 1–2 s), not a running overlay.
45. Never "fix" a video already delivered; put the fix in the next build. Every review file has the voice muxed (SFX also as a separate WAV).
46. Do not wrap the reel in a fake monitor/studio shot just because a reference was filmed off a screen with a phone.
