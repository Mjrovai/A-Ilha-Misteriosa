"""Corrige textos dos quadrinhos (Gemini Notebook) e grava as páginas em quadrinhos/img.
Uso: python quadrinhos_textos.py <pasta com p01.png … p12.png, 2688x1512>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
import numpy as np
F = '/System/Library/Fonts/Supplemental/Arial.ttf'; K = 2688/1600   # caixas medidas numa cópia de 1600 px
# página, caixa de uma linha (x0,y0,x1,y1), texto antigo, texto novo, alinhamento
TROCAS = [
 (2, (62,62,436,89), 'Índia, década de 1830. Reinos locais', 'Índia, década de 1820. Reinos locais', 'e'),
 (6, (34,496,334,517), 'com a vida antes que ele pudesse salvá-los.', 'com a vida antes que ele soubesse do risco.', 'e'),
 (10, (38,40,386,63), 'Há seis anos, Nemo recolheu o submarino', 'Seis anos antes da queda do balão, Nemo', 'e'),
 (10, (38,63,386,85), 'sob a ilha Lincoln, mas um levante', 'recolheu-se sob a ilha Lincoln. Depois, um', 'e'),
 (10, (38,85,386,108), 'vulcânico fechou a passagem.', 'levante vulcânico fechou a passagem.', 'e'),
 (11, (46,367,296,390), 'me caçava. Eu precisava', 'me atacava. Eu precisava', 'e'),
 (11, (222,734,470,756), 'Mas a história honra os atos', 'Mas a história ama as', 'c'),
 (11, (222,756,470,779), 'heroicos de quem agiu', 'loucuras heroicas, embora', 'c'),
 (11, (250,779,440,801), 'por justiça.', 'condene seus resultados.', 'c'),
]
def tinta(a): m = a.min(axis=2) < 120; ys, xs = np.where(m); return xs.min(), ys.min(), xs.max()+1, ys.max()+1
def letra(t, corpo=200):
    f = ImageFont.truetype(F, corpo); b = f.getbbox(t); im = Image.new('L', (b[2]-b[0]+8, b[3]-b[1]+8), 0); ImageDraw.Draw(im).text((4-b[0], 4-b[1]), t, font=f, fill=255, stroke_width=1)
    return im, b
src, saida = sys.argv[1], os.path.join(os.path.dirname(__file__), '../quadrinhos/img'); os.makedirs(saida, exist_ok=True)
for n in range(1, 13):
    im = Image.open(f'{src}/p{n:02d}.png').convert('RGB'); esc = {}
    for i, (p, c, v, nv, al) in enumerate(TROCAS):
        if p != n: continue
        x0, y0, x1, y1 = (round(k*K) for k in c); a = np.array(im.crop((x0, y0, x1, y1))); tx0, ty0, tx1, ty1 = tinta(a)
        old, bo = letra(v); sx, sy = (tx1-tx0)/(bo[2]-bo[0]), (ty1-ty0)/(bo[3]-bo[1])
        new, bn = letra(nv); novo = new.resize((round(new.width*sx), round(new.height*sy)), Image.LANCZOS)
        fundo = tuple(int(q) for q in np.median(a[a.min(axis=2) > 200], axis=0)); d = ImageDraw.Draw(im)
        d.rectangle((x0+tx0-4, y0+ty0-3, x0+tx1+4, y0+ty1+3), fill=fundo)
        x = x0+tx0 if al == 'e' else round(x0+(tx0+tx1)/2-novo.width/2); y = round(y0+ty0+(bn[1]-bo[1]-4)*sy)
        if al == 'e': x -= round(4*sx)
        im.paste((18, 18, 18), (x, y), novo); print(n, nv, 'até', round((x+novo.width)/K), 'limite', c[2])
    im.resize((2000, 1125), Image.LANCZOS).save(f'{saida}/{n:02d}.webp', quality=86, method=6)
    if n == 8: im.resize((1000, 562), Image.LANCZOS).save(f'{saida}/capa.jpg', quality=86)
