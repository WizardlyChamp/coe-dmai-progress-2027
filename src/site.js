const root = document.documentElement;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
if ('IntersectionObserver' in window && !reduce) root.classList.add('js');

/* counters: animate the digits inside a value like ₹5.18L, 1.5M+, 10,000+ */
const runCount = el => {
  const raw = el.dataset.v; const m = raw.match(/[\d,.]+/);
  if (!m || reduce) return;
  const str = m[0], target = parseFloat(str.replace(/,/g, ''));
  if (!isFinite(target) || target === 0) return;
  const dec = (str.split('.')[1] || '').length, comma = str.includes(',');
  const pre = raw.slice(0, m.index), post = raw.slice(m.index + str.length);
  const t0 = performance.now(), dur = 1400;
  const step = now => {
    const p = Math.min(1, (now - t0) / dur), e = 1 - (1 - p) ** 3;
    let v = (target * e).toFixed(dec);
    if (comma) v = Number(v).toLocaleString('en-US', {minimumFractionDigits: dec, maximumFractionDigits: dec});
    el.textContent = pre + v + post;
    if (p < 1) requestAnimationFrame(step); else el.textContent = raw;
  };
  requestAnimationFrame(step);
};

if (root.classList.contains('js')) {
  const io = new IntersectionObserver(es => {
    for (const e of es) if (e.isIntersecting) {
      e.target.classList.add('in');
      e.target.querySelectorAll('.cnt').forEach(runCount);
      io.unobserve(e.target);
    }
  }, {threshold: 0, rootMargin: '0px 0px -4% 0px'});
  document.querySelectorAll('.sh').forEach(h => h.querySelectorAll('.w>span').forEach((s, i) => s.style.setProperty('--i', i)));
  document.querySelectorAll('.rv,.sbar i,.sh').forEach(el => io.observe(el));
  /* counters outside a reveal block */
  const cio = new IntersectionObserver(es => { for (const e of es) if (e.isIntersecting) { if (!e.target.closest('.rv')) runCount(e.target); cio.unobserve(e.target); } }, {threshold: .6});
  document.querySelectorAll('.cnt').forEach(el => cio.observe(el));
}

