import json, os, sys
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from marca import AREIA, NUDE, BRONZE, CACAU, ROSE, F, SER5, SCR, SANS, cube
os.chdir(os.path.dirname(HERE))  # raiz do repositório

W, H, S = 1200, 600, 2
WHITE = (252, 248, 243)
D = json.load(open("produtos.json"))
P = [p for p in D["produtos"] if p.get("status") == "ativa" and os.path.exists(f"fotos/p{p['n']}.webp")]
off = lambda p: (1 - p["por"] / p["de"]) if p.get("de") and p.get("por") else 0


def pick(f, k, key=off):
    return sorted([p for p in P if f(p)], key=key, reverse=True)[:k]


def card(im, p, x, y, size):
    c = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(c).rounded_rectangle([0, 0, size - 1, size - 1], 26 * S, fill=WHITE + (255,), outline=(227, 211, 194, 255), width=2 * S)
    ph = Image.open(f"fotos/p{p['n']}.webp").convert("RGB")
    ph.thumbnail((int(size * .82), int(size * .82)))
    c.paste(ph, ((size - ph.width) // 2, (size - ph.height) // 2))
    sh = Image.new("L", im.size, 0)
    sh.paste(c.split()[3].point(lambda v: 70 if v else 0), (x + 8 * S, y + 14 * S))
    im.paste(Image.new("RGB", im.size, (150, 110, 85)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14 * S)))
    im.paste(c, (x, y), c)


def banner(out, kicker, t1, t2, sub, cta, prods):
    w, h = W * S, H * S
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    for x in range(w):
        t = x / w
        d.line([(x, 0), (x, h)], fill=tuple(int(AREIA[i] * (1 - t) + NUDE[i] * t) for i in range(3)))
    d.rectangle([18 * S, 18 * S, w - 18 * S, h - 18 * S], outline=BRONZE, width=S)
    cube(d, 82 * S, 74 * S, 18 * S, BRONZE, 2 * S)
    d.text((110 * S, 84 * S), "FORMÆ", font=F(SER5, 26 * S), fill=CACAU, anchor="ls")
    d.text((208 * S, 92 * S), "Ela", font=F(SCR, 30 * S), fill=ROSE, anchor="ls")
    f = F(SANS, 18 * S)
    tw = d.textlength(kicker, font=f)
    d.rounded_rectangle([64 * S, 124 * S, 64 * S + tw + 36 * S, 160 * S], 18 * S, fill=ROSE)
    d.text((82 * S, 149 * S), kicker, font=f, fill=WHITE, anchor="ls")
    d.text((60 * S, 248 * S), t1, font=F(SER5, 72 * S), fill=CACAU, anchor="ls")
    d.text((66 * S, 330 * S), t2, font=F(SCR, 84 * S), fill=ROSE, anchor="ls")
    y = 390
    for ln in sub:
        d.text((66 * S, y * S), ln, font=F(SANS, 24 * S), fill=BRONZE, anchor="ls")
        y += 34
    fc = F(SANS, 22 * S)
    bw = d.textlength(cta + "  »", font=fc) + 56 * S
    d.rounded_rectangle([64 * S, (y + 10) * S, 64 * S + bw, (y + 66) * S], 28 * S, fill=BRONZE)
    d.text((92 * S, (y + 46) * S), cta + "  »", font=fc, fill=WHITE, anchor="ls")
    pos = {1: [(780, 110, 330)], 2: [(650, 150, 270), (900, 90, 260)], 3: [(600, 190, 230), (800, 80, 240), (980, 230, 200)]}[len(prods)]
    for (x, yy, s), p in zip(pos, prods):
        card(im, p, x * S, yy * S, s * S)
    im.resize((W, H), Image.LANCZOS).save(out, quality=86, progressive=True)


import datetime
hoje = datetime.date.today().isoformat()
B = []
top = pick(lambda p: True, 3)
mx = int(round(max(off(p) for p in P) * 100))
banner(f"banners/{hoje}_ofertas-do-dia.jpg", "OFERTAS DO DIA", "Imperdíveis", "de hoje", [f"Descontos de até {mx}%", "selecionados pela Ludy"], "Ver ofertas", top)
B.append({"img": f"banners/{hoje}_ofertas-do-dia.jpg", "alt": f"Ofertas imperdíveis de hoje, descontos de até {mx}%", "href": "#ofertas-do-dia"})
pr = pick(lambda p: "presentes" in p["cats"] and p["por"] <= 50, 3)
banner(f"banners/{hoje}_presentes-ate-50.jpg", "PRESENTES", "Presentes", "até R$ 50", ["Natal e amigo secreto", "achados que encantam"], "Ver presentes", pr)
B.append({"img": f"banners/{hoje}_presentes-ate-50.jpg", "alt": "Presentes de Natal e amigo secreto até R$ 50", "href": "#cat-ate50"})
be = pick(lambda p: "beleza" in p["cats"], 3)
mb = int(round(off(be[0]) * 100))
banner(f"banners/{hoje}_beleza.jpg", "BELEZA", "Autocuidado", "com desconto", [f"Beleza com até {mb}% OFF", "maquiagem, skincare e perfumes"], "Ver beleza", be)
B.append({"img": f"banners/{hoje}_beleza.jpg", "alt": f"Autocuidado com desconto: beleza com até {mb}% OFF", "href": "#cat-beleza"})
ca = pick(lambda p: "casa" in p["cats"] or "organizacao" in p["cats"], 2)
mc = int(round(off(ca[0]) * 100))
banner(f"banners/{hoje}_casa.jpg", "CASA", "Casa linda", "e organizada", [f"Achados com até {mc}% OFF", "para cada cantinho"], "Ver casa", ca)
B.append({"img": f"banners/{hoje}_casa.jpg", "alt": f"Casa linda e organizada, achados com até {mc}% OFF", "href": "#cat-casa"})
mv = pick(lambda p: True, 3, key=lambda p: p.get("vendidos_n") or 0)
banner(f"banners/{hoje}_queridinhos.jpg", "MAIS VENDIDOS", "Os queridinhos", "delas", ["Milhares de vendas", "e avaliações reais"], "Ver mais vendidos", mv)
B.append({"img": f"banners/{hoje}_queridinhos.jpg", "alt": "Os queridinhos delas: mais vendidos", "href": "#mais-vendidos"})
D["banners"] = B
json.dump(D, open("produtos.json", "w"), ensure_ascii=False, indent=1)
print([b["img"] for b in B], mx, mb, mc)
