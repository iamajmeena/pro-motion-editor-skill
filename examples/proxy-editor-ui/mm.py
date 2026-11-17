"""python mm.py A B -> reedit/part12-v2/mm/NNNN.png person mattes for reedit/part12/fm frames A..B (MediaPipe selfie_multiclass, same as tools/matte.py)."""
import sys, numpy as np, mediapipe as mp, cv2
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
fm = HERE.parent / 'part12' / 'fm'; mm = HERE / 'mm'; mm.mkdir(exist_ok=True)
A, B = int(sys.argv[1]), int(sys.argv[2])
opts = mp.tasks.vision.ImageSegmenterOptions(base_options=mp.tasks.BaseOptions(model_asset_path=str(HERE.parent.parent / 'models' / 'selfie_multiclass_256x256.tflite')),
                                             running_mode=mp.tasks.vision.RunningMode.IMAGE, output_confidence_masks=True)
seg = mp.tasks.vision.ImageSegmenter.create_from_options(opts)
prev = None
for f in range(max(1, A - 3), B + 1):          # 3 warm-up frames so the temporal smoothing has no seam between chunks
    rgb = np.asarray(Image.open(fm / f'{f:04d}.jpg').convert('RGB'))
    res = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
    bg = res.confidence_masks[0].numpy_view().astype(np.float32)
    a = np.clip((1 - bg - .25) / .5, 0, 1); a = cv2.GaussianBlur(a, (0, 0), 1.2)
    if prev is not None: a = .7 * a + .3 * prev
    prev = a
    if f < A: continue
    out = np.zeros(a.shape + (4,), np.uint8); out[..., :3] = 255; out[..., 3] = np.round(a * 255)
    Image.fromarray(out, 'RGBA').save(mm / f'{f:04d}.png')
print('mattes', A, B)
