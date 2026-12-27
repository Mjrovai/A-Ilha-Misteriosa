"""Leitor em inglês: texto do Projeto Gutenberg nº 1268 (fonte/texto-en) com as notas de gutenberg.py; 3-16 é tradução nova do francês."""
import re, os, glob, json
from html import escape
import gutenberg as G
PT = {'1': ('Part 1', 'Dropped from the Clouds'), '2': ('Part 2', 'The Abandoned'), '3': ('Part 3', 'The Secret of the Island')}
LABS = {'1-10': [('simply two glasses', 'lente')], '1-14': [('measured 333', 'altura'), ('fifty-second degree of west', 'longitude')], '1-20': [('four hundred thousand millions', 'trigo')], '2-11': [('water will one day be', 'agua')], '2-18': [('bearing the letters', 'telegrafo')]}
PG = '<p>This eBook is for the use of anyone anywhere in the United States and most other parts of the world at no cost and with almost no restrictions whatsoever. You may copy it, give it away or re-use it under the terms of the <a href="https://www.gutenberg.org/policy/license.html">Project Gutenberg License</a> included with this eBook or online at <a href="https://www.gutenberg.org">www.gutenberg.org</a>. If you are not located in the United States, you will have to check the laws of the country where you are located before using this eBook.</p>'
compara = lambda: ''.join(f'<div class="compara"><p><span class="r">Verne</span>{escape(v, quote=False)}</p><p><span class="r">1875 version</span>{escape(k, quote=False)}</p><p><i>{escape(n, quote=False)}</i></p></div>' for v, k, n in G.NEMO)

