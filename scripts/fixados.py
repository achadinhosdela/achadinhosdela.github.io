from PIL import Image, ImageDraw
from marca import AREIA, NUDE, BRONZE, CACAU, ROSE, F, SER, SER5, SCR, SANS, bg, cube, text_c

W, H = 1080, 1350
S = 2
WHITE = (252, 248, 243)


def base():
    im = bg(W * S, H * S)
    d = ImageDraw.Draw(im)
    m = 46 * S
    d.rectangle([m, m, W * S - m, H * S - m], outline=BRONZE, width=2 * S)
    return im, d


def header(d, y=120):
    cx = W * S // 2
    cube(d, cx, y * S, 34 * S, BRONZE, 3 * S)
    text_c(d, cx, (y + 92) * S, "FORMÆ", F(SER5, 46 * S), CACAU, track=10 * S)
    text_c(d, cx + 70 * S, (y + 128) * S, "Ela", F(SCR, 44 * S), ROSE)


def footer(d):
    cx = W * S // 2
    d.line([cx - 60 * S, (H - 150) * S, cx + 60 * S, (H - 150) * S], fill=BRONZE, width=2 * S)
    text_c(d, cx, (H - 100) * S, "@formae.ela", F(SANS, 28 * S), BRONZE, track=3 * S)


def pill(d, cx, y, txt):
    f = F(SANS, 24 * S)
    tw = sum(d.textlength(c, font=f) for c in txt) + 4 * S * (len(txt) - 1)
    d.rounded_rectangle([cx - tw / 2 - 30 * S, y - 40 * S, cx + tw / 2 + 30 * S, y + 16 * S], 30 * S, fill=ROSE)
    text_c(d, cx, y, txt, f, WHITE, track=4 * S)


def missao():
    im, d = base()
    cx = W * S // 2
    header(d)
    pill(d, cx, 360 * S, "NOSSA MISSÃO")
    text_c(d, cx, 480 * S, "Encontrar o melhor", F(SER5, 80 * S), CACAU)
    text_c(d, cx, 570 * S, "pra você,", F(SER5, 80 * S), CACAU)
    text_c(d, cx, 670 * S, "pagando menos", F(SCR, 96 * S), ROSE)
    y = 790
    d.rounded_rectangle([170 * S, (y - 10) * S, (W - 170) * S, (y + 250) * S], 26 * S, fill=WHITE, outline=NUDE, width=2 * S)
    for i, t in enumerate(["Produtos selecionados a dedo", "Ofertas e descontos de verdade", "Novidades e virais do momento"]):
        yy = (y + 50 + i * 75) * S
        d.ellipse([220 * S, yy - 32 * S, 256 * S, yy + 4 * S], fill=BRONZE)
        d.line([(229 * S, yy - 14 * S), (236 * S, yy - 6 * S), (248 * S, yy - 22 * S)], fill=WHITE, width=4 * S)
        d.text((280 * S, yy), t, font=F(SANS, 30 * S), fill=CACAU, anchor="ls")
    text_c(d, cx, 1120 * S, "SHOPEE  •  MERCADO LIVRE", F(SANS, 26 * S), BRONZE, track=5 * S)
    footer(d)
    return im.resize((W, H), Image.LANCZOS)


def quemsomos():
    im, d = base()
    cx = W * S // 2
    pill(d, cx, 170 * S, "QUEM SOMOS")
    cube(d, cx, 360 * S, 95 * S, BRONZE, 6 * S)
    text_c(d, cx, 610 * S, "FORMÆ", F(SER, 150 * S), CACAU, track=26 * S)
    text_c(d, cx + 190 * S, 730 * S, "Ela", F(SCR, 140 * S), ROSE)
    for i, t in enumerate(["Um cantinho feito para mulheres", "que amam encontrar produtos", "incríveis e pagar menos."]):
        text_c(d, cx, (850 + i * 56) * S, t, F(SER5, 46 * S), CACAU)
    text_c(d, cx, 1080 * S, "curadoria da Ludy", F(SCR, 62 * S), ROSE)
    text_c(d, cx, 1140 * S, "DA MESMA FAMÍLIA DA FORMÆ 3D", F(SANS, 20 * S), BRONZE, track=5 * S)
    footer(d)
    return im.resize((W, H), Image.LANCZOS)


def comoaproveitar():
    im, d = base()
    cx = W * S // 2
    header(d, 110)
    text_c(d, cx, 360 * S, "Seu próximo achado", F(SER5, 76 * S), CACAU)
    text_c(d, cx, 460 * S, "está aqui", F(SCR, 104 * S), ROSE)
    pill(d, cx, 560 * S, "COMO APROVEITAR")
    steps = [("1", "Siga o perfil"), ("2", "Acompanhe posts", "e Stories"), ("3", "Toque no link", "da bio"), ("4", "Escolha seu", "achado favorito")]
    for i, st in enumerate(steps):
        col, row = i % 2, i // 2
        x0 = (150 + col * 400) * S
        y0 = (630 + row * 230) * S
        d.rounded_rectangle([x0, y0, x0 + 380 * S, y0 + 200 * S], 26 * S, fill=WHITE, outline=NUDE, width=2 * S)
        d.ellipse([x0 + 30 * S, y0 + 30 * S, x0 + 100 * S, y0 + 100 * S], fill=BRONZE)
        d.text((x0 + 65 * S, y0 + 66 * S), st[0], font=F(SER5, 50 * S), fill=WHITE, anchor="mm")
        for j, ln in enumerate(st[1:]):
            d.text((x0 + 30 * S, y0 + (145 + j * 38) * S), ln, font=F(SANS, 30 * S), fill=CACAU, anchor="ls")
    footer(d)
    return im.resize((W, H), Image.LANCZOS)


missao().save("fixado_1_missao.jpg", quality=93)
quemsomos().save("fixado_2_quem_somos.jpg", quality=93)
comoaproveitar().save("fixado_3_como_aproveitar.jpg", quality=93)
prev = Image.new("RGB", (W * 3 + 40, H), (255, 255, 255))
for i, n in enumerate(["fixado_1_missao.jpg", "fixado_2_quem_somos.jpg", "fixado_3_como_aproveitar.jpg"]):
    prev.paste(Image.open(n), (i * (W + 20), 0))
prev.resize((prev.width // 2, H // 2)).save("fixados_preview.jpg", quality=88)
print("ok")
