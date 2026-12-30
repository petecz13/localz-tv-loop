"""Draws the basketball-court and turf slide frames into deploy/uploads (transparent center)."""
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import gaussian_filter as G
OUT = Path(__file__).resolve().parent.parent / "deploy" / "uploads"
FONT = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
W, H = 1920, 1080
R = np.random.default_rng(7)
def norm(a): return (a - a.mean()) / (a.std() + 1e-9)

def hole(safe):
    x, y = round(W * (1 - safe) / 2), round(H * (1 - safe) / 2)
    return x, y

def save(rgb, safe, name, line):
    x, y = hole(safe)
    im = Image.fromarray(rgb.astype("uint8")).convert("RGBA")
    a = Image.new("L", (W, H), 255); ImageDraw.Draw(a).rectangle([x, y, W - x - 1, H - y - 1], fill=0)
    im.putalpha(a)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rectangle([x - 2, y - 2, W - x + 1, H - y + 1], outline=230, width=12)
    sh = sh.filter(ImageFilter.GaussianBlur(9))
    base = Image.merge("RGBA", [Image.new("L", (W, H), 0)] * 3 + [sh])
    out = Image.alpha_composite(base, im)                # soft shadow falls onto the slide
    ImageDraw.Draw(out).rectangle([x - 5, y - 5, W - x + 4, H - y + 4], outline=line, width=5)
    out.save(OUT / name, "WEBP", quality=88, method=6)

def wood(safe=.88):
    """Basketball court: narrow glossy maple strips, painted key and lines."""
    x, y = hole(safe); S = 2                              # draw at 2x, then shrink
    w, h = W * S, H * S; bw = 21 * S
    grain = norm(G(R.normal(size=(h, w)), (1.1, 60))); fig = norm(G(R.normal(size=(h, w)), (5, 130)))
    v = np.zeros((h, w)); seam = np.ones((h, w))
    for r in range(h // bw + 1):
        y0, y1 = r * bw, min((r + 1) * bw, h)
        if y0 >= h: break
        c = -int(R.integers(0, 500 * S))
        while c < w:
            L = int(R.integers(260, 620)) * S
            v[y0:y1, max(c, 0):max(c + L, 0)] = R.normal(0, .17)
            if c > 0: seam[y0:y1, c:c + 3] = .62
            c += L
        seam[y0:y0 + 3] = .66
    v = np.clip(.55 + v + .055 * grain + .06 * fig, 0, 1)[..., None]
    c = np.array([204, 142, 78.]) * (1 - v) + np.array([246, 206, 146.]) * v
    p = Image.new("RGB", (w, h)); p.putalpha(0); d = ImageDraw.Draw(p)
    navy, white = (18, 44, 88, 238), (255, 255, 255, 250)
    ky = 250 * S; m = h // 2
    for x0, x1 in ((-20, x * S), (w - x * S, w + 20)):    # painted key, both ends
        d.rectangle([x0, m - ky, x1, m + ky], fill=navy, outline=white, width=6 * S)
    for i in (-1, 1):                                     # lane hash marks
        for k in range(4):
            for x0 in (x * S * .22, w - x * S * .22 - 12 * S - 0):
                xx0 = x0 + (k * 22 * S if x0 < w / 2 else -k * 22 * S)
                yy0 = m + i * ky + (0 if i > 0 else -22 * S)
                d.rectangle([xx0, yy0, xx0 + 6 * S, yy0 + 22 * S], fill=white)
    r0 = 210 * S                                          # center circle, top and bottom
    for cy in (y * S + 150 * S, h - y * S - 150 * S):
        d.ellipse([w / 2 - r0, cy - r0, w / 2 + r0, cy + r0], fill=navy, outline=white, width=6 * S)
    d.rectangle([w / 2 - 3 * S, 0, w / 2 + 3 * S, h], fill=white)
    q = np.asarray(p, float); al = q[..., 3:] / 255
    c = c * (1 - al) + (q[..., :3] * (.94 + .12 * v)) * al
    c *= seam[..., None]
    yy, xx = np.mgrid[0:h, 0:w].astype(float)             # arena-light shine
    gl = sum(np.exp(-(((xx + yy * .5) / w - k) / .035) ** 2) for k in (.12, .5, .95, 1.2))
    c = c + (255 - c) * (.24 * gl)[..., None]
    im = Image.fromarray(np.clip(c, 0, 255).astype("uint8")).resize((W, H), Image.LANCZOS)
    save(np.asarray(im), safe, "frame-court.webp", (255, 255, 255, 255))

def turf(safe=.86):
    x, y = hole(safe); yy, xx = np.mgrid[0:H, 0:W].astype(float)
    n = .6 * norm(G(R.normal(size=(H, W)), (3.2, .7))) + .4 * norm(G(R.normal(size=(H, W)), (1.2, .6)))
    step = (W - 2 * x) / 10
    v = np.clip(.5 + .17 * n + .11 * np.where(np.floor((xx - x) / step) % 2 == 0, 1, -1), 0, 1)[..., None]
    c = np.array([10, 58, 18.]) * (1 - v) + np.array([82, 172, 58.]) * v
    p = Image.new("L", (W, H), 0); d = ImageDraw.Draw(p); f = ImageFont.truetype(FONT, 38)
    for i in range(1, 10):
        cx = x + i * step
        for r in ([cx - 3, 0, cx + 3, y], [cx - 3, H - y, cx + 3, H]): d.rectangle(r, fill=255)
        t = str(50 - abs(5 - i) * 10); a, b = t
        d.text((cx - 10, H - y + 32), a, font=f, fill=255, anchor="rm"); d.text((cx + 10, H - y + 32), b, font=f, fill=255, anchor="lm")
    for i in range(50):
        cx = x + i * step / 5
        if i % 5:
            for yy0 in (y - 22, H - y + 6): d.rectangle([cx - 2, yy0, cx + 2, yy0 + 16], fill=235)
    for i in range(1, 20):                                # side hash marks
        cy = y + i * (H - 2 * y) / 20
        for x0 in (x - 40, W - x + 10): d.rectangle([x0, cy - 2, x0 + 30, cy + 2], fill=235)
    m = np.asarray(p, float)[..., None] / 255 * np.clip(.9 + .09 * n, .6, 1)[..., None]
    save(np.clip(c * (1 - m) + 246 * m, 0, 255), safe, "frame-turf.webp", (255, 255, 255, 255))
wood(); turf()