def monta(g):
    YT, FILME, SITE, pagina, dims, ROM = (g[k] for k in ('YT', 'FILME', 'SITE', 'pagina', 'dims', 'ROM'))
    os.makedirs('en/read', exist_ok=True)
    bot = g['botoes'].replace('Diminuir a letra', 'Smaller text').replace('Aumentar a letra', 'Larger text').replace('Trocar entre papel e noite', 'Switch between paper and night')
    it = lambda t: re.sub(r'\[\^(\d+)\]', r'<a class="ref" id="r\1" href="#n\1">\1</a>', re.sub(r'_([^_]+)_', r'<i>\1</i>', escape(t, quote=False)))
    def fig(n, leg):
        w, h = dims(n); num = n[-3:]; x = ''
        if num in FILME:
            s = FILME[num]['t']; x = f'<div class="vida"><button type="button" data-faz="viva" data-n="{num}" aria-pressed="false">▶ Bring the engraving to life</button><a href="https://youtu.be/{YT}?t={s}" target="_blank" rel="noopener">See it in the film ({s//60}:{s%60:02d}) ↗</a></div>'
        if n == 'mapa': x = '<div class="vida"><a href="../map/">Open the interactive map</a></div>'
        return f'<figure class="{"mapa" if n == "mapa" else "ferat"}"><div class="quadro"><img src="../../imagens/{n}.jpg" alt="Engraving: {escape(leg.replace("_", ""))}" width="{w}" height="{h}" loading="lazy"/></div><figcaption>{it(leg)}</figcaption>{x}</figure>'
    cods = sorted(G.CAPS); assert len(cods) == 62; vistos = set()
    for i, c in enumerate(cods):
        ps = [p for p in open(f'fonte/texto-en/{c}.md', encoding='utf-8').read().split('\n') if p.strip()]
        rom = ROM[int(c[2:])]; assert ps[0] == f'# CHAPTER {rom}', c
        notas = [(a, k, n) for cc, a, k, n in G.NOTAS if cc == c]; labs = list(LABS.get(c, [])); out, pes, achei = [], [], []
        for p in ps[2:]:
            if m := re.fullmatch(r'\[\[ILUS (\w+)\]\]', p): out.append(fig(m[1], G.LEGENDAS[m[1]])); vistos.add(m[1]); continue
            if m := re.match(r'\[\^(\d+)\]: (.*)', p): pes.append(f'<div id="n{m[1]}"><p><a href="#r{m[1]}">{m[1]}</a>. {it(m[2])}</p></div>'); continue
            for a, k, n in sorted((x for x in notas if x[0] in p), key=lambda x: p.index(x[0])):
                assert a not in achei and p.count(a) == 1, (c, a); achei.append(a)
            h = it(p)
            for a in [a for a in achei if a in p]:
                z, e = achei.index(a) + 1, escape(a, quote=False); assert h.count(e) == 1, (c, a)
                h = h.replace(e, f'<mark class="desvio">{e}</mark><a class="desvio-n" id="e{z}" href="#v{z}" role="button" aria-expanded="false" aria-label="Note {z}: how this differs from Verne">{z}</a>')
            out.append(f'<p>{h}</p>')
            for tr, lab in labs[:]:
                if tr in p: out.append(f'<div class="lab" data-lab="{lab}"></div>'); labs.remove((tr, lab))
            if c == '1-01' and 'into the sea with the car' in p: out.append(fig('ferat003', 'The car falls into the sea'))
        assert not labs and len(achei) == len(notas), (c, labs, [x[0] for x in notas if x[0] not in achei])
        por = {a: (k, n) for a, k, n in notas}
        if c == '1-11': out.append('<div class="convite"><p>The island now has a name. See the places the settlers have just named.</p><a class="btn cheio" href="../map/">Open the map of the island</a></div>')
        fim = '<div class="notas">' + ''.join(pes) + '</div>' if pes else ''
        if achei: fim += '<div class="notas"><p><b>Where this version departs from Verne</b></p>' + ''.join(f'<div id="v{z}"><p><a href="#e{z}">{z}</a>. <span class="corpo-n"><b>{G.TIPOS[por[a][0]]}.</b> {escape(por[a][1], quote=False)}</span></p></div>' for z, a in enumerate(achei, 1)) + '</div>'
        av = ''
        if c == '3-16':
            av = '<div class="aviso"><p><b>This chapter is a new translation from the French.</b> The 1875 version rewrote Nemo’s story and removed Verne’s criticism of British rule in India.</p><p>The people carry their original names here: Cyrus Smith is the Cyrus Harding of the other chapters, Pencroff is Pencroft, Harbert is Herbert, Nab is Neb, and Gédéon Spilett is Gideon Spilett.</p><p><a href="#compare">Compare the two versions</a></p></div>'
            fim += '<div class="notas" id="compare"><p><b>What the 1875 version did to this chapter</b></p>' + compara() + '</div>'
        elif achei: av = f'<div class="aviso"><p>{len(achei)} {"note" if len(achei) == 1 else "notes"} in this chapter. Tap a number in the text to see where the 1875 version departs from Verne.</p></div>'
        ant, prox = (cods[i-1] if i else None), (cods[i+1] if i < 61 else None); a, b = PT[c[0]]; nome = f'{a}, Chapter {rom}'
        abre = fig('ferat002', 'The balloon in the hurricane') if c == '1-01' else ''
        corpo = f'''{g["tema"]}<header class="barra"><a href="./">☰ Contents</a><span class="onde">{b} · {rom}</span>{bot}<div class="progresso"></div></header>
<main><p class="parte">{a} · {b}</p><h1>Chapter {rom}</h1><p class="sum">{it(ps[1] if c == "3-16" else G.CAPS[c])}</p>{av}{abre}
<div class="texto">
{chr(10).join(out)}
</div>{fim}
<nav class="passo" aria-label="Chapters">{f'<a href="{ant}.html">← Chapter {ROM[int(ant[2:])]}</a>' if ant else '<span></span>'}{f'<a href="{prox}.html">{"Chapter " + ROM[int(prox[2:])] if prox[0] == c[0] else PT[prox[0]][0]} →</a>' if prox else '<a href="../">The end · Back to the start</a>'}</nav></main>'''
        js = (['costa'] if c == '1-14' else []) + (['labs.en'] if c in LABS else []) + ['ler.en']
        open(f'en/read/{c}.html', 'w', encoding='utf-8').write(pagina(f'{nome} · The Mysterious Island', G.CAPS[c], corpo, '../../', ['ler'], f' data-cap="{c}" data-nome="{nome}"', js, f'en/read/{c}.html', 'en', (f'ler/{c}.html', f'en/read/{c}.html')))
    assert vistos == set(G.LEGENDAS), vistos ^ set(G.LEGENDAS)
    conta = lambda c: sum(x[0] == c for x in G.NOTAS)
    s = ''.join(f'<h2>{a}<br>{b}</h2><ol>' + ''.join(f'<li data-lido="{c}"><a href="{c}.html"><b>{ROM[int(c[2:])]}</b><span>{G.CAPS[c]}</span></a></li>' for c in cods if c[0] == k) + '</ol>' for k, (a, b) in PT.items())
    topo = lambda v, t: f'{g["tema"]}<header class="barra"><a href="{v[0]}">← {v[1]}</a><span class="onde">{t}</span>{bot}<div class="progresso"></div></header>'
    open('en/read/index.html', 'w', encoding='utf-8').write(pagina('Read The Mysterious Island, by Jules Verne', 'The full novel in the 1875 English version, with its errors marked, the engravings of Jules Férat, and a new translation of Captain Nemo’s story.', topo(('../', 'Home'), 'The Mysterious Island') + f'''
<main class="sumario"><p class="parte">Jules Verne</p><h1>The Mysterious Island</h1>
<div class="aviso"><p>This is the 1875 English version by Agnes Kinloch Kingston. Dotted lines and numbers mark {len(G.NOTAS)} places where it departs from Verne. Part 3, Chapter XVI, the story of Nemo, is newly translated from the French.</p><p><a href="errors.html">All the errors on one page</a> · <a href="../../ler/" hreflang="pt-BR">Read in Portuguese</a></p></div>
<p id="continuar" hidden style="text-align:center"><a class="btn cheio" href="#"></a></p>{s}
<div class="aviso" style="margin-top:3em"><p>Text: <a href="https://www.gutenberg.org/ebooks/1268">Project Gutenberg eBook 1268</a>, where you can also download it. We changed only the typography (dashes and degree signs) and added the engravings, notes, and chapter lines.</p>{PG}<p>Notes and the new Chapter XVI: generated by Anthropic’s Claude Opus 5.6 under the direction of Marcelo Rovai, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Engravings by Jules Férat, public domain.</p></div></main>''', '../../', ['ler'], js=['ler.en'], caminho='en/read/', lang='en', par=('ler/', 'en/read/')))
    lin = lambda k: ''.join(f'<tr><td><a href="{c}.html">{c[0]}, {ROM[int(c[2:])]}</a></td><td>“{escape(a, quote=False).replace("“", "‘").replace("”", "’")}”</td><td>{escape(n, quote=False)}</td></tr>' for c, a, kk, n in G.NOTAS if kk == k)
    tab = lambda k: f'<table><thead><tr><th>Part, chapter</th><th>1875 text</th><th>What Verne wrote</th></tr></thead><tbody>{lin(k)}</tbody></table>'
    nomes = ''.join(f'<tr><td>{escape(v)}</td><td>{escape(k)}</td></tr>' for v, k in G.NOMES)
    open('en/read/errors.html', 'w', encoding='utf-8').write(pagina('The errors in the 1875 English version · The Mysterious Island', 'Names, numbers, cuts, and changes of meaning in the Project Gutenberg text of The Mysterious Island, compared with Verne’s French.', topo(('./', 'Contents'), 'Errors') + f'''
<main class="erros"><p class="parte">The Mysterious Island</p><h1>Where the 1875 version departs from Verne</h1>
<p>We compared the Project Gutenberg text with the French original, paragraph by paragraph, using a program that looks for missing text and numbers that do not match. Each suspect was then checked against both texts before it became a note.</p>
<p>This list is not complete. The program does not catch every change of meaning, and many small cuts in descriptions are not listed.</p>
<h2>Captain Nemo’s story</h2><p>This is the most serious change. Verne’s Nemo is an Indian prince who fought British rule and lost his family for it. The 1875 version turned him into an ambitious man and praised the rule he fought. Read the <a href="3-16.html">new translation of the chapter</a>.</p>{compara()}
<h2>Names</h2><table><thead><tr><th>Verne</th><th>1875 text</th></tr></thead><tbody>{nomes}</tbody></table>
<h2>Changed meaning</h2>{tab('s')}<h2>Wrong numbers and dates</h2>{tab('n')}<h2>Left out</h2>{tab('c')}</main>''', '../../', ['ler'], js=['ler.en'], caminho='en/read/errors.html', lang='en'))
    print('leitor em inglês:', len(cods), 'capítulos,', len(G.NOTAS), 'notas')
