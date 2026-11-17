"""Head position per frame from the person mattes (part12-v2/mm). Writes face.js: window.FACE=[[x,y],...] (head centre, smoothed)."""
import numpy as np, json
from PIL import Image
from multiprocessing import Pool
from pathlib import Path
MM = Path(__file__).resolve().parent.parent / 'part12-v2' / 'mm'
def one(i):
    a = np.asarray(Image.open(MM / f'{i:04d}.png'))[..., 3] > 128
    rows = np.where(a.sum(1) > 40)[0]
    if not len(rows): return None
    y0 = rows[0]; reg = a[y0:y0 + 260]
    ys, xs = np.nonzero(reg)
    return [float(xs.mean()), float(y0 + ys.mean())]
if __name__ == '__main__':
    n = len(list(MM.glob('*.png')))
    with Pool(16) as p: P = p.map(one, range(1, n + 1))
    last = [540, 640]
    P = [q if q else last for q in P]
    A = np.array(P); k = 9
    S = np.array([A[max(0, i - k):i + k + 1].mean(0) for i in range(len(A))])
    open('face.js', 'w').write('window.FACE=' + json.dumps([[round(x, 1), round(y, 1)] for x, y in S]) + ';')
    print(n, 'frames; x range', S[:, 0].min().round(), S[:, 0].max().round(), 'y range', S[:, 1].min().round(), S[:, 1].max().round())
