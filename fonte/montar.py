#!/usr/bin/env python3
"""Monta o site, o EPUB, o PDF e o Markdown de A Ilha Misteriosa a partir de fonte/texto/*.md.
Uso: python3 fonte/montar.py [--livros]   (--livros refaz também capa, EPUB, PDF e Markdown; precisa de Pillow e weasyprint)"""
import re, glob, os, sys, json, zipfile, datetime, subprocess
from html import escape
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
YT = json.load(open('fonte/youtube.json'))['id']; FILME = json.load(open('fonte/filme.json')); SITE = 'https://mjrovai.github.io/A-Ilha-Misteriosa/'
PARTES = {'1': ('Primeira parte', 'Os Náufragos do Ar'), '2': ('Segunda parte', 'O Abandonado'), '3': ('Terceira parte', 'O Segredo da Ilha')}
# experiência do laboratório logo depois do parágrafo que contém o trecho
LABS = {'1-10': [('Eram simplesmente os dois vidros', 'lente')], '1-14': [('trezentos e trinta e três pés de altura', 'altura'), ('centésimo quinquagésimo segundo grau de longitude oeste', 'longitude')],
        '1-20': [('Eis a proporção', 'trigo')], '2-11': [('a água será um dia empregada como combustível', 'agua')], '2-18': [('que trazia na borda as letras do alfabeto', 'telegrafo')]}
ROM = ['', *'I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII'.split()]

def inline(t, epub=False):
    t = re.sub(r'_([^_]+)_', r'<i>\1</i>', escape(t, quote=False))
    x = ' epub:type="noteref" role="doc-noteref"' if epub else ''
    return re.sub(r'\[\^(\d+)\]', rf'<a class="ref"{x} id="r\1" href="#n\1">\1</a>', t)
puro = lambda t: escape(re.sub(r'_|\[\^\d+\]', '', t), quote=True)

caps = []
for a in sorted(glob.glob('fonte/texto/?-??.md')):
    ps = [p.strip() for p in open(a, encoding='utf-8').read().split('\n') if p.strip()]
    c = os.path.basename(a)[:-3]; caps.append(dict(cod=c, rom=ROM[int(c[2:])], sum=ps[1], ps=ps[2:]))
    assert ps[0] == f'# CAPÍTULO {ROM[int(c[2:])]}', (c, ps[0])
assert len(caps) == 62
nome = lambda c: f'{PARTES[c["cod"][0]][0]}, capítulo {c["rom"]}'
from PIL import Image
usadas = set()
def dims(n): return Image.open(f'imagens/{n}.jpg').size

def corpo(c, modo):
    out, notas, falta = [], [], list(LABS.get(c['cod'], [])) if modo == 'web' else []
    for p in c['ps']:
        if m := re.fullmatch(r'\[\[ILUS (\w+) \| (.*?)\]\]', p):
            n, leg = m[1], m[2]; usadas.add(n); w, h = dims(n); num = n[-3:]
            pre = {'web': '../imagens/', 'epub': 'img/', 'pdf': 'imagens/'}[modo]
            img = f'<img src="{pre}{n}.jpg" alt="{"Mapa da ilha Lincoln" if n == "mapa" else "Gravura: " + puro(leg)}"' + (f' width="{w}" height="{h}" loading="lazy"' if modo == 'web' else '') + '/>'
            x = ''
            if modo == 'web' and num in FILME:
                s = FILME[num]['t']; x = f'<div class="vida"><button type="button" data-faz="viva" data-n="{num}" aria-pressed="false">▶ Dar vida à gravura</button><a href="https://youtu.be/{YT}?t={s}" target="_blank" rel="noopener">Ver no filme ({s//60}:{s%60:02d}) ↗</a></div>'
            if modo == 'web' and n == 'mapa': x = '<div class="vida"><a href="../mapa/">Abrir o mapa interativo</a></div>'
            q = f'<div class="quadro">{img}</div>' if modo == 'web' else img
            out.append(f'<figure class="{"mapa" if n == "mapa" else "ferat"}">{q}<figcaption>{inline(leg)}</figcaption>{x}</figure>')
        elif m := re.match(r'\[\^(\d+)\]: (.*)', p):
            t = f'<p><a href="#r{m[1]}">{m[1]}</a>. {inline(m[2])}</p>'
            notas.append(f'<aside epub:type="footnote" role="doc-footnote" id="n{m[1]}">{t}</aside>' if modo == 'epub' else f'<div id="n{m[1]}">{t}</div>')
        else:
            assert '[[' not in p, (c['cod'], p[:80])
            out.append(f'<p>{inline(p, modo == "epub")}</p>')
            for tr, lab in falta[:]:
                if tr in p: out.append(f'<div class="lab" data-lab="{lab}"></div>'); falta.remove((tr, lab))
            if modo == 'web' and c['cod'] == '1-01' and 'E ao mar com a barquinha' in p: out.append(viva('003', 'a barquinha cai no mar'))
    assert not falta, (c['cod'], falta)
    if c['cod'] == '1-11' and modo == 'web': out.append('<div class="convite"><p>A ilha agora tem nome. Veja no mapa os lugares que os colonos acabam de batizar.</p><a class="btn cheio" href="../mapa/">Abrir o mapa da ilha</a></div>')
    if c['cod'] == '3-16' and modo == 'web': out.append('<div class="convite"><p>Veja também esta história em quadrinhos, numa adaptação livre em doze páginas.</p><a class="btn cheio" href="../quadrinhos/">Ler os quadrinhos</a></div>')
    return '\n'.join(out) + (('<hr/>' if modo == 'epub' else '') + '<div class="notas">' + ''.join(notas) + '</div>' if notas else '')

