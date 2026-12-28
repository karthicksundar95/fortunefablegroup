# Colours the opening film: deep green shadows, gold only where the picture is bright.
# uv run --with pillow --with numpy python tools/grade-film.py <black and white frames folder>
# Frames 095-213 of the second-draft film become 000-118. Also writes the opening stills.
import sys, pathlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageFilter
ROOT = pathlib.Path(__file__).resolve().parent.parent
def ramp(g, stops):
    x = [s[0] for s in stops]
    return np.stack([np.interp(g, x, [int(s[1][i:i+2], 16) / 255 for s in stops]) for i in (1, 3, 5)], -1)
GREEN = [(0, '#050c08'), (.12, '#13241b'), (.35, '#2b4737'), (.65, '#788d78'), (1, '#eef0e0')]
GOLD = [(0, '#0d0a04'), (.15, '#3a270c'), (.4, '#9a6a25'), (.68, '#e0ac55'), (.88, '#fbe0a4'), (1, '#fff8e6')]
def blur(a, r):
    h, w = a.shape; k = max(1, int(r // 5))
    m = Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).resize((w // k, h // k), Image.BOX)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(r / k)).resize((w, h), Image.BICUBIC)) / 255.
def grade(picture):
    g = np.asarray(picture.convert('RGB')) / 255. @ np.array([.3, .59, .11]); w = g.shape[1]
    hot = np.clip((g - .74) / .18, 0, 1)
    near = np.clip(blur(hot, w * .022) * 2.2 + blur(hot, w * .06) * 1.3, 0, 1)
    k = np.clip(np.clip((g - .13) / .22, 0, 1) * near + np.clip((g - .62) / .2, 0, 1), 0, 1)[..., None]
    c = ramp(np.clip(g * 1.1, 0, 1), GREEN) * (1 - k) + ramp(g, GOLD) * k
    for r, s in ((.006, .45), (.024, .55), (.075, .7)):
        c = 1 - (1 - c) * (1 - np.clip(blur(hot, w * r)[..., None] * s * np.array([1, .70, .32]), 0, 1))
    c = np.clip(c + np.random.default_rng(1).normal(0, .006, g.shape)[..., None], 0, 1)
    return Image.fromarray((c * 255).astype('uint8'))
def job(a):
    src, dst, size, q = a
    m = Image.open(src).convert('RGB')
    if size: m = m.resize(size, Image.LANCZOS)
    grade(m).save(dst, quality=q, method=5)
if __name__ == '__main__':
    src = pathlib.Path(sys.argv[1]); out = ROOT / 'assets/film/wide'; out.mkdir(parents=True, exist_ok=True)
    jobs = [(src / f'{i + 95:03d}.webp', out / f'{i:03d}.webp', None, 66) for i in range(1, 119)]
    jobs.append((ROOT / 'brand/film-source/b.png', out / '000.webp', (2400, 1350), 78))
    jobs.append((ROOT / 'brand/film-source/tb.jpg', ROOT / 'assets/film/tall/000.webp', (1080, 1920), 76))
    with ProcessPoolExecutor(5) as pool: list(pool.map(job, jobs))
    # The still is the same crop the film opens on.
    Image.open(out / '000.webp').crop((18, 104, 1962, 1319)).resize((2000, 1250), Image.LANCZOS).save(ROOT / 'assets/prologue-wide.webp', quality=78, method=6)
    Image.open(ROOT / 'assets/film/tall/000.webp').save(ROOT / 'assets/prologue-portrait.webp', quality=74, method=6)