/* nav: progress bar, active link, parallax, timeline + six-step fill */
const prog = document.getElementById('prog');
const links = [...document.querySelectorAll('.links a')];
const secs = links.map(a => document.querySelector(a.getAttribute('href')));
const par = [...document.querySelectorAll('[data-par]')];
const tl = document.getElementById('tl'), tlf = document.getElementById('tlfill');
const six = document.getElementById('six'), sixf = document.getElementById('sixf'), s6 = six ? [...six.querySelectorAll('.s6')] : [];
const dots = [...document.querySelectorAll('.dots a')];
const dsecs = dots.map(a => document.querySelector(a.getAttribute('href')));
const gate = document.getElementById('gate'), wide = matchMedia('(min-width: 901px)');
if (gate) {
  if (reduce) gate.style.cssText = '--gd:1;--go:1;--gp:1';
  const gio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting && !wide.matches) { gate.classList.add('open'); gate.querySelectorAll('.cnt').forEach(runCount); } }), {threshold: .25});
  gio.observe(gate);
  let gc = false;
  addEventListener('scroll', () => { if (!gc && wide.matches && gate.style.getPropertyValue('--gp') > .05) { gc = true; gate.querySelectorAll('.cnt').forEach(runCount); } }, {passive: true});
}
let active = null, dact = null, ticking = false;
const navEl = document.getElementById('nav'), heroEl = document.getElementById('top');
const frame = () => {
  ticking = false;
  navEl.classList.toggle('show', heroEl.getBoundingClientRect().bottom < 80);
  const h = innerHeight, y = scrollY, max = document.body.scrollHeight - h;
  prog.style.width = (max > 0 ? y / max * 100 : 0) + '%';
  let cur = null;
  secs.forEach((s, i) => { if (s && s.getBoundingClientRect().top < h * .35) cur = links[i]; });
  if (cur !== active) {
    if (active) active.classList.remove('on');
    if (cur) { cur.classList.add('on'); const box = cur.parentElement; box.scrollTo({left: cur.offsetLeft - box.clientWidth / 2 + cur.offsetWidth / 2, behavior: 'auto'}); }
    active = cur;
  }
  let dc = dots[0];
  dsecs.forEach((s, i) => { if (s && s.getBoundingClientRect().top < h * .5) dc = dots[i]; });
  if (y >= max - 4) dc = dots[dots.length - 1];
  if (dc !== dact) { if (dact) { dact.classList.remove('on'); dact.removeAttribute('aria-current'); } dc.classList.add('on'); dc.setAttribute('aria-current', 'true'); dact = dc; }
  if (reduce) return;
  for (const el of par) {
    const r = el.getBoundingClientRect();
    if (r.bottom < 0 || r.top > h) continue;
    const k = parseFloat(el.dataset.par), c = (r.top + r.height / 2 - h / 2);
    const t = el.querySelector('img') || el;
    t.style.transform = `translateY(${(-c * k).toFixed(1)}px)`;
  }
  if (gate && wide.matches) {
    const r = gate.getBoundingClientRect(), p = Math.max(0, Math.min(1, -r.top / (r.height - h)));
    const cl = v => Math.max(0, Math.min(1, v)), ez = v => 1 - (1 - v) ** 3;
    const q = cl(p / .36); gate.style.setProperty('--gd', (q < .5 ? 4 * q ** 3 : 1 - (-2 * q + 2) ** 3 / 2).toFixed(4));
    gate.style.setProperty('--go', cl((p - .1) / .16).toFixed(4));
    gate.style.setProperty('--gp', cl((p - .18) / .6).toFixed(4));
  }
  if (tl) { const r = tl.getBoundingClientRect(); tlf.style.height = Math.max(0, Math.min(1, (h * .6 - r.top) / r.height)) * 100 + '%'; }
  if (six) {
    const r = six.getBoundingClientRect(), p = Math.max(0, Math.min(1, (h * .75 - r.top) / (h * .45)));
    sixf.style.width = p * 100 + '%';
    s6.forEach((s, i) => s.classList.toggle('on', p >= i / 5 - .001));
  }
};
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, {passive: true});
addEventListener('resize', frame);
frame();

if (document.getElementById('gal')) {
/* gallery buttons and arrow keys */
const gal = document.getElementById('gal');
const slide = d => { const f = gal.querySelector('figure'); gal.scrollBy({left: d * (f.offsetWidth + 16), behavior: reduce ? 'auto' : 'smooth'}); };
document.getElementById('gp').addEventListener('click', () => slide(-1));
document.getElementById('gn').addEventListener('click', () => slide(1));
gal.tabIndex = 0;
gal.addEventListener('keydown', e => { if (e.key === 'ArrowRight') { e.preventDefault(); slide(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); slide(-1); } });

}
if (document.getElementById('sreset')) {
/* MoU health score builder */
const mi = [...document.querySelectorAll('.mi')], gf = document.getElementById('gf'), sv = document.getElementById('sv'), sl = document.getElementById('sl');
const score = () => {
  const s = Math.min(100, mi.filter(b => b.getAttribute('aria-pressed') === 'true').reduce((a, b) => a + Number(b.dataset.p), 0));
  sv.textContent = s; gf.style.strokeDasharray = s + ' 100';
  sl.textContent = s === 0 ? 'Pick an activity' : s >= 60 ? 'Active' : s >= 25 ? 'Delivering' : 'Activity agreed';
};
mi.forEach(b => b.addEventListener('click', () => { b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); score(); }));
document.getElementById('sreset').addEventListener('click', () => { mi.forEach(b => b.setAttribute('aria-pressed', 'false')); score(); });
/* start with a realistic example so the gauge is not empty */
[0, 1, 3, 4].forEach(i => mi[i] && mi[i].setAttribute('aria-pressed', 'true'));
score();

}
/* hero slideshow + rotating word */
{
  const sl = [...document.querySelectorAll('.hsl')], hn = document.getElementById('hn'), hcap = document.getElementById('hcap'), hbar = document.getElementById('hbar');
  const rw = [...document.querySelectorAll('.rot span')];
  let k = 0, r = 0;
  const DUR = 5500;
  const barRun = () => { if (!hbar || reduce) return; hbar.style.transition = 'none'; hbar.style.width = '0'; hbar.offsetWidth; hbar.style.transition = `width ${DUR}ms linear`; hbar.style.width = '100%'; };
  const show = i => {
    sl[k].classList.remove('on'); k = (i + sl.length) % sl.length; sl[k].classList.add('on');
    hn.textContent = String(k + 1).padStart(2, '0'); hcap.textContent = sl[k].dataset.cap; barRun();
  };
  if (!reduce && sl.length > 1) {
    barRun();
    setInterval(() => { if (!document.hidden) show(k + 1); }, DUR);
    setInterval(() => { if (document.hidden) return; const o = rw[r]; o.classList.remove('on'); o.classList.add('out'); setTimeout(() => o.classList.remove('out'), 700); r = (r + 1) % rw.length; rw[r].classList.add('on'); }, 2200);
  }
}