def pagina(titulo, desc, conteudo, base, css, attrs='', js='', caminho='', lang='pt-BR', par=None):
    alt = '' if par is None else ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">' + chr(10) for l, u in zip(('pt-BR', 'en'), par))
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE}img/social{"-en" if lang == "en" else ""}.jpg">
<meta property="og:url" content="{SITE}{caminho}">
<meta name="twitter:card" content="summary_large_image">
{alt}<link rel="icon" href="{base}img/icone.png">
<link rel="stylesheet" href="{base}css/livro.css">
{"".join(f'<link rel="stylesheet" href="{base}css/{c}.css">' + chr(10) for c in css)}</head>
<body{attrs}>
{conteudo}
{"".join(f'<script src="{base}js/{j}.js"></script>' + chr(10) for j in js)}</body>
</html>
'''
tema = '<script>try{document.documentElement.dataset.tema=JSON.parse(localStorage.getItem("ilha.tema"))||"papel"}catch(e){}</script>'
botoes = '<button type="button" data-faz="menor" aria-label="Diminuir a letra">A−</button><button type="button" data-faz="maior" aria-label="Aumentar a letra">A+</button><button type="button" data-faz="tema" aria-label="Trocar entre papel e noite">◐</button>'

# ---------- leitor ----------
def viva(n, alt):
    usadas.add('ferat' + n); w, h = dims('ferat' + n)
    return f'<figure class="ferat"><div class="quadro"><img src="../imagens/ferat{n}.jpg" alt="Gravura: {alt}" width="{w}" height="{h}"/></div><div class="vida"><button type="button" data-faz="viva" data-n="{n}" aria-pressed="false">▶ Dar vida à gravura</button><a href="https://youtu.be/{YT}?t={FILME[n]["t"]}" target="_blank" rel="noopener">Ver no filme ↗</a></div></figure>'
for i, c in enumerate(caps):
    p = PARTES[c['cod'][0]]; ant, prox = (caps[i-1] if i else None), (caps[i+1] if i < 61 else None)
    abre = viva('002', 'o balão rasgado sobre o mar') if c['cod'] == '1-01' else ''
    h = f'''{tema}<header class="barra"><a href="./">☰ Sumário</a><span class="onde">{p[1]} · {c["rom"]}</span>{botoes}<div class="progresso"></div></header>
