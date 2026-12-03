"""Prépare les photos d'archive du musée v3 : recadrage, passage dans la palette de la salle, WebP ≤ 200 Ko.

Les originaux viennent de Wikimedia Commons (voir assets/images/CREDITS.md) et ne sont pas versionnés.
Usage :
    python tools/images.py --src <dossier des originaux> [--chrome C:/chemin/chrome.exe]
Le dossier source contient les fichiers nommés comme la clé `src` ci-dessous (00.jpg, 01.jpg…).

Le traitement se fait dans Chromium (canvas 2D), sans bibliothèque d'image Python :
- salle 1 : trame de points (similigravure) encre bleu nuit sur papier journal ;
- salle 2 : bichromie noir bleuté → argent froid (image de journal télévisé) ;
- salle 3 : bichromie brun très sombre → ambre clair (palette de la salle).
"""
import argparse, base64, json, os, pathlib, sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'images'

# room palettes: dark → light
TONE = {
    1: dict(dark='#0b1630', light='#e7e9ee', halftone=True),
    2: dict(dark='#05070b', light='#d9e6f4', halftone=False),
    3: dict(dark='#1a0802', light='#ffd2ad', halftone=False),
}
# crop = [x0, y0, x1, y1] as fractions of the source; size = output in px; bg = fill under transparent pixels
JOBS = [
    dict(out='s1-pluton', src='00.jpg', room=1, crop=[0, .125, 1, .875], size=[640, 480], gamma=0.6),
    dict(out='s1-iphone', src='01.jpg', room=1, crop=[.055, 0, .944, 1], size=[640, 480], gamma=1.15),
    dict(out='s1-blocs', src='02.png', room=1, crop=[0, 0, .62, 1], size=[640, 480], bg='#ffffff', fit='contain', halftone=False),
    dict(out='s1-cms', src='03.jpg', room=1, crop=[.06, 0, .94, 1], size=[640, 480], gamma=0.6),
    dict(out='s2-ligo', src='04.jpg', room=2, crop=[0, .1, 1, .944], size=[960, 540]),
    dict(out='s2-cop21', src='05.jpg', room=2, crop=[.265, 0, .738, 1], size=[960, 540]),
    dict(out='s2-falcon9', src='06.jpg', room=2, crop=[0, .08, 1, .924], size=[960, 540], gamma=0.8),
    dict(out='s2-m87', src='07.jpg', room=2, crop=[0, .219, 1, .781], size=[960, 540], gamma=0.9),
    dict(out='s3-arn', src='08.png', room=3, crop=[0, .3, 1, .71], size=[640, 480], bg='#ffffff', invert=True),
    dict(out='s3-proteine', src='09.png', room=3, crop=[0, .12, 1, .87], size=[640, 480], bg='#000000'),
    dict(out='s3-webb', src='10.jpg', room=3, crop=[0, .13, 1, .87], size=[640, 480], gamma=0.9),
    dict(out='s3-nif', src='11.jpg', room=3, crop=[.48, .17, 1, .675], size=[640, 480]),
]

JS = r'''
async ({ data, job, tone }) => {
  const img = new Image(); img.src = data; await img.decode();
  const [W, H] = job.size, c = document.createElement('canvas'); c.width = W; c.height = H;
  const x = c.getContext('2d', { willReadFrequently: true });
  const [x0, y0, x1, y1] = job.crop, sw = (x1 - x0) * img.naturalWidth, sh = (y1 - y0) * img.naturalHeight;
  x.fillStyle = job.bg || '#000'; x.fillRect(0, 0, W, H);
  if (job.fit === 'contain') {
    const s = Math.min(W / sw, H / sh) * 0.92, dw = sw * s, dh = sh * s;
    x.drawImage(img, x0 * img.naturalWidth, y0 * img.naturalHeight, sw, sh, (W - dw) / 2, (H - dh) / 2, dw, dh);
  } else x.drawImage(img, x0 * img.naturalWidth, y0 * img.naturalHeight, sw, sh, 0, 0, W, H);
  const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
  const D = hex(tone.dark), L = hex(tone.light), g = job.gamma || 1;
  const px = x.getImageData(0, 0, W, H), d = px.data;
  const lum = new Float32Array(W * H);
  for (let i = 0; i < W * H; i++) {
    let l = (0.299 * d[i * 4] + 0.587 * d[i * 4 + 1] + 0.114 * d[i * 4 + 2]) / 255;
    if (job.invert) l = 1 - l;
    l = Math.pow(Math.min(1, Math.max(0, l)), g);
    l = l * l * (3 - 2 * l) * 0.35 + l * 0.65;            // a little more contrast in the mid-tones
    lum[i] = l;
  }
  if (!tone.halftone || job.halftone === false) {
    for (let i = 0; i < W * H; i++) for (let k = 0; k < 3; k++) d[i * 4 + k] = D[k] + (L[k] - D[k]) * lum[i];
    x.putImageData(px, 0, 0);
  } else {
    // newspaper halftone: ink dots on a 45° grid, dot area = darkness
    x.fillStyle = tone.light; x.fillRect(0, 0, W, H);
    x.fillStyle = tone.dark;
    const cell = 6, a = Math.PI / 4, ca = Math.cos(a), sa = Math.sin(a), R = Math.hypot(W, H);
    for (let v = -R; v < R; v += cell) for (let u = -R; u < R; u += cell) {
      const px_ = W / 2 + u * ca - v * sa, py = H / 2 + u * sa + v * ca;
      if (px_ < -cell || py < -cell || px_ > W + cell || py > H + cell) continue;
      const sx = Math.min(W - 1, Math.max(0, Math.round(px_))), sy = Math.min(H - 1, Math.max(0, Math.round(py)));
      const dark = 1 - lum[sy * W + sx];
      if (dark < 0.04) continue;
      x.beginPath(); x.arc(px_, py, Math.sqrt(dark) * cell * 0.62, 0, Math.PI * 2); x.fill();
    }
  }
  for (let q = 0.86; q >= 0.4; q -= 0.08) {
    const url = c.toDataURL('image/webp', q);
    if (url.length * 0.75 < 195 * 1024) return url;
  }
  return c.toDataURL('image/webp', 0.4);
}
'''


def main(src, chrome):
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(**({'executable_path': chrome} if chrome else {}))
        p = b.new_page()
        p.goto('about:blank')
        for job in JOBS:
            raw = (src / job['src']).read_bytes()
            mime = 'image/png' if job['src'].endswith('.png') else 'image/jpeg'
            data = f'data:{mime};base64,' + base64.b64encode(raw).decode()
            url = p.evaluate(JS, dict(data=data, job=job, tone=TONE[job['room']]))
            out = OUT / f"{job['out']}.webp"
            out.write_bytes(base64.b64decode(url.split(',', 1)[1]))
            print(f"{out.name:20s} {out.stat().st_size / 1024:6.1f} Ko")
        b.close()


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True, type=pathlib.Path)
    ap.add_argument('--chrome', default=os.environ.get('CHROME_PATH'))
    a = ap.parse_args()
    main(a.src, a.chrome)
