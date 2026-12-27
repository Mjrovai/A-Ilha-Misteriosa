/* Gerado por fonte/montar.py a partir de labs.js. Não edite aqui. */
/* Laboratório da ilha Lincoln: seis experiências do livro. Cada <div class="lab" data-lab="nome"> vira um simulador. */
(() => {
  const N = (x, d = 0) => x.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
  const T = '#241911', S = '#6b431c', B = '#a8431b', A = '#5f8b94';
  const tx = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.z || 21}" fill="${o.c || T}" text-anchor="${o.a || 'middle'}" ${o.b ? 'font-weight="700"' : ''} ${o.i ? 'font-style="italic"' : ''}>${s}</text>`;
  const ln = (x, y, X, Y, o = {}) => `<line x1="${x}" y1="${y}" x2="${X}" y2="${Y}" stroke="${o.c || T}" stroke-width="${o.w || 2.5}" stroke-linecap="round" ${o.d ? `stroke-dasharray="${o.d}"` : ''} ${o.o != null ? `opacity="${o.o}"` : ''}/>`;
  const svg = (h, d) => `<svg viewBox="0 0 640 ${h}" role="img" aria-label="${d}"></svg>`;
  const HACH = '<defs><pattern id="hc" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#cbb583"/><line x1="0" y1="0" x2="0" y2="8" stroke="#241911" stroke-opacity=".35" stroke-width="2"/></pattern></defs>';
  let serie = 0; const faixa = (r, min, max, passo, v) => { const id = 'r' + (++serie); return `<label for="${id}">${r}</label><input id="${id}" type="range" min="${min}" max="${max}" step="${passo}" value="${v}">`; };
  const labs = {
    altura(e) {
      e.innerHTML = `<h3>The height of the wall</h3><p>Lie down on the sand and move back or forth until the tip of the pole touches the crest of the wall. The pole rises 10 feet above the sand and stands 485 feet from the wall.</p>${svg(340, 'Pole, observer lying down, and wall')}${faixa('Distance from your eye to the pole: <output></output>', 5, 40, .5, 32)}<div class="conta" aria-live="polite"></div><p class="nota">Not drawn to scale. The numbers are Verne’s.</p>`;
      const g = e.querySelector('svg'), r = e.querySelector('input'), faz = () => {
        const x = +r.value, h = 10 * (x + 485) / x, k = 5 * x, ex = 210 - k, hs = 42 * (400 + k) / k, ok = x === 15, y = 285 - hs;
        const dy = y < 8 ? (285 - 8) / hs : 1, X = ex + (610 - ex) * dy;
        g.innerHTML = HACH + `<path d="M610 285 L604 160 L610 19 L640 14 V285Z" fill="url(#hc)" stroke="${T}" stroke-width="3"/>` + ln(0, 285, 640, 285, { w: 3 }) + ln(210, 285, 210, 243, { w: 7, c: S }) + ln(ex, 283, X, 285 - (285 - Math.max(y, 8)), { c: ok ? '#2c6137' : B, d: '9 7', w: 3 }) + `<circle cx="${ex}" cy="277" r="7" fill="${T}"/>` + ln(ex - 9, 281, ex - 46, 281, { w: 8 }) + tx(222, 262, '10 feet', { a: 'start', c: S }) + ln(ex, 303, 210, 303, { c: B }) + tx(Math.max(60, (ex + 210) / 2), 328, N(x, x % 1 ? 1 : 0) + ' feet', { c: B, b: 1 }) + tx(556, 262, ok ? '333' : '?', { z: 34, c: B, b: 1 });
        e.querySelector('output').textContent = N(x, x % 1 ? 1 : 0) + ' feet';
        e.querySelector('.conta').innerHTML = ok ? `<span class="certo">Lined up!</span> 15 is to 500 as 10 is to the height.<br>10 × 500 ÷ 15 = <b>333 feet</b>, about 101 meters.` : `Your line of sight passes <b>${h > 333.4 ? 'above' : 'below'}</b> the crest. ${h > 333.4 ? 'Move away from the pole.' : 'Move closer to the pole.'}`;
      }; r.oninput = faz; faz();
    },
    longitude(e) {
      e.innerHTML = `<h3>Longitude by the clock</h3><p>It is noon on the island: the shadow of the stick is at its shortest. Spilett’s watch still keeps Washington time. What time is it there?</p>${svg(330, 'Map of the Pacific with the calculated meridian')}${faixa('Spilett’s watch: <output></output>', 720, 1100, 1, 840)}<div class="conta" aria-live="polite"></div><p class="nota">The Sun moves 15 degrees per hour. Every minute of error in the watch shifts the island by a quarter of a degree. The latitude drawn here comes from the map in the original edition, 34° 57′ south.</p>`;
      const g = e.querySelector('svg'), r = e.querySelector('input'), X = l => (l + 185) * 640 / 155, Y = l => 150 - l * 640 / 155 * .72;
      const terra = (window.COSTA || []).map(p => 'M' + p.map(q => X(q[0]).toFixed(1) + ' ' + Y(q[1]).toFixed(1)).join('L') + 'Z').join('');
      const faz = () => {
        const m = +r.value, d = (m - 720) / 4, lo = 77.05 + d, x = X(-lo), h = Math.floor(m / 60), mi = String(m % 60).padStart(2, '0'), ok = m >= 1018 && m <= 1024;
        g.innerHTML = `<rect width="640" height="330" fill="#d3dccf"/><path d="${terra}" fill="#cbb583" stroke="${T}" stroke-width="1"/>` + ln(0, 150, 640, 150, { w: 1, o: .5, d: '4 5' }) + tx(8, 144, 'equator', { a: 'start', z: 16, i: 1 }) + `<circle cx="${X(-77)}" cy="${Y(38.9)}" r="6" fill="${B}"/>` + tx(X(-77) + 12, Y(38.9) + 6, 'Washington', { a: 'start', z: 18, b: 1 }) + ln(x, 0, x, 330, { c: ok ? '#2c6137' : B, w: 3, d: '9 6' }) + `<circle cx="${x}" cy="${Y(-34.95)}" r="${ok ? 11 : 8}" fill="${ok ? '#2c6137' : B}" stroke="#fff" stroke-width="2"/>` + tx(Math.min(x + 16, 520), Y(-34.95) + 7, ok ? 'Lincoln Island' : 'is it here?', { a: 'start', z: 20, b: 1 });
        e.querySelector('output').textContent = `${h % 12 || 12}:${mi} p.m.`;
        e.querySelector('.conta').innerHTML = `Difference: ${Math.floor((m - 720) / 60)} h ${(m - 720) % 60} min → ${N(d, 2)}°<br>77° for Washington + ${N(d, 2)}° = <b>${N(77 + d, 1)}° west</b>${ok ? '<br><span class="certo">This is the time in the book: 5:01 p.m.</span> Cyrus rounds it to 5 hours and announces 152°.' : ''}`;
      }; r.oninput = faz; faz();
    },
    trigo(e) {
      e.innerHTML = `<h3>One grain of wheat</h3><p>Every grain planted yields ten ears. Every ear holds eighty grains. Choose how many harvests to wait for, replanting everything.</p>${svg(230, 'Number of grains per harvest')}${faixa('Harvests: <output></output>', 0, 4, 1, 0)}<div class="conta" aria-live="polite"></div><p class="nota">Cyrus Smith’s arithmetic, with no pests or losses, at 130,000 grains per bushel. With two harvests a year, the fourth arrives in two years.</p>`;
      const g = e.querySelector('svg'), r = e.querySelector('input'), faz = () => {
        const n = +r.value, q = 800 ** n, vale = n ? 800 ** (n - 1) : 1, k = n ? 800 : 1; let s = '';
        for (let i = 0; i < k; i++) { const c = 40, x = n ? 16 + (i % c) * 15.6 : 320, y = n ? 14 + Math.floor(i / c) * 9.7 : 100; s += `<ellipse cx="${x}" cy="${y}" rx="${n ? 4.6 : 20}" ry="${n ? 2.7 : 11}" fill="#c98f2c" stroke="${S}" stroke-width="${n ? .7 : 2}" transform="rotate(-25 ${x} ${y})"/>`; }
        g.innerHTML = s + tx(320, 222, n < 2 ? 'each drawing is 1 grain' : `each drawing stands for ${N(vale)} grains`, { z: 20, i: 1 });
        e.querySelector('output').textContent = n; const al = q / 130000;
        e.querySelector('.conta').innerHTML = `<b>${N(q)}</b> ${n ? 'grains' : 'grain'}${al >= 1 ? `<br>about ${N(al)} bushels` : ''}`;
      }; r.oninput = faz; faz();
    },
    lente(e) {
      e.innerHTML = `<h3>The water lens</h3><p>Two watch glasses, water in between, and clay around the edge. Change the height of the lens until the spot of light on the moss is very small.</p>${svg(370, 'Lens focusing the rays of the Sun')}${faixa('Lens height: <output></output>', 3, 18, .25, 4)}<div class="linha"><button type="button">Take the water out</button></div><div class="conta" aria-live="polite"></div><p class="nota">Verne gives no measurements. Here the glasses have a 6 cm radius of curvature, which puts the focus of the water lens at 9 cm. With air instead of water, the rays go through almost undeflected, and there is no focus. Never point a lens at the Sun without an adult nearby.</p>`;
      const g = e.querySelector('svg'), r = e.querySelector('input'), b = e.querySelector('button'); let agua = true;
      const faz = () => {
        const d = +r.value, f = 9, k = agua ? Math.abs(1 - d / f) : 1, y = 315 - d * 13.5, ok = agua && k < .06; let s = '';
        for (let i = -4; i <= 4; i++) { const x = 320 + i * 22; s += ln(x, 14, x, y, { c: '#d18a1e', w: 3 }) + ln(x, y, 320 + i * 22 * (agua ? 1 - d / f : 1), 315, { c: '#d18a1e', w: 3, o: .85 }); }
        g.innerHTML = `<path d="M190 350 Q215 312 320 315 Q425 312 450 350Z" fill="#8f8a4c" stroke="${T}" stroke-width="3"/>` + s + `<path d="M212 ${y} Q320 ${y - 40} 428 ${y} Q320 ${y + 40} 212 ${y}Z" fill="${agua ? A : '#fff'}" fill-opacity="${agua ? .55 : .35}" stroke="${T}" stroke-width="3"/><ellipse cx="212" cy="${y}" rx="9" ry="12" fill="#a5623a" stroke="${T}" stroke-width="2"/><ellipse cx="428" cy="${y}" rx="9" ry="12" fill="#a5623a" stroke="${T}" stroke-width="2"/><ellipse cx="320" cy="315" rx="${Math.max(4, 90 * k)}" ry="${Math.max(3, 10 * k)}" fill="#ffd34d" opacity="${ok ? 1 : .55}"/>` + (ok ? `<path d="M320 238 Q352 276 340 300 Q336 316 320 316 Q302 316 299 298 Q297 280 312 268 Q318 258 320 238Z" fill="#e2701c" stroke="${B}" stroke-width="2"/><path d="M320 276 Q333 293 328 306 Q320 316 312 306 Q308 294 320 276Z" fill="#ffd34d"/>` : '') + tx(445, y + 7, agua ? 'water' : 'air', { a: 'start', i: 1 }) + tx(462, 346, 'dry moss', { a: 'start', i: 1 });
        e.querySelector('output').textContent = N(d, 2) + ' cm'; b.textContent = agua ? 'Take the water out' : 'Put the water in';
        e.querySelector('.conta').innerHTML = !agua ? 'Without water, the light does not come together. The moss only warms up like everything around it.' : ok ? '<span class="certo">Fire!</span> All the light that enters the lens falls on a single point.' : `The circle of light is ${N(k * 100)}% as wide as the lens. ${d < f ? 'Raise the lens.' : 'Lower the lens.'}`;
      }; r.oninput = faz; b.onclick = () => { agua = !agua; faz(); }; faz();
    },
    telegrafo(e) {
      e.innerHTML = `<h3>The island telegraph</h3><p>Write a message. The current moves the needle at the other end of the wire, letter by letter, five miles away.</p>${svg(330, 'Dial with the alphabet and a needle')}<div class="linha"><input type="text" maxlength="28" aria-label="Message" value="Is all well?"><button type="button" class="forte">Send</button></div><div class="conta" aria-live="polite">At the corral: <b></b></div><p class="nota">As on Cyrus Smith’s device, the dial has only letters. Punctuation gets lost along the way.</p>`;
      const AB = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', g = e.querySelector('svg'), t = e.querySelector('input'), b = e.querySelector('button'), s = e.querySelector('b'); let ang = 0, tique;
      let m = `<circle cx="320" cy="165" r="150" fill="#ecdcb2" stroke="${T}" stroke-width="5"/><circle cx="320" cy="165" r="106" fill="none" stroke="${T}" stroke-width="1.5"/>`;
      [...AB].forEach((l, i) => { const a = i / 26 * 2 * Math.PI; m += tx((320 + 128 * Math.sin(a)).toFixed(1), (173 - 128 * Math.cos(a)).toFixed(1), l, { z: 23, b: 1 }); });
      g.innerHTML = m + `<g class="ag" style="transform-origin:320px 165px;transition:transform .32s ease-in-out"><path d="M320 66 L330 165 L320 192 L310 165Z" fill="${B}" stroke="${T}" stroke-width="2"/></g><circle cx="320" cy="165" r="9" fill="${T}"/>` + ln(0, 300, 175, 226, { w: 2 }) + ln(465, 226, 640, 300, { w: 2 }) + `<circle class="p" r="8" cx="0" cy="300" fill="#f0a81e" stroke="${S}" opacity="0"/>`;
      const ag = g.querySelector('.ag'), p = g.querySelector('.p');
      b.onclick = () => {
        clearInterval(tique); const q = t.value.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toUpperCase().replace(/[^A-Z ]/g, '').replace(/ +/g, ' ').trim(); if (!q) { s.textContent = 'write a few letters'; return; }
        let i = 0; s.textContent = ''; b.disabled = true; p.setAttribute('opacity', 1);
        tique = setInterval(() => { if (i >= q.length) { clearInterval(tique); b.disabled = false; p.setAttribute('opacity', 0); return; } const c = q[i++]; s.textContent += c; p.setAttribute('cx', i % 2 ? 90 : 550); p.setAttribute('cy', 262); if (c !== ' ') { let a = AB.indexOf(c) / 26 * 360, d = ((a - ang) % 360 + 540) % 360 - 180; ang += d; ag.style.transform = `rotate(${ang}deg)`; } }, 430);
      }; t.onkeydown = v => { if (v.key === 'Enter' && !b.disabled) b.click(); };
    },
    agua(e) {
      e.innerHTML = `<h3>Water as fuel</h3><p>Cyrus Smith predicted that water, split into hydrogen and oxygen by electricity, would be the coal of the future. Turn on the current, collect the gases, and burn them.</p>${svg(330, 'Electrolysis of water with two tubes')}${faixa('Current: <output></output>', 0, 10, 1, 0)}<div class="linha"><button type="button" class="forte">Burn the gases</button></div><div class="conta" aria-live="polite"></div><p class="nota">Time runs fast: one second here is one minute. Gases at 0 °C and 1 atm, 2-volt battery. The gases store energy but do not create it: the flame always gives back less than the electricity put in.</p>`;
      const g = e.querySelector('svg'), r = e.querySelector('input'), b = e.querySelector('button'), c = e.querySelector('.conta'), o = e.querySelector('output'); let h = 0, en = 0, fogo = 0, ult = 0, dev = 0, bolha = 0; const MAX = 600;
      const des = () => {
        const a = +r.value, H = 190 * h / MAX, tubo = (x, q, n) => `<rect x="${x}" y="50" width="70" height="210" fill="${A}" fill-opacity=".5"/><rect x="${x}" y="50" width="70" height="${q}" fill="#fbf6e8"/><path d="M${x} 262 V60 Q${x} 46 ${x + 14} 46 H${x + 56} Q${x + 70} 46 ${x + 70} 60 V262" fill="none" stroke="${T}" stroke-width="3.5"/>` + tx(x + 35, 34, n, { b: 1, c: S }); let s = `<path d="M150 190 V310 H490 V190" fill="${A}" fill-opacity=".35" stroke="${T}" stroke-width="4"/>` + tubo(205, H, 'hydrogen') + tubo(365, H / 2, 'oxygen') + ln(240, 285, 240, 215, { w: 6, c: '#555' }) + ln(400, 285, 400, 215, { w: 6, c: '#555' });
        if (a && h < MAX) for (let i = 0; i < 4 + a; i++) { const u = (bolha * .5 + i * .37) % 1; s += `<circle cx="${228 + (i * 17) % 26}" cy="${230 - u * Math.max(0, 170 - H)}" r="3.5" fill="#fff" stroke="${T}" stroke-width=".8"/>`; if (i % 2) s += `<circle cx="${388 + (i * 17) % 26}" cy="${230 - u * Math.max(0, 170 - H / 2)}" r="3.5" fill="#fff" stroke="${T}" stroke-width=".8"/>`; }
        if (fogo > 0) s += `<path d="M320 ${95 - 60 * fogo} Q${345 + 12 * fogo} 120 336 150 Q320 172 304 150 Q292 120 320 ${95 - 60 * fogo}Z" fill="#e2701c" opacity="${fogo}"/>`;
        g.innerHTML = s; o.textContent = a + ' A'; b.disabled = h < 20;
        const sai = h / 22414 * 285.8; c.innerHTML = `Hydrogen: <b>${N(h)} mL</b> · oxygen: <b>${N(h / 2)} mL</b><br>Energy spent: ${N(en, 1)} kJ · stored in the gases: ${N(sai, 1)} kJ${dev ? `<br><span class="certo">Last flame: ${N(dev, 1)} kJ, and the water is back.</span>` : ''}`;
      };
      const roda = t => { const dt = Math.min(.1, (t - ult) / 1000 || 0); ult = t; if (e.isConnected && visto) { const a = +r.value; if (a && h < MAX) { h = Math.min(MAX, h + a * 6.965 * dt); en += a * 2 * 60 * dt / 1000; } bolha += dt; if (fogo > 0) fogo = Math.max(0, fogo - dt * .7); if (a || fogo > 0) des(); } requestAnimationFrame(roda); };
      let visto = true; if (window.IntersectionObserver) new IntersectionObserver(v => visto = v[0].isIntersecting).observe(e);
      b.onclick = () => { dev = h / 22414 * 285.8; h = 0; en = 0; fogo = 1; des(); }; r.oninput = des; des(); requestAnimationFrame(roda);
    }
  };
  document.querySelectorAll('.lab[data-lab]').forEach(e => labs[e.dataset.lab](e));
})();