<main><p class="parte">{p[0]} · {p[1]}</p><h1>Capítulo {c["rom"]}</h1><p class="sum">{inline(c["sum"])}</p>{abre}
<div class="texto">
{corpo(c, "web")}
</div>
<nav class="passo" aria-label="Capítulos">{f'<a href="{ant["cod"]}.html">← Capítulo {ant["rom"]}</a>' if ant else '<span></span>'}{f'<a href="{prox["cod"]}.html">{"Capítulo " + prox["rom"] if prox["cod"][0] == c["cod"][0] else PARTES[prox["cod"][0]][0]} →</a>' if prox else '<a href="../">Fim · Voltar ao início</a>'}</nav></main>'''
    js = (['costa'] if c['cod'] == '1-14' else []) + (['labs'] if c['cod'] in LABS else []) + ['ler']
    open(f'ler/{c["cod"]}.html', 'w', encoding='utf-8').write(pagina(f'{nome(c)} · A Ilha Misteriosa', puro(c['sum'])[:250], h, '../', ['ler'], f' data-cap="{c["cod"]}" data-nome="{nome(c)}"', js, f'ler/{c["cod"]}.html', par=(f'ler/{c["cod"]}.html', f'en/read/{c["cod"]}.html')))
s = ''
for k, (a, b) in PARTES.items():
    s += f'<h2>{a}<br>{b}</h2><ol>' + ''.join(f'<li data-lido="{c["cod"]}"><a href="{c["cod"]}.html"><b>{c["rom"]}</b><span>{inline(" — ".join(c["sum"].split(" — ")[:3]))}</span></a></li>' for c in caps if c['cod'][0] == k) + '</ol>'
open('ler/index.html', 'w', encoding='utf-8').write(pagina('Ler A Ilha Misteriosa, de Júlio Verne', 'O romance completo em português, em 62 capítulos, com as gravuras de Jules Férat.', f'''{tema}<header class="barra"><a href="../">← Início</a><span class="onde">A Ilha Misteriosa</span>{botoes}<div class="progresso"></div></header>
<main class="sumario"><p class="parte">Júlio Verne</p><h1>A Ilha Misteriosa</h1><p id="continuar" hidden style="text-align:center"><a class="btn cheio" href="#"></a></p>{s}
<p style="font-size:.85em;margin-top:3em;text-align:center">Tradução do francês feita pelo Claude Opus 5.6, da Anthropic, sob a direção de Marcelo Rovai.<br>Gravuras de Jules Férat, gravadas por Barbant.</p></main>''', '../', ['ler'], js=['ler'], caminho='ler/', par=('ler/', 'en/read/')))

# ---------- páginas escritas à mão ----------
import ingles, leitor_en
ingles.traduz('ler', ingles.LER); leitor_en.monta(globals()); ingles.traduz('labs', ingles.LABS); ingles.traduz('mapa', ingles.MAPA)
for pg, css, js, pt, en in (('index', ['casa'], ['ler'], '', 'en/'), ('mapa', ['casa', 'mapa'], ['mapa'], 'mapa/', 'en/map/'), ('laboratorio', ['casa'], ['costa', 'labs'], 'laboratorio/', 'en/laboratory/')):
    for lang, dest in (('pt-BR', pt), ('en', en)):
        E = lang == 'en'; tit, desc, h = open(f'fonte/paginas/{pg}{".en" if E else ""}.html', encoding='utf-8').read().split('\n', 2)
        h = h.replace('{{YT}}', YT).replace('{{CAPS}}', ''.join(f'<option value="{c["cod"]}">' + (f'Part {c["cod"][0]}, ch. {c["rom"]}' if E else f'{c["cod"][0]}ª parte, cap. {c["rom"]}') + '</option>' for c in caps))
        scripts = [j + '.en' if j in ('labs', 'mapa') else j for j in js if j != 'ler'] if E else js
        if dest: os.makedirs(dest, exist_ok=True)
        open(f'{dest}index.html', 'w', encoding='utf-8').write(pagina(tit, desc, h, '../' * dest.count('/'), css, js=scripts, caminho=dest, lang=lang, par=(pt, en)))
tit, desc, h = open('fonte/paginas/quadrinhos.html', encoding='utf-8').read().split('\n', 2)   # só em português
open('quadrinhos/index.html', 'w', encoding='utf-8').write(pagina(tit, desc, h, '../', ['casa'], caminho='quadrinhos/').replace('img/social.jpg', 'quadrinhos/img/capa.jpg'))
faltam = [n for n in FILME if 'ferat' + n not in usadas]; assert not faltam, faltam
print('site:', len(caps), 'capítulos,', len(usadas), 'imagens')
if '--livros' not in sys.argv: sys.exit()

# ---------- capa, EPUB, PDF, Markdown ----------
from PIL import ImageDraw, ImageFont, ImageOps
F = lambda n, z: ImageFont.truetype(f'/System/Library/Fonts/Supplemental/{n}.ttf', z)
def gravura(n, larg):
    g = Image.open(f'imagens/{n}.jpg').convert('L'); w, h = g.size; g = g.crop((4, 5, w-4, h-5)); g = g.resize((larg, round(g.height*larg/g.width)), Image.LANCZOS)
    return ImageOps.colorize(ImageOps.autocontrast(g), '#1b150f', '#f0e4cb')
def desenha(W, H, cx, blocos, g, gx, gy, borda=0):
    im = Image.new('RGB', (W, H), '#1f3329'); d = ImageDraw.Draw(im)
    if borda: d.rectangle([borda, borda, W-borda, H-borda], outline='#c9a45a', width=6); d.rectangle([borda+16, borda+16, W-borda-16, H-borda-16], outline='#c9a45a', width=2)
    d.rectangle([gx-10, gy-10, gx+g.width+9, gy+g.height+9], fill='#c9a45a'); im.paste(g, (gx, gy))
    for t, y, f, z, cor in blocos: d.text((cx, y), t, font=F(f, z), fill=cor, anchor='mm')
    return im
g = gravura('ferat002', 1120)
desenha(1600, 2400, 800, [('JÚLIO VERNE', 270, 'Georgia', 78, '#d9c08a'), ('A ILHA', 470, 'Georgia Bold', 180, '#f6ecd2'), ('MISTERIOSA', 670, 'Georgia Bold', 180, '#f6ecd2'), ('com as gravuras de Jules Férat', 2060, 'Georgia Italic', 58, '#d9c08a'), ('Edição em português', 2160, 'Georgia', 46, '#d9c08a')], g, 240, 870, 60).save('img/capa.jpg', quality=88)
g = gravura('ferat002', 560)
desenha(1200, 630, 300, [('JÚLIO VERNE', 120, 'Georgia', 36, '#d9c08a'), ('A ILHA', 230, 'Georgia Bold', 84, '#f6ecd2'), ('MISTERIOSA', 325, 'Georgia Bold', 76, '#f6ecd2'), ('livro interativo', 430, 'Georgia Italic', 44, '#f0b64a'), ('em português', 490, 'Georgia Italic', 34, '#d9c08a')], g, 605, 50).save('img/social.jpg', quality=86)
g = gravura('ferat002', 1120)
desenha(1600, 2400, 800, [('JULES VERNE', 270, 'Georgia', 78, '#d9c08a'), ('THE MYSTERIOUS', 470, 'Georgia Bold', 138, '#f6ecd2'), ('ISLAND', 670, 'Georgia Bold', 200, '#f6ecd2'), ('with the engravings of Jules Férat', 2060, 'Georgia Italic', 58, '#d9c08a')], g, 240, 870, 60).save('img/cover-en.jpg', quality=88)
g = gravura('ferat002', 560); T = [('JULES VERNE', 120, 'Georgia', 36, '#d9c08a'), ('THE MYSTERIOUS', 230, 'Georgia Bold', 57, '#f6ecd2'), ('ISLAND', 325, 'Georgia Bold', 92, '#f6ecd2')]
desenha(1200, 630, 300, T + [('interactive edition', 450, 'Georgia Italic', 44, '#f0b64a')], g, 605, 50).save('img/social-en.jpg', quality=86)
g = gravura('ferat002', 640)
desenha(1280, 720, 300, [(t, y + 40, f, z, c) for t, y, f, z, c in T] + [('THE WHOLE BOOK', 480, 'Georgia Bold', 44, '#f0b64a'), ('in 20 minutes', 545, 'Georgia Italic', 42, '#f6ecd2')], g, 605, 50).save('img/film-en.jpg', quality=86)
ic = Image.new('RGB', (128, 128), '#1f3329'); ImageDraw.Draw(ic).text((64, 66), 'I', font=F('Georgia Bold', 100), fill='#ecd196', anchor='mm'); ic.save('img/icone.png')

CRED = ('<p>Júlio Verne, <i>L’Île mystérieuse</i>, 1874. Traduzido do francês pelo Claude Opus 5.6, da Anthropic, sob a direção de Marcelo Rovai.</p><p>Texto francês: Wikisource. Gravuras de Jules Férat, gravadas por Barbant: Wikimedia Commons, domínio público.</p>'
        f'<p>Esta edição está sob a licença CC BY 4.0. Livro interativo, com mapa, laboratório e vídeo: <a href="{SITE}">mjrovai.github.io/A-Ilha-Misteriosa</a></p>')
CSS = '''body{line-height:1.5;margin:0 5%}p{margin:0;text-indent:1.3em;text-align:justify;hyphens:auto;-webkit-hyphens:auto}
h1{font-size:1.4em;text-align:center;font-weight:normal;margin:1.2em 0 .8em}.sum{text-indent:0;font-size:.88em;font-style:italic;margin:0 6% 2em}.sum i,figcaption i{font-style:normal}
figure{margin:1.4em 0;text-align:center;page-break-inside:avoid;break-inside:avoid}figure img{max-width:100%;max-height:85vh}figcaption{font-size:.85em;font-style:italic;margin-top:.4em}
.ref{font-size:.7em;vertical-align:super;line-height:0;text-decoration:none}aside p,.notas p{font-size:.85em;text-indent:0;margin:.5em 0}hr{width:30%;margin:2em auto 1em}
.centro{text-align:center;margin-top:18%}.centro p{text-align:center;text-indent:0;margin:.8em 0}.credito{margin-top:3em}.credito p{text-indent:0;margin:.8em 0;text-align:left;font-size:.9em}.capa{margin:0;text-align:center}.capa img{max-width:100%;max-height:100vh}'''
def xp(t, h, a=''): return f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="pt-BR" xml:lang="pt-BR">\n<head><meta charset="utf-8"/><title>{escape(t)}</title><link rel="stylesheet" href="estilo.css"/></head>\n<body{a}>\n{h}\n</body></html>'
rosto = '<div class="centro"><p>JÚLIO VERNE</p><h1>A Ilha Misteriosa</h1><p>Com as gravuras de Jules Férat</p></div><div class="credito">' + CRED + '</div>'
docs = [('capa', xp('Capa', '<div><img src="img/capa.jpg" alt="Capa: A Ilha Misteriosa, de Júlio Verne"/></div>', ' class="capa"')), ('rosto', xp('A Ilha Misteriosa', rosto))]
nav, pdf, md = '<li><a href="rosto.xhtml">Folha de rosto</a></li>', '', '# A Ilha Misteriosa\n\nJúlio Verne\n\n' + re.sub(r'<a href="([^"]+)">([^<]+)</a>', r'[\2](\1)', CRED).replace('<p>', '').replace('</p>', '\n\n').replace('<i>', '*').replace('</i>', '*')
for k, (a, b) in PARTES.items():
    ab = f'<div class="centro"><p>{a.upper()}</p><h1>{b}</h1></div>' + ('<figure><img src="%sferat003.jpg" alt="Gravura: a barquinha do balão sobre o mar"/></figure>' if k == '1' else '')
    docs.append((f'parte{k}', xp(b, ab.replace('%s', 'img/')))); pdf += f'<section class="abre">{ab.replace("%s", "imagens/")}</section>'; md += f'## {a}: {b}\n\n'; nav += f'<li><a href="parte{k}.xhtml">{a}: {b}</a><ol>'
    for c in caps:
        if c['cod'][0] != k: continue
        t = f'<h1>Capítulo {c["rom"]}</h1><p class="sum">{inline(c["sum"])}</p>'
        docs.append((f'c{c["cod"]}', xp(nome(c), t + corpo(c, 'epub')))); nav += f'<li><a href="c{c["cod"]}.xhtml">Capítulo {c["rom"]}</a></li>'
        pdf += f'<section class="cap">{t}{corpo(c, "pdf")}</section>'
        md += f'### Capítulo {c["rom"]}\n\n*{c["sum"].replace("_", "")}*\n\n' + '\n\n'.join(re.sub(r'^\[\[ILUS (\w+) \| (.*?)\]\]$', rf'![\2]({SITE}imagens/\1.jpg)', p) for p in c['ps']) + '\n\n'
    nav += '</ol></li>'
usadas.add('ferat003'); N = 'downloads/A-Ilha-Misteriosa'
open(N + '.md', 'w', encoding='utf-8').write(md)
man = '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="css" href="estilo.css" media-type="text/css"/><item id="capaimg" href="img/capa.jpg" media-type="image/jpeg" properties="cover-image"/>' + ''.join(f'<item id="{f}" href="{f}.xhtml" media-type="application/xhtml+xml"/>' for f, _ in docs) + ''.join(f'<item id="i-{n}" href="img/{n}.jpg" media-type="image/jpeg"/>' for n in sorted(usadas))
opf = f'''<?xml version="1.0" encoding="utf-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id" xml:lang="pt-BR"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">urn:uuid:8f3a7c52-41be-4d0a-9c1f-1874a11ab001</dc:identifier><dc:title>A Ilha Misteriosa</dc:title><dc:language>pt-BR</dc:language><dc:creator>Júlio Verne</dc:creator><dc:contributor>Jules Férat (gravuras)</dc:contributor><dc:contributor>Claude Opus 5.6, sob a direção de Marcelo Rovai (tradução)</dc:contributor><dc:rights>CC BY 4.0</dc:rights><meta property="dcterms:modified">{datetime.datetime.now(datetime.timezone.utc):%Y-%m-%dT%H:%M:%SZ}</meta><meta name="cover" content="capaimg"/></metadata><manifest>{man}</manifest><spine>{"".join(f'<itemref idref="{f}"/>' for f, _ in docs)}</spine></package>'''
with zipfile.ZipFile(N + '.epub', 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('mimetype', 'application/epub+zip', zipfile.ZIP_STORED)
    z.writestr('META-INF/container.xml', '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/livro.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
    z.writestr('OEBPS/livro.opf', opf); z.writestr('OEBPS/estilo.css', CSS); z.writestr('OEBPS/nav.xhtml', xp('Sumário', f'<nav epub:type="toc" role="doc-toc"><h1>Sumário</h1><ol>{nav}</ol></nav>'))
    z.write('img/capa.jpg', 'OEBPS/img/capa.jpg')
    for f, h in docs: z.writestr(f'OEBPS/{f}.xhtml', h)
    for n in sorted(usadas): z.write(f'imagens/{n}.jpg', f'OEBPS/img/{n}.jpg')
PCSS = CSS + '''@page{size:A5;margin:18mm 15mm 17mm;@bottom-center{content:counter(page);font:9pt Georgia}}@page capa{margin:0;@bottom-center{content:none}}@page limpa{@bottom-center{content:none}}
body{margin:0;font:10.5pt/1.42 Georgia,serif}.capa{page:capa}.capa img{width:148mm;height:210mm;max-height:none;object-fit:cover;display:block}.rosto,.abre{page:limpa;break-before:page}.cap{break-before:page;string-set:none}h1{bookmark-level:2}.abre h1{bookmark-level:1}.rosto h1{bookmark-level:1}figure img{max-height:145mm}a{color:inherit;text-decoration:none}.notas{border-top:.5pt solid #777;margin-top:1.5em}'''
open('fonte/_pdf.html', 'w', encoding='utf-8').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>A Ilha Misteriosa</title><meta name="author" content="Júlio Verne"><style>{PCSS}</style></head><body><section class="capa"><img src="img/capa.jpg"></section><section class="rosto">{rosto}</section>{pdf}</body></html>')
subprocess.run(['weasyprint', '-q', '-u', R + '/', 'fonte/_pdf.html', N + '.pdf'], check=True); os.remove('fonte/_pdf.html')
print({f: round(os.path.getsize(f)/1e6, 1) for f in glob.glob('downloads/*')})
