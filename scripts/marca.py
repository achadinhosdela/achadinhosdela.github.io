import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

AREIA = (243, 232, 220)
NUDE = (234, 219, 203)
BRONZE = (138, 90, 59)
CACAU = (74, 50, 38)
ROSE = (201, 140, 125)
F = lambda n, s: ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), n), s, layout_engine=ImageFont.Layout.BASIC)
SER, SER5, SCR, SANS = "EB400.ttf", "EB500.ttf", "GreatVibes.ttf", "Montserrat500.ttf"
S = 3  # supersample


def bg(w, h):
    im = Image.new("RGB", (w, h), AREIA)
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h
        c = tuple(int(AREIA[i] * (1 - t) + NUDE[i] * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return im


def cube(d, cx, cy, r, col, wd):
    # isometric cube outline with an "e" ribbon hint (sister of Formae 3D mark)
    a = math.radians(30)
    top = (cx, cy - r)
    ul = (cx - r * math.cos(a), cy - r * math.sin(a))
    ur = (cx + r * math.cos(a), cy - r * math.sin(a))
    c = (cx, cy)
    ll = (cx - r * math.cos(a), cy + r * math.sin(a))
    lr = (cx + r * math.cos(a), cy + r * math.sin(a))
    bot = (cx, cy + r)
    for p, q in [(top, ul), (top, ur), (ul, c), (ur, c), (ul, ll), (c, bot), (ll, bot)]:
        d.line([p, q], fill=col, width=wd, joint="curve")
    # right face: two soft ribbons (like the original F), filled
    for k in (0.18, 0.55):
        y0 = ur[1] + (lr[1] - ur[1]) * k
        th = r * 0.16
        pts = [(c[0] + wd*1.5, c[1] + (bot[1] - c[1]) * k + wd*1.5),
               (ur[0] - wd*1.5, y0 + wd*1.5),
               (ur[0] - wd*1.5, y0 + th),
               (c[0] + wd*1.5, c[1] + (bot[1] - c[1]) * k + th)]
        d.polygon(pts, fill=col)
    d.line([lr, ur], fill=col, width=wd)


def text_c(d, x, y, s, font, fill, track=0):
    if track:
        ws = [d.textlength(ch, font=font) for ch in s]
        tot = sum(ws) + track * (len(s) - 1)
        cx = x - tot / 2
        for ch, w in zip(s, ws):
            d.text((cx, y), ch, font=font, fill=fill, anchor="ls")
            cx += w + track
    else:
        d.text((x, y), s, font=font, fill=fill, anchor="ms")


def logo(w=1600, h=1600, ring=True):
    W, H = w * S, h * S
    im = bg(W, H)
    d = ImageDraw.Draw(im)
    cx = W // 2
    if ring:
        d.ellipse([W * .07, H * .07, W * .93, H * .93], outline=BRONZE, width=4 * S)
    cube(d, cx, H * .32, W * .12, BRONZE, 7 * S)
    text_c(d, cx, H * .62, "FORMÆ", F(SER, int(W * .135)), CACAU, track=W * .028)
    text_c(d, cx + W * .19, H * .725, "Ela", F(SCR, int(W * .13)), ROSE)
    text_c(d, cx, H * .80, "ACHADOS FEMININOS SELECIONADOS", F(SANS, int(W * .019)), BRONZE, track=W * .006)
    d.line([cx - W * .06, H * .845, cx + W * .06, H * .845], fill=BRONZE, width=3 * S)
    return im.resize((w, h), Image.LANCZOS)


def avatar(w=1080):
    W = w * S
    im = bg(W, W)
    d = ImageDraw.Draw(im)
    cx = W // 2
    cube(d, cx, W * .34, W * .16, BRONZE, 9 * S)
    text_c(d, cx, W * .72, "FORMÆ", F(SER5, int(W * .14)), CACAU, track=W * .02)
    text_c(d, cx + W * .2, W * .90, "Ela", F(SCR, int(W * .15)), ROSE)
    return im.resize((w, w), Image.LANCZOS)


def board():
    w, h = 1800, 1100
    im = bg(w, h)
    d = ImageDraw.Draw(im)
    lg = logo(760, 760)
    im.paste(lg, (60, 60))
    av = avatar(300).copy()
    m = Image.new("L", (300, 300), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 299, 299], fill=255)
    im.paste(av, (900, 90), m)
    d.text((1230, 150), "formae.ela", font=F(SANS, 34), fill=CACAU)
    d.text((1230, 200), "Formæ Ela | Achados Femininos", font=F(SANS, 24), fill=BRONZE)
    d.text((1230, 240), "foto de perfil (recorte redondo)", font=F(SANS, 20), fill=ROSE)
    sw = [("Areia", AREIA, "#F3E8DC"), ("Nude", NUDE, "#EADBCB"), ("Bronze", BRONZE, "#8A5A3B"),
          ("Cacau", CACAU, "#4A3226"), ("Rosé", ROSE, "#C98C7D")]
    for i, (n, c, hx) in enumerate(sw):
        x = 900 + i * 170
        d.rounded_rectangle([x, 460, x + 150, 610], 18, fill=c, outline=BRONZE, width=2)
        d.text((x, 625), n, font=F(SANS, 22), fill=CACAU)
        d.text((x, 655), hx, font=F(SANS, 18), fill=BRONZE)
    d.text((900, 730), "Títulos: EB Garamond", font=F(SER5, 44), fill=CACAU)
    d.text((900, 800), "Assinatura: Great Vibes", font=F(SCR, 52), fill=ROSE)
    d.text((900, 880), "TEXTOS E PREÇOS: MONTSERRAT", font=F(SANS, 26), fill=BRONZE)
    d.text((60, 900), "Formæ Ela — irmã da Formæ 3D: mesmo cubo, bege e bronze,", font=F(SER5, 34), fill=CACAU)
    d.text((60, 945), "com toque rosé e assinatura feminina.", font=F(SER5, 34), fill=CACAU)
    return im


if __name__ == "__main__":
  logo().save("formae_ela_logo.png")
  avatar().save("formae_ela_perfil.png")
  board().save("formae_ela_identidade.png")
  print("ok")
