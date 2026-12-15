"""Artes de oferta Formæ Ela: feed 4:5, quadros 9:16 de Reel/Story."""
import sys
from PIL import Image, ImageDraw, ImageFilter
from marca import AREIA, NUDE, BRONZE, CACAU, ROSE, F, SER5, SCR, SANS, cube

WHITE = (252, 248, 243)
S = 2


def bg(w, h):
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(AREIA[i] * (1 - t) + NUDE[i] * t) for i in range(3)))
    return im, d


def brl(v):
    s = f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + s


def ct(d, x, y, s, f, fill):
    d.text((x, y), s, font=f, fill=fill, anchor="ms")


def pill(d, cx, y, txt, fill=ROSE, col=WHITE, size=24):
    f = F(SANS, size * S)
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle([cx - tw / 2 - 28 * S, y - 38 * S, cx + tw / 2 + 28 * S, y + 14 * S], 26 * S, fill=fill)
    ct(d, cx, y, txt, f, col)


def brand(d, cx, y):
    cube(d, cx - 92 * S, y - 12 * S, 16 * S, BRONZE, 2 * S)
    d.text((cx - 68 * S, y), "FORMÆ", font=F(SER5, 30 * S), fill=CACAU, anchor="ls")
    d.text((cx + 48 * S, y + 8 * S), "Ela", font=F(SCR, 34 * S), fill=ROSE, anchor="ls")


def photo(im, path, box, pad=40):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    card = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([0, 0, w - 1, h - 1], 34 * S, fill=WHITE + (255,))
    p = Image.open(path).convert("RGB")
    p.thumbnail((w - pad * S, h - pad * S), Image.LANCZOS)
    card.paste(p, ((w - p.width) // 2, (h - p.height) // 2))
    sh = Image.new("L", im.size, 0)
    sh.paste(card.split()[3].point(lambda v: 80 if v else 0), (x0 + 10 * S, y0 + 18 * S))
    im.paste(Image.new("RGB", im.size, (150, 110, 85)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18 * S)))
    im.paste(card, (x0, y0), card)


def feed(p, foto, out, kicker="ACHADO DO DIA"):
    W, H = 1080 * S, 1350 * S
    im, d = bg(W, H)
    cx = W // 2
    d.rectangle([40 * S, 40 * S, W - 40 * S, H - 40 * S], outline=BRONZE, width=2 * S)
    brand(d, cx, 120 * S)
    pill(d, cx, 200 * S, kicker)
    photo(im, foto, (190 * S, 240 * S, W - 190 * S, 900 * S))
    off = p.get("off") or round(100 * (1 - p["por"] / p["de"]))
    d.rounded_rectangle([W - 290 * S, 260 * S, W - 160 * S, 340 * S], 40 * S, fill=BRONZE)
    ct(d, W - 225 * S, 314 * S, f"-{off}%", F(SANS, 36 * S), WHITE)
    ct(d, cx, 990 * S, p["titulo"], F(SER5, 56 * S), CACAU)
    f = F(SANS, 30 * S)
    de = "de " + brl(p["de"])
    tw = d.textlength(de, font=f)
    d.text((cx - tw / 2, 1050 * S), de, font=f, fill=BRONZE, anchor="ls")
    d.line([cx - tw / 2 + 50 * S, 1040 * S, cx + tw / 2, 1040 * S], fill=BRONZE, width=3 * S)
    ct(d, cx, 1150 * S, "por " + brl(p["por"]), F(SER5, 92 * S), CACAU)
    ct(d, cx, 1208 * S, p["prova"], F(SANS, 26 * S), ROSE)
    ct(d, cx, 1268 * S, "link na bio  •  @formae.ela", F(SANS, 24 * S), BRONZE)
    ct(d, cx, 1300 * S, "#publi • link de afiliado • preço pode mudar", F(SANS, 18 * S), BRONZE)
    im.resize((1080, 1350), Image.LANCZOS).convert("RGB").save(out, quality=92)


def tall(out, lines, foto=None, p=None, cta=None):
    """Quadro 9:16. lines: lista de (texto, fonte, cor, tamanho)."""
    W, H = 1080 * S, 1920 * S
    im, d = bg(W, H)
    cx = W // 2
    d.rectangle([40 * S, 40 * S, W - 40 * S, H - 40 * S], outline=BRONZE, width=2 * S)
    brand(d, cx, 170 * S)
    y = 330
    for txt, fn, col, sz in lines:
        ct(d, cx, y * S, txt, F(fn, sz * S), col)
        y += int(sz * 1.25)
    if foto:
        photo(im, foto, (170 * S, (y + 20) * S, W - 170 * S, (y + 760) * S))
        y += 800
    if p:
        off = p.get("off") or round(100 * (1 - p["por"] / p["de"]))
        f = F(SANS, 36 * S)
        de = "de " + brl(p["de"])
        tw = d.textlength(de, font=f)
        d.text((cx - tw / 2, (y + 40) * S), de, font=f, fill=BRONZE, anchor="ls")
        d.line([cx - tw / 2 + 60 * S, (y + 28) * S, cx + tw / 2, (y + 28) * S], fill=BRONZE, width=3 * S)
        ct(d, cx, (y + 160) * S, "por " + brl(p["por"]), F(SER5, 110 * S), CACAU)
        pill(d, cx, (y + 260) * S, f"{off}% OFF  •  {p['prova']}", size=26)
        y += 300
    if cta:
        pill(d, cx, (H // S - 160) * S, cta, fill=BRONZE, size=30)
    ct(d, cx, (H // S - 80) * S, "#publi • link de afiliado • preço pode mudar", F(SANS, 20 * S), BRONZE)
    im.resize((1080, 1920), Image.LANCZOS).convert("RGB").save(out, quality=92)