/* presenting: arrow keys / page keys move section by section */
{
  const stops = [...document.querySelectorAll('header.hero,section.gate,section.band,footer.foot')];
  const go = dir => {
    const h = innerHeight, y = scrollY;
    const navH = document.documentElement.classList.contains('pres') ? 0 : 67 * (parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--uz')) || 1);
    const tops = stops.map(s => s.getBoundingClientRect().top + y - (s.matches('header') ? 0 : navH));
    let cur = 0; tops.forEach((t, i) => { if (t <= y + 4) cur = i; });
    const s = stops[cur], bottom = s.getBoundingClientRect().bottom;
    if (dir > 0) {
      if (bottom > h + 8) { scrollBy({top: Math.min(h * .85, bottom - h), behavior: reduce ? 'auto' : 'smooth'}); return; }
      if (cur + 1 < stops.length) scrollTo({top: tops[cur + 1], behavior: reduce ? 'auto' : 'smooth'});
    } else {
      if (y - tops[cur] > 8) { scrollTo({top: Math.max(tops[cur], y - h * .85), behavior: reduce ? 'auto' : 'smooth'}); return; }
      if (cur > 0) scrollTo({top: tops[cur - 1], behavior: reduce ? 'auto' : 'smooth'});
    }
  };
  addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    const t = e.target; if (t.closest && t.closest('input,textarea,select,[contenteditable],#gal')) return;
    if (['ArrowDown', 'PageDown'].includes(e.key) || (e.key === ' ' && !e.shiftKey)) { e.preventDefault(); go(1); }
    else if (['ArrowUp', 'PageUp'].includes(e.key) || (e.key === ' ' && e.shiftKey)) { e.preventDefault(); go(-1); }
  });
}

/* fit PDF slides to the screen */
{
  const fit = () => { const uz = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--uz')) || 1; const pres = document.documentElement.classList.contains('pres'); const w = document.documentElement.clientWidth - (pres ? 16 : 2 * Math.max(10, innerWidth * .025) + (innerWidth > 900 ? 64 * uz : 0)); const z = Math.min(w / 960, (innerHeight - (pres ? 16 : 67 * uz + 24)) / 476); document.documentElement.style.setProperty('--z', Math.max(.3, z).toFixed(4)); };
  fit(); addEventListener('resize', fit);
  /* presenting: full screen, no menu, each page fills the screen */
  const pb = document.getElementById('presbtn');
  const toggle = () => { if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen && document.documentElement.requestFullscreen(); };
  if (pb) pb.addEventListener('click', toggle);
  addEventListener('keydown', e => { if ((e.key === 'f' || e.key === 'F') && !e.metaKey && !e.ctrlKey && !e.altKey) { const t = e.target; if (t.closest && t.closest('input,textarea,[contenteditable]')) return; toggle(); } });
  document.addEventListener('fullscreenchange', () => {
    const cur = [...document.querySelectorAll('header.hero,section.gate,section.band')].reduce((a, s) => s.getBoundingClientRect().top < innerHeight * .4 ? s : a, null);
    document.documentElement.classList.toggle('pres', !!document.fullscreenElement); if (pb) pb.textContent = document.fullscreenElement ? 'Exit full screen' : 'Present';
    fit(); requestAnimationFrame(() => cur && cur.scrollIntoView({behavior: 'instant'}));
  });
}
