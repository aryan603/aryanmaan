// Splash: letter-by-letter name, once per session
(function () {
  const s = document.getElementById('splash');
  if (!s) return;
  let seen = false;
  try { seen = sessionStorage.getItem('splash') === '1'; } catch (e) {}
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (seen || reduce) { s.classList.add('done'); return; }
  const nm = document.getElementById('splashName');
  if (nm) {
    const txt = nm.textContent; nm.textContent = '';
    [...txt].forEach((ch, i) => {
      const sp = document.createElement('span');
      sp.textContent = ch === ' ' ? ' ' : ch;
      sp.style.animationDelay = (i * 0.04) + 's';
      nm.appendChild(sp);
    });
  }
  setTimeout(() => s.classList.add('done'), 1700);
  try { sessionStorage.setItem('splash', '1'); } catch (e) {}
})();

// Top bar turns solid after the hero
const bar = document.getElementById('topbar');
const hero = document.querySelector('.hero, .cs-top');
function onScroll() {
  if (!bar) return;
  const h = hero ? hero.offsetHeight - 80 : 40;
  bar.classList.toggle('solid', scrollY > h);
}
addEventListener('scroll', onScroll, { passive: true }); onScroll();

// Rotating hero word
const rot = document.getElementById('rot');
if (rot && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const words = ['drop off', 'give up', 'churn', 'bounce', 'drop off'];
  let i = 0;
  setInterval(() => { i = (i + 1) % words.length; rot.textContent = words[i]; }, 2200);
}

// Googly eyes follow the cursor
const eyes = [...document.querySelectorAll('.eyes')];
addEventListener('pointermove', (e) => {
  eyes.forEach(g => {
    const r = g.getBoundingClientRect();
    const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
    const d = Math.hypot(dx, dy) || 1, m = 3.5;
    g.style.setProperty('--ex', (dx / d * m).toFixed(1) + 'px');
    g.style.setProperty('--ey', (dy / d * m).toFixed(1) + 'px');
  });
}, { passive: true });

// Reveal on scroll
const io = new IntersectionObserver((es) => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// Case-study table of contents highlight
const tocLinks = [...document.querySelectorAll('.toc a')];
if (tocLinks.length) {
  const secs = tocLinks.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const so = new IntersectionObserver((es) => es.forEach(e => {
    if (e.isIntersecting) tocLinks.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
  }), { rootMargin: '-30% 0px -60% 0px' });
  secs.forEach(s => so.observe(s));
}

// Year
document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
