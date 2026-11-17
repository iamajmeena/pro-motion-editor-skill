"""SFX for Part 12 · Proxy · reference-style edit. Real samples only (D:/claude/Scripting/sfx-library), one file per moment, no file twice.
Times come from film.js events (K(i) = Whisper word start - 40 ms, same timing.js). Output: sfx-v6.wav (SFX only, 48 kHz stereo) + SFX-CUE-SHEET-v6.md.
"""
import subprocess, numpy as np, os, wave, json, re
L = r"D:\claude\Scripting\sfx-library"
S = "SFX50+\\SFX50+\\SFX50+\\"; K_ = "Kenyset SFX Pack\\Kenyset [FREE SFX PACK]\\"; R = "Raieum SFX Collection\\"; W = "15-WAV Whoosh Riser Typing\\"
SR = 48000
s = open('timing.js', encoding='utf-8').read(); T = json.loads(s[s.index('{'):s.rindex('}') + 1])
K = lambda i: T['words'][i]['t'] - 0.04
TOTAL = T['dur'] + 0.2
# (time, file, align, peak dBFS, max seconds, skip seconds, what happens)
CUES = [
 (0.10, R+"text [layer4, short].mp3", 'start', -14, 0.9, 0, "DaVinci Resolve types"),
 (0.55, R+"whoosh 3.mp3", 'peak', -11, 0.8, 0, "arrowhead flies"),
 (0.84, R+"Ni Sound - Soft UI - Short Swipe High.wav", 'start', -14, 0.5, 0, "AE box + handles"),
 (K(3), S+"02_Deep_Bass_Impact.wav", 'peak', -3, 0.7, 0, "HEAVY slams behind the head, red flood"),
 (3.0, K_+"whoosh-velocity-383019.mp3", 'peak', -7, 1.4, 0, "frame shrinks into the window, strip becomes the clip"),
 (3.15, R+"zoom (3) (1).wav", 'peak', -12, 1.0, 0, "window rubber bounce"),
 (3.32, S+"16_Sharp_Transition_Hit.wav", 'peak', -6, 0.3, 0, "window lands"),
 (3.2, K_+"ui-sounds-pack-2-sound-1-358893.mp3", 'peak', -13, 0.6, 0, "toolbar slides in"),
 (3.78, K_+"mouse-click-290204.mp3", 'peak', -7, 0.4, 0, "hand clicks PLAY"),
 (4.15, K_+"sfx-erreur-363728.mp3", 'peak', -11, 0.8, 0, "LAG pill"),
 (4.21, S+"04_Tiny_Glitch_Tick.wav", 'peak', -12, 0.2, 0, "stutter jump"),
 (4.93, S+"13_Sharp_Electronic_Tick.wav", 'peak', -13, 0.3, 0, "stutter jump"),
 (5.65, R+"Click Digital 03 (1).wav", 'peak', -13, 0.3, 0, "stutter jump"),
 (8.32, K_+"swoosh-sound-effect-for-fight-scenes-or-transitions-2-149890.mp3", 'peak', -7, 0.4, 0, "blade cuts the clip into three"),
 (8.36, S+"03_Metallic_Click.wav", 'peak', -9, 0.2, 0, "cut"),
 (9.45, R+"hover.mp3", 'peak', -14, 0.6, 0, "hover segment 1"),
 (10.25, K_+"soft-ui-pop-light-minimal-click-451232.mp3", 'peak', -14, 0.5, 0, "hover segment 2"),
 (11.05, K_+"minimal-pop-click-ui-11-198311.mp3", 'peak', -14, 0.5, 0, "hover segment 3"),
 (K(27), K_+"ui-pop-sound-316482.mp3", 'peak', -10, 0.6, 0, "PROXY label, segment turns lime"),
 (K(28), K_+"ui-sounds-pack-3-7-359721.mp3", 'peak', -12, 0.6, 0, "RENDER CACHE label"),
 (K(31), K_+"ui-sound-374228.mp3", 'peak', -12, 0.6, 0, "RENDER IN PLACE label"),
 (K(38), K_+"ui-sound-off-270300.mp3", 'peak', -11, 0.8, 0, "segments 2 and 3 dim"),
 (18.24, K_+"App Click 11.wav", 'peak', -6, 0.3, 0, "hand clicks PROXY"),
 (18.55, S+"05_Cinematic_Whoosh_Rumble.wav", 'peak', -7, 1.6, 0, "lime floods the screen"),
 (18.95, S+"06_Secondary_Bass_Impact.wav", 'peak', -6, 1.2, 0, "lime lands"),
 (K(52)+.05, K_+"shine-6-268910.mp3", 'peak', -11, 1.4, 0, "crop corners + 4K pill"),
 (21.45, K_+"button-202966.mp3", 'peak', -9, 0.5, 0, "hand grabs the corner"),
 (21.8, R+"stretch (1).wav", 'peak', -9, 1.2, 0, "window shrinks, picture pixelates"),
 (21.95, K_+"flipcard-91468.mp3", 'peak', -10, 0.6, 0, "pill flips to HD PROXY"),
 (K(60)+.04, K_+"ui-processing-data-sequence-modern-interface-progress-02-230495.mp3", 'start', -14, 0.9, 0, "converting progress"),
 (24.1, K_+"success-340660.mp3", 'peak', -11, 1.0, 0, "for editing written"),
 (24.75, K_+"whoosh-end-384629.mp3", 'peak', -8, 1.6, 0, "lime drains"),
 (25.3, R+"Mouse Click (1).mp3", 'peak', -7, 0.4, 0, "hand clicks RENDER"),
 (25.62, S+"09_SciFi_Energy_Riser.wav", 'peak', -9, 1.2, 0, "window grows back sharp"),
 (K(83), R+"Ni Sound - Cute Interface - Clinking Chimes Notification.wav", 'peak', -11, 1.3, 0, "4K full quality + tick"),
 (K(88)+.1, K_+"swoosh-015-383769.mp3", 'peak', -8, 1.0, 0, "Blackmagic card slides in"),
 (K(98)+.1, K_+"swoosh-010-352856.mp3", 'peak', -8, 1.3, 0, "camera card slides in"),
 (31.1, K_+"confirm-tap-394001.mp3", 'peak', -7, 0.5, 0, "toggle ON"),
 (32.62, W+"Smooth Like A Butter Whoosh.wav", 'peak', -7, 1.6, 0, "blur-zoom back to full frame"),
 (32.95, S+"08_Final_Bass_Hit.wav", 'peak', -6, 0.3, 0, "full frame lands"),
 (K(121), R+"text [layer1, long].mp3", 'start', -15, 0.8, 0, "while editing types"),
 (K(121)+.45, R+"whoosh 5.mp3", 'peak', -11, 1.0, 0, "arrowhead"),
 (36.25, K_+"whoosh-arrow-start-243483.mp3", 'peak', -8, 1.2, 0, "frame shrinks into the window again"),
 (36.85, K_+"universfield-swoosh-023-454830.mp3", 'peak', -10, 1.2, 0, "clip slides up"),
 (K(129)+.1, K_+"pop-402324.mp3", 'peak', -10, 0.6, 0, "chips flip to HD"),
 (K(131)+.05, K_+"ui-pop-up-2-197887.mp3", 'peak', -11, 0.7, 0, "EDITING ON PROXY"),
 (39.65, R+"DA - Digital Click - 7.mp3", 'peak', -7, 0.4, 0, "hand clicks PLAY"),
 (40.3, R+"granular whoosh.mp3", 'peak', -11, 1.5, 0, "playhead glides"),
 (K(141), R+"TING SOUND EFFECT.mp3", 'peak', -11, 1.3, 0.5, "24 FPS SMOOTH"),
 (41.2, K_+"immersivecontrol-button-click-sound-463065.mp3", 'peak', -7, 0.4, 0, "hand clicks RENDER"),
 (42.4, S+"07_Glitch_Zap.wav", 'peak', -10, 0.5, 0, "chips flip HD to 4K"),
 (K(149), S+"11_Cinematic_Bass_Hit.wav", 'peak', -5, 1.5, 0, "4K QUALITY"),
 (K(152)+.1, R+"Menu Success (1) (1).mp3", 'peak', -10, 1.0, 0, "tick"),
 (44.7, R+"whoosh 4.mp3", 'peak', -7, 1.6, 0, "window expands to full frame"),
 (K(157), R+"text [layer2, long].mp3", 'start', -15, 0.7, 0, "RENDER CACHE types"),
 (K(158), R+"text [layer3, long].mp3", 'start', -15, 0.7, 0, "RENDER IN PLACE types"),
 (K(162), R+"03 Grand Hit A.wav", 'peak', -4, 2.0, 0, "NEXT REEL"),
 (0.05, S+"11_Data_Static_Burst.wav", 'peak', -15, 0.5, 0, "DaVinci Resolve decodes"),
 (3.46, K_+"interface-digital-de-texto-text-digital-interface-218128.mp3", 'start', -15, 0.8, 0, "smooth play? decodes"),
 (3.34, S+"04_Glitch_Static_Riser.wav", 'peak', -13, 0.6, 0, "window lands with a glitch"),
 (4.95, R+"Click 07 (1).wav", 'peak', -10, 0.3, 0, "impatient double click 1"),
 (5.1, R+"Click 09 (1).wav", 'peak', -10, 0.3, 0, "impatient double click 2"),
 (5.62, R+"Click 10 (1).wav", 'peak', -10, 0.3, 0, "click again"),
 (6.9, R+"whoosh-blow-flutter-shortwav-14678.mp3", 'peak', -12, 0.9, 0, "cursor scrubs along the text"),
 (8.68, R+"paper.mp3", 'start', -14, 0.8, 0, "three solutions handwritten"),
 (12.12, R+"Beatbox Click 01 (1).wav", 'peak', -11, 0.3, 0, "click PROXY label"),
 (12.76, R+"Beatbox Click 02 (1).wav", 'peak', -11, 0.3, 0, "click RENDER CACHE label"),
 (14.18, R+"Beatbox Click 03 (1).wav", 'peak', -11, 0.3, 0, "click RENDER IN PLACE label"),
 (16.3, K_+"quick-double-swish-sfx-230502.mp3", 'peak', -9, 1.4, 0, "cursor swipes the other two away"),
 (K(64)+.02, R+"paper (lowercase).mp3", 'start', -14, 0.8, 0, "for editing handwritten"),
 (K(121)+.1, S+"09_High_Tech_Burst.wav", 'peak', -11, 1.0, 0, "EDITING rises behind the head"),
 (K(127), R+"Digital Text 03 (1) (1).mp3", 'start', -15, 0.8, 0, "your 4K footage decodes"),
 (36.95, K_+"bubble-pops-272427.mp3", 'peak', -12, 0.8, 0, "chips drop into the clip"),
 (37.02, R+"Beatbox Click 04 (1).wav", 'peak', -11, 0.3, 0, "click chip 1"),
 (37.14, R+"Click Digital 01 (1).wav", 'peak', -11, 0.3, 0, "click chip 2"),
 (37.26, R+"Click Digital 02 (1).wav", 'peak', -11, 0.3, 0, "click chip 3"),
 (K(155)+.3, S+"01_Rising_Rumble_Impact.wav", 'peak', -6, 1.1, 0, "2 rises behind the head"),
 (0.4, R+"Phil Michalski - Sci fi servo UI heads up display high bleep .wav", 'peak', -14, 0.6, 0, "face box locks on"),
]
def load(rel):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(L, rel), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True)
    d = np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2); assert len(d) > 0, rel; return d
