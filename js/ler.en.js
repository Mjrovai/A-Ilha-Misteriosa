/* Gerado por fonte/montar.py a partir de ler.js. Não edite aqui. */
(() => {
  const R = document.documentElement, L = { get(k, d) { try { return JSON.parse(localStorage.getItem('ilha.' + k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem('ilha.' + k, JSON.stringify(v)); } catch {} } };
  let corpo = L.get('corpo', 20); const pinta = () => { R.style.setProperty('--corpo', corpo + 'px'); R.dataset.tema = L.get('tema', 'papel'); }; pinta();
  const $ = s => document.querySelector(s), cap = document.body.dataset.cap;
  document.addEventListener('click', e => {
    const d = e.target.closest('.desvio-n'), p0 = d && d.closest('p');   // nota da edição em inglês: abre logo abaixo do parágrafo
    if (p0) { e.preventDefault(); const ja = document.querySelector(`.nota-aqui[data-de="${d.id}"]`); d.setAttribute('aria-expanded', !ja); if (ja) return ja.remove(); const n = document.createElement('div'); n.className = 'nota-aqui'; n.dataset.de = d.id; n.setAttribute('role', 'note'); n.innerHTML = document.querySelector(d.getAttribute('href')).querySelector('.corpo-n').innerHTML; p0.after(n); return; }
    const b = e.target.closest('[data-faz]'); if (!b) return;
    if (b.dataset.faz === 'maior' || b.dataset.faz === 'menor') { corpo = Math.min(28, Math.max(16, corpo + (b.dataset.faz === 'maior' ? 2 : -2))); L.set('corpo', corpo); pinta(); }
    if (b.dataset.faz === 'tema') { L.set('tema', R.dataset.tema === 'noite' ? 'papel' : 'noite'); pinta(); }
    if (b.dataset.faz === 'viva') {
      const q = b.closest('figure').querySelector('.quadro'); let v = q.querySelector('video');
      if (!v) { v = document.createElement('video'); v.muted = v.loop = v.playsInline = true; v.setAttribute('aria-hidden', 'true'); v.src = '../../vivas/' + b.dataset.n + '.mp4'; q.append(v); v.addEventListener('playing', () => { if (!v.paused) q.classList.add('viva'); }); v.addEventListener('error', () => { b.textContent = 'Could not load it'; }); }
      if (b.getAttribute('aria-pressed') === 'true') { v.pause(); q.classList.remove('viva'); b.setAttribute('aria-pressed', 'false'); b.textContent = '▶ Bring the engraving to life'; }
      else { v.play().catch(() => {}); b.setAttribute('aria-pressed', 'true'); b.textContent = '❚❚ Back to the engraving'; }
    }
  });
  // fora da tela, a gravura viva descansa
  if (window.IntersectionObserver) { const o = new IntersectionObserver(es => es.forEach(x => { const v = x.target.querySelector('video'); if (v && x.target.classList.contains('viva')) x.isIntersecting ? v.play().catch(() => {}) : v.pause(); })); document.querySelectorAll('.quadro').forEach(q => o.observe(q)); }
  const lidos = new Set(L.get('en.lidos', []));
  document.querySelectorAll('[data-lido]').forEach(li => li.classList.toggle('lido', lidos.has(li.dataset.lido)));
  const u = L.get('en.ultimo', null), c = $('#continuar');
  if (c && u) { c.hidden = false; const a = c.querySelector('a'); a.href = (c.dataset.base || '') + u.cap + '.html#volta'; a.textContent = 'Continue: ' + u.nome; }
  if (!cap) return;
  const alt = () => Math.max(1, R.scrollHeight - innerHeight), nome = document.body.dataset.nome;
  if (location.hash === '#volta' && u && u.cap === cap) { const vai = () => scrollTo(0, u.p * alt()); vai(); addEventListener('load', vai); }
  let espera; const anda = () => { const p = Math.min(1, scrollY / alt()); $('.progresso').style.width = p * 100 + '%'; clearTimeout(espera); espera = setTimeout(() => { L.set('en.ultimo', { cap, nome, p }); if (p > .93 && !lidos.has(cap)) { lidos.add(cap); L.set('en.lidos', [...lidos]); } if (cap > L.get('longe', '')) L.set('longe', cap); }, 250); };
  addEventListener('scroll', anda, { passive: true }); addEventListener('load', anda);
})();
