/* Gerado por fonte/montar.py a partir de mapa.js. Não edite aqui. */
(() => {
  // posições na carta de 1874, em unidades do desenho (950 de largura; a ilha vai de 230 a 1215)
  const L = [
    ['Safety Island', 668, 530, 'The first ground the castaways set foot on.', [['1-01', 'The balloon comes down on the sand. The engineer and the dog are missing.'], ['1-03', 'In the morning, they find they are on an islet, cut off from the land by a channel.']]],
    ['The Chimneys', 640, 594, 'A heap of rocks near the mouth of the river. It is their first home.', [['1-04', 'Pencroff and Harbert find the shelter.'], ['1-05', 'The only match lights the fire.']]],
    ['Northern dunes', 712, 412, 'A wide belt of sand hills on the northern coast.', [['1-07', 'Top leads his friends through the storm.'], ['1-08', 'Cyrus Smith is found alive, far from the sea.']]],
    ['Mount Franklin', 400, 482, 'The volcano of the island, covered with old craters.', [['1-10', 'The climb, and the question: island or continent?'], ['1-11', 'From the top, they see the ocean all around and name the island.'], ['3-13', 'The colonists search the caves of the volcano.'], ['3-15', 'Smoke rises from the summit again.'], ['3-19', 'The lava comes down.']]],
    ['Lake Grant', 572, 508, 'Fresh water high on the plateau. Where does it drain?', [['1-16', 'A dugong drags Top under. Something saves the dog.'], ['1-17', 'An explosion opens a new outlet for the water.'], ['3-19', 'The lava meets the lake.']]],
    ['Granite House', 628, 545, 'The cave inside the granite wall, with windows on the sea.', [['1-18', 'They climb down the old outlet of the lake and find the cave.'], ['1-19', 'A ladder, a door, and windows: the house is ready.'], ['2-06', 'Apes take over the house. One of them stays: Jup.'], ['2-11', 'Cyrus climbs down the well and sees nothing suspicious.']]],
    ['Prospect Heights', 582, 574, 'Above the wall, between the lake and the river. It becomes the colony’s farm.', [['2-07', 'The bridge, the poultry yard, and the wheat field.'], ['2-16', 'The windmill grinds the first flour.'], ['3-10', 'Cyrus climbs to the plateau and sees the farm in ruins.']]],
    ['Mercy River', 500, 690, 'The navigable river, a water road into the interior.', [['1-04', 'The current will carry the firewood to the Chimneys.'], ['1-21', 'In winter the river freezes, and they cross it on foot.'], ['2-03', 'By canoe, upriver, into the forest.']]],
    ['Far West forests', 385, 790, 'The dense woods of the Serpentine Peninsula.', [['1-11', 'Named from the top of Mount Franklin.'], ['2-04', 'The crossing to the west coast.'], ['3-11', 'The great search through the forest.']]],
    ['Reptile End', 72, 985, 'The curved tail of the island.', [['1-11', 'It really does look like a reptile’s tail.'], ['2-04', 'Spilett faces a jaguar with a single shot.']]],
    ['Tadorn’s Fens', 690, 680, 'Flooded land, full of waterfowl.', [['1-21', 'A day of hunting in the June cold.']]],
    ['Flotsam Point', 742, 574, 'The point where the sea delivers a gift.', [['2-02', 'A chest full of tools, weapons, clothes, and books.']]],
    ['Port Balloon', 595, 745, 'A small cove on the southern coast.', [['2-05', 'The envelope of the balloon turns up in a tree.'], ['2-12', 'On its first outing, the Bonadventure heads here and finds a bottle.']]],
    ['The corral', 430, 505, 'The animal enclosure, five miles from home.', [['2-08', 'The building of it, and the great mouflon drive.'], ['2-18', 'The telegraph links the corral to Granite House.'], ['3-06', 'The telegraph goes silent. At the corral, a gunshot.'], ['3-12', 'A light burning, and Ayrton is back.'], ['3-15', 'A note says to follow the new wire.']]],
    ['Union Bay', 762, 490, 'The sea in front of Granite House.', [['3-02', 'A brig drops anchor. Ayrton swims out to it.'], ['3-03', 'Six against fifty, until the sea explodes.']]],
    ['Shark Gulf', 690, 345, 'Between the two Mandible Capes, like an open mouth.', [['1-11', 'The name comes from the shape of the coast.'], ['2-20', 'The Bonadventure waits offshore for daylight, then enters the gulf.']]],
    ['Dakkar Grotto', 322, 565, 'A cavern that opens only to the sea.', [['3-15', 'The one who helped the colonists is waiting for them.'], ['3-17', 'The last request and the farewell.'], ['3-18', 'The back wall is cracked.']]]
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
    fic.innerHTML = `<h2>${l[0]}</h2><p style="margin:.3em 0 0">${l[3]}</p><ul>${l[4].filter(e => e[0] <= ate).map(e => `<li>${e[1]}<a href="../read/${e[0]}.html">Read: Part ${e[0][0]}, Chapter ${rom(+e[0].slice(2))}</a></li>`).join('')}</ul>`;
    document.querySelectorAll('[data-i]').forEach(b => b.setAttribute('aria-pressed', b.dataset.i == i));
    if (foca) { if (z < 2 && rola.clientWidth < 620) zoom(2.4, pos(l)); else alvo(...pos(l)); }
  }
  function pinta() {
    const ate = sel.value; carta.querySelectorAll('.pino').forEach(p => p.remove()); lug.innerHTML = ''; let n = 0;
    L.forEach((l, i) => {
      if (l[4][0][0] > ate) return; const [x, y] = pos(l); n++;
      for (const [pai, cls, t] of [[carta, 'pino', n], [lug, '', `${n}. ${l[0]}`]]) { const b = document.createElement('button'); b.type = 'button'; b.className = cls; b.dataset.i = i; b.textContent = t; if (cls) { b.style.left = x * 100 + '%'; b.style.top = y * 100 + '%'; b.setAttribute('aria-label', l[0]); b.title = l[0]; } b.setAttribute('aria-pressed', 'false'); b.onclick = () => abre(i, !cls); pai.append(b); }
    });
    if (atual != null && L[atual][4][0][0] <= ate) abre(atual); else { atual = null; fic.innerHTML = '<h2>Choose a place</h2><p style="margin:.3em 0 0">Tap a number on the map or a name on the list to see what happened there.</p>'; }
  }
  sel.onchange = pinta; $('#mais').onclick = () => zoom(z * 1.5); $('#menos').onclick = () => zoom(z / 1.5); pinta();
})();
