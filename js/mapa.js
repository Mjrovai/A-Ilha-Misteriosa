(() => {
  // posições na carta de 1874, em unidades do desenho (950 de largura; a ilha vai de 230 a 1215)
  const L = [
    ['Ilhota da Salvação', 668, 530, 'O primeiro chão que os náufragos pisaram.', [['1-01', 'O balão cai na areia. Faltam o engenheiro e o cão.'], ['1-03', 'De manhã eles descobrem que estão numa ilhota, separada da terra por um canal.']]],
    ['As Chaminés', 640, 594, 'Um amontoado de rochedos perto da foz do rio. É a primeira casa.', [['1-04', 'Pencroff e Harbert acham o abrigo.'], ['1-05', 'O único fósforo acende o fogo.']]],
    ['Dunas do norte', 712, 412, 'Uma larga faixa de colinas de areia na costa norte.', [['1-07', 'Top guia os amigos na tempestade.'], ['1-08', 'Cyrus Smith é encontrado vivo, longe do mar.']]],
    ['Monte Franklin', 400, 482, 'O vulcão da ilha, coberto de crateras antigas.', [['1-10', 'A subida, e a pergunta: ilha ou continente?'], ['1-11', 'Do alto, eles veem o mar por toda a volta e dão nome à ilha.'], ['3-13', 'Os colonos revistam as grutas do vulcão.'], ['3-15', 'O cume volta a soltar fumaça.'], ['3-19', 'A lava desce.']]],
    ['Lago Grant', 572, 508, 'Água doce no alto do planalto. Por onde ela escoa?', [['1-16', 'Um dugongo arrasta Top para o fundo. Alguma coisa salva o cão.'], ['1-17', 'Uma explosão abre nova saída para a água.'], ['3-19', 'A lava encontra o lago.']]],
    ['Granite-house', 628, 545, 'A caverna dentro da muralha de granito, com janelas para o mar.', [['1-18', 'Eles descem pelo antigo escoadouro do lago e acham a caverna.'], ['1-19', 'Uma escada, uma porta e janelas: a casa está pronta.'], ['2-06', 'Macacos tomam a casa. Um deles fica: Jup.'], ['2-11', 'Cyrus desce ao poço e não vê nada de suspeito.']]],
    ['Planalto da Vista Grande', 582, 574, 'Acima da muralha, entre o lago e o rio. Vira a fazenda da colônia.', [['2-07', 'A ponte, o galinheiro e o campo de trigo.'], ['2-16', 'O moinho faz a primeira farinha.'], ['3-10', 'Cyrus sobe ao planalto e vê a fazenda em ruínas.']]],
    ['Rio Mercy', 500, 690, 'O rio navegável, estrada de água para o interior.', [['1-04', 'A correnteza vai levar a lenha até as Chaminés.'], ['1-21', 'No inverno o rio congela, e atravessa-se a pé.'], ['2-03', 'De canoa, rio acima, floresta adentro.']]],
    ['Florestas do Far West', 385, 790, 'As matas densas da península Serpentina.', [['1-11', 'Batizadas do alto do monte Franklin.'], ['2-04', 'A travessia até a costa oeste.'], ['3-11', 'A grande busca pela floresta.']]],
    ['Promontório do Réptil', 72, 985, 'A cauda recurvada da ilha.', [['1-11', 'Parece mesmo uma cauda de réptil.'], ['2-04', 'Spilett enfrenta um jaguar com um tiro só.']]],
    ['Pântano das Tadornas', 690, 680, 'Terreno alagado, cheio de aves aquáticas.', [['1-21', 'Um dia de caça no frio de junho.']]],
    ['Ponta dos Destroços', 742, 574, 'A ponta de areia onde o mar entrega um presente.', [['2-02', 'Uma caixa cheia de ferramentas, armas, roupas e livros.']]],
    ['Porto Balão', 595, 745, 'Uma pequena enseada na costa sul.', [['2-05', 'O invólucro do balão aparece preso numa árvore.'], ['2-12', 'O Bonadventure, no primeiro passeio, ruma para cá e acha uma garrafa.']]],
    ['O curral', 430, 505, 'O cercado dos animais, a cinco milhas de casa.', [['2-08', 'A construção e a grande batida dos muflões.'], ['2-18', 'O telégrafo liga o curral a Granite-house.'], ['3-06', 'O telégrafo se cala. No curral, um tiro.'], ['3-12', 'Uma luz acesa, e Ayrton de volta.'], ['3-15', 'Um bilhete manda seguir o novo fio.']]],
    ['Baía da União', 762, 490, 'O mar em frente a Granite-house.', [['3-02', 'Um brigue lança âncora. Ayrton nada até ele.'], ['3-03', 'Seis contra cinquenta, até o mar explodir.']]],
    ['Golfo do Tubarão', 690, 345, 'Entre os dois cabos Mandíbula, como uma boca aberta.', [['1-11', 'O nome vem do desenho da costa.'], ['2-20', 'O Bonadventure espera o dia ao largo e depois entra no golfo.']]],
    ['Cripta Dakkar', 322, 565, 'Uma caverna que só se abre para o mar.', [['3-15', 'Quem ajudava os colonos espera por eles.'], ['3-17', 'O último pedido e o adeus.'], ['3-18', 'A parede do fundo está rachada.']]]
  ];
  const $ = s => document.querySelector(s), carta = $('.carta'), rola = $('.rola'), lug = $('.lugares'), sel = $('#ate'), fic = $('.ficha');
  const le = (k, d) => { try { return JSON.parse(localStorage.getItem('ilha.' + k)) ?? d; } catch { return d; } };
  const rom = n => ['', ...'I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII'.split(' ')][n];
  let z = 1, atual = null;
  const longe = le('longe', ''); sel.value = longe > '1-11' ? longe : '1-11';
  const alvo = (x, y, suave = true) => rola.scrollTo({ left: carta.offsetWidth * x - rola.clientWidth / 2, top: carta.offsetHeight * y - rola.clientHeight / 2, behavior: suave && !matchMedia('(prefers-reduced-motion:reduce)').matches ? 'smooth' : 'auto' });
  const pos = l => [l[1] / 950, (l[2] - 230) / 985];
  function zoom(n, foco) { const cx = foco ? foco[0] : (rola.scrollLeft + rola.clientWidth / 2) / carta.offsetWidth, cy = foco ? foco[1] : (rola.scrollTop + rola.clientHeight / 2) / carta.offsetHeight; z = Math.min(4, Math.max(1, n)); carta.style.width = z * 100 + '%'; alvo(cx, cy, false); }
  function abre(i, foca) {
    atual = i; const l = L[i], ate = sel.value;
    fic.innerHTML = `<h2>${l[0]}</h2><p style="margin:.3em 0 0">${l[3]}</p><ul>${l[4].filter(e => e[0] <= ate).map(e => `<li>${e[1]}<a href="../ler/${e[0]}.html">Ler: ${e[0][0]}ª parte, capítulo ${rom(+e[0].slice(2))}</a></li>`).join('')}</ul>`;
    document.querySelectorAll('[data-i]').forEach(b => b.setAttribute('aria-pressed', b.dataset.i == i));
    if (foca) { if (z < 2 && rola.clientWidth < 620) zoom(2.4, pos(l)); else alvo(...pos(l)); }
  }
  function pinta() {
    const ate = sel.value; carta.querySelectorAll('.pino').forEach(p => p.remove()); lug.innerHTML = ''; let n = 0;
    L.forEach((l, i) => {
      if (l[4][0][0] > ate) return; const [x, y] = pos(l); n++;
      for (const [pai, cls, t] of [[carta, 'pino', n], [lug, '', `${n}. ${l[0]}`]]) { const b = document.createElement('button'); b.type = 'button'; b.className = cls; b.dataset.i = i; b.textContent = t; if (cls) { b.style.left = x * 100 + '%'; b.style.top = y * 100 + '%'; b.setAttribute('aria-label', l[0]); b.title = l[0]; } b.setAttribute('aria-pressed', 'false'); b.onclick = () => abre(i, !cls); pai.append(b); }
    });
    if (atual != null && L[atual][4][0][0] <= ate) abre(atual); else { atual = null; fic.innerHTML = '<h2>Escolha um lugar</h2><p style="margin:.3em 0 0">Toque num número da carta ou num nome da lista para saber o que aconteceu ali.</p>'; }
  }
  sel.onchange = pinta; $('#mais').onclick = () => zoom(z * 1.5); $('#menos').onclick = () => zoom(z / 1.5); pinta();
})();
