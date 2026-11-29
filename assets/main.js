// Nav border on scroll
const nav = document.querySelector('.nav');
addEventListener('scroll', () => nav && nav.classList.toggle('scrolled', scrollY > 10), { passive: true });

// Rotating hero word
const rot = document.querySelector('.rotator');
if (rot) {
  const words = JSON.parse(rot.dataset.words);
  let i = 0;
  setInterval(() => {
    i = (i + 1) % words.length;
    rot.innerHTML = '<span>' + words[i] + '</span>';
  }, 2200);
}

// Reveal on scroll
const io = new IntersectionObserver((es) => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// Year
document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
