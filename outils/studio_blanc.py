# Photos « studio » FC Créations : fond blanc uni, même lumière, format carré 1200 px.
# Trois traitements, selon la photo :
#   cutout(png)            création détourée (outils/detourer.py) posée sur le blanc, avec ombre
#   cut_in_place(png, box) gros plan : création détourée gardée à sa place, recadrée en carré
#   flatfield(jpg, png)    attrape-rêves (dentelle ajourée) : pas de détourage, le mur est
#                          égalisé et ramené au blanc ; smooth=True efface le relief du papier peint
# Ensuite, pour le site : réduire à 900 px, JPEG qualité 80 progressif, dans img/.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

N = 1200
T = np.array([251, 251, 250], float)   # blanc du fond
SH = np.array([90, 90, 95], float)     # couleur de l'ombre (gris neutre)


def finish(a):
    a = a + np.random.default_rng(1).normal(0, 0.6, a.shape)  # léger grain, évite les bandes
    return Image.fromarray(np.clip(a, 0, 255).astype("uint8"))


def shadow(al, dx, dy, blur, op, size):
    s = Image.new("L", size, 0)
    s.paste(al.point(lambda v: int(v * op)), (dx, dy))
    return np.array(s.filter(ImageFilter.GaussianBlur(blur)), float)[..., None] / 255


def over(base, img, al, x, y):
    H, W = base.shape[:2]
    canvas = np.zeros_like(base); A = np.zeros((H, W, 1))
    canvas[y:y + img.shape[0], x:x + img.shape[1]] = img
    A[y:y + img.shape[0], x:x + img.shape[1]] = al
    return base * (1 - A) + canvas * A


def cutout(png, fill=.84, ground=False):
    """fill : part du carré occupée par la création ; ground : ombre au sol (objet posé)."""
    o = Image.open(png).convert("RGBA")
    al = o.split()[3].point(lambda v: 0 if v < 12 else v); o.putalpha(al)
    o = o.crop(al.getbbox())
    s = fill * N / max(o.size)
    o = o.resize((round(o.width * s), round(o.height * s)), Image.LANCZOS)
    x = (N - o.width) // 2; y = (N - o.height) // 2 + (int(N * .03) if ground else 0)
    base = np.ones((N, N, 3)) * T
    A = o.split()[3]
    if ground:
        sh = shadow(A, x + 10, y + 6, 18, .20, (N, N))
        fb = Image.new("L", (N, N), 0)
        ImageDraw.Draw(fb).ellipse((x + o.width * .12, y + o.height - 14, x + o.width * .88, y + o.height + 12), fill=110)
        sh = np.maximum(sh, np.array(fb.filter(ImageFilter.GaussianBlur(12)), float)[..., None] / 255)
    else:
        sh = shadow(A, x + 14, y + 18, 15, .26, (N, N))
    base = base * (1 - sh) + SH * sh
    img = np.array(o.convert("RGB"), float) * 1.03
    return finish(over(base, img, np.array(A, float)[..., None] / 255, x, y))


def cut_in_place(png, box):
    """box = (gauche, haut, droite, bas) en pixels de la photo d'origine, carré de préférence."""
    o = Image.open(png).convert("RGBA"); W, H = o.size
    base = np.ones((H, W, 3)) * T
    A = o.split()[3]; sh = shadow(A, 16, 20, 18, .24, (W, H)); base = base * (1 - sh) + SH * sh
    out = over(base, np.array(o.convert("RGB"), float) * 1.03, np.array(A, float)[..., None] / 255, 0, 0)
    im = Image.fromarray(np.clip(out, 0, 255).astype("uint8")).crop(box).resize((N, N), Image.LANCZOS)
    return finish(np.array(im, float))


def flatfield(jpg, png, square_pad=1.06, crop=None, smooth=False):
    """jpg : photo d'origine ; png : son détourage (sert seulement à repérer l'objet)."""
    im = Image.open(jpg).convert("RGB")
    alpha = Image.open(png).convert("RGBA").split()[3]
    if crop:
        im = im.crop(crop); alpha = alpha.crop(crop)
    a = np.array(im, float); H, W = a.shape[:2]
    m = ndimage.binary_dilation(np.array(alpha) > 20, iterations=25); w = (~m).astype(float)
    k = 4
    small = lambda z: ndimage.zoom(z, (1 / k, 1 / k) + ((1,) if z.ndim == 3 else ()), order=1)
    big = lambda z: np.stack([np.array(Image.fromarray(z[..., c].astype("float32")).resize((W, H), Image.BILINEAR)) for c in range(3)], -1)
    # éclairage du mur estimé hors de l'objet, puis prolongé derrière lui (flous de plus en plus larges)
    ws = small(w); sa = small(a); glob = (sa * ws[..., None]).sum((0, 1)) / ws.sum()
    est = np.ones_like(sa) * glob; done = np.zeros(ws.shape, bool)
    for sg in (30, 90, 250):
        den = ndimage.gaussian_filter(ws, sg)
        num = np.stack([ndimage.gaussian_filter(sa[..., c] * ws, sg) for c in range(3)], -1)
        ok = (den > 0.08) & ~done; est[ok] = (num / np.maximum(den, 1e-6)[..., None])[ok]; done |= ok
    out = np.clip(a / big(est) * T, 0, 255)
    if smooth:  # clairs peu colorés ramenés au fond (relief du papier peint)
        mx = out.max(-1); mn = out.min(-1); sat = (mx - mn) / (mx + 1e-6); lum = out.mean(-1)
        wt = np.clip((lum - 0.80 * T.mean()) / (0.12 * T.mean()), 0, 1) * np.clip((0.10 - sat) / 0.05, 0, 1)
        out = out * (1 - wt[..., None]) + T * wt[..., None]
    S = int(max(H, W) * square_pad); canvas = np.ones((S, S, 3)) * T; y = (S - H) // 2; x = (S - W) // 2
    e = np.ones((H, W)); r = 40 if square_pad > 1 else 0  # fondu des bords seulement si marge
    for i in range(r):
        f = i / r; e[i, :] *= f; e[-1 - i, :] *= f; e[:, i] *= f; e[:, -1 - i] *= f
    e = e[..., None]; canvas[y:y + H, x:x + W] = canvas[y:y + H, x:x + W] * (1 - e) + out * e
    res = Image.fromarray(np.clip(canvas, 0, 255).astype("uint8")).resize((N, N), Image.LANCZOS)
    return finish(np.array(res, float))


def pour_le_site(img, dest):
    img = img.copy(); img.thumbnail((900, 900), Image.LANCZOS)
    img.save(dest, "JPEG", quality=80, optimize=True, progressive=True)