out = np.zeros((int(TOTAL * SR), 2)); used = set(); sheet = []
for t, f, al, pk, maxd, skip, why in sorted(CUES, key=lambda c: c[0]):
    assert f not in used, "repeat " + f; used.add(f)
    d = load(f)[int(skip * SR):]
    pidx = int(np.argmax(np.abs(d).max(axis=1)[:int(2.0 * SR)])) if al == 'peak' else 0
    start = int(round(t * SR)) - pidx
    seg = d[:int(maxd * SR) + pidx] if al == 'peak' else d[:int(maxd * SR)]
    seg = seg / np.abs(seg).max() * (10 ** (pk / 20))
    fi = min(int(.004 * SR), len(seg) // 4); fo = min(int(.12 * SR), len(seg) // 2); seg = seg.copy()
    seg[:fi] *= np.linspace(0, 1, fi)[:, None]; seg[-fo:] *= np.linspace(1, 0, fo)[:, None]
    if start < 0: seg = seg[-start:]; start = 0
    e = min(start + len(seg), len(out)); out[start:e] += seg[:e - start]
    sheet.append((t, os.path.basename(f), pk, why))
w = int(.1 * SR)
for i in range(0, len(out) - w, w):
    pk = np.abs(out[i:i + w]).max()
    if pk > 1.0: print(f"over {i / SR:5.2f}s peak {pk:.2f}")
soft = lambda x, k=.7, r=.28: np.where(np.abs(x) < k, x, np.sign(x) * (k + r * np.tanh((np.abs(x) - k) / r)))
out = soft(out); pcm = (out * 32767).astype(np.int16)
with wave.open("sfx-v6.wav", "wb") as wv:
    wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes(pcm.tobytes())
with open("SFX-CUE-SHEET-v6.md", "w", encoding="utf-8") as fh:
    fh.write("# Part 12 Proxy v6 - SFX cue sheet\n\nOne real sample per moment from the user's sfx-library, no file used twice, nothing synthesized. Times are seconds from the first frame of film-hd.mp4. File: `sfx-v6.wav` (48 kHz stereo, SFX only).\n\n| # | Time (s) | Sample | Peak dBFS | Moment |\n|---|---|---|---|---|\n")
    for i, (t, fn, pk, why) in enumerate(sheet, 1): fh.write(f"| {i} | {t:.2f} | {fn} | {pk} | {why} |\n")
print(len(sheet), "cues, dur", round(len(out) / SR, 2))
