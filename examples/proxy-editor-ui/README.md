# Proxy reel — editor-UI carrier (DDR Day 6, Nov 2026)
The build that finally passed after three rejected versions ("very very good" on v4; v5/v6 add the creator's notes).
- `comp_v4_approved.html` — the approved direction: reel9x16 template + OM.camera keys to every click + GM.applyTilt + GM.glass.
  The presenter's own video shrinks into an editor window, the caption strip slices off and becomes the timeline clip, a hand cursor does what the voice says.
- `comp_v6.html` — + digital entrances (`dig`), scramble/decode text (`typed`), rubber motion (`el`/`withEl`: spring overshoot, squash/stretch, jelly),
  Catmull-Rom hand cursor (orbit before clicks, velocity tilt, trail, double clicks, drags, holds the pen), parallax via `OM.view(depth)`,
  face-tracked camera/zoom (`face.js` from mattes), words behind the presenter (person matte), V1/A1 timeline, segment previews, AE face box (first 2 s only).
- `PLAN-v4.md` — word → action plan. `REFERENCES.md` — what the 5 reference reels actually do. `face_track.py`, `mm.py` — mattes + head track.
- `build_sfx6.py` — real-sample SFX cue builder (one file per moment, no repeats, separate WAV). `patch_v6.py` — the v5→v6 diff as code.
Media (footage frames, voice, mattes) is not included.
