const menu = document.querySelector('.menu');
const nav = document.querySelector('#nav');
const compact = matchMedia('(max-width: 760px)');

function showNavigation(open) {
  menu.hidden = !compact.matches;
  menu.setAttribute('aria-expanded', String(open));
  nav.hidden = compact.matches && !open;
}

showNavigation(false);
compact.addEventListener('change', () => showNavigation(false));
menu.addEventListener('click', () => showNavigation(nav.hidden));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && compact.matches && !nav.hidden) {
    showNavigation(false);
    menu.focus();
  }
});

document.querySelectorAll('[data-carousel]').forEach(carousel => {
  const slides = carousel.querySelectorAll('figure');
  if (slides.length < 2) return;
  const controls = carousel.querySelector('.controls');
  controls.hidden = false;
  let current = 0;
  controls.querySelectorAll('button').forEach((button, index) => {
    button.addEventListener('click', () => {
      slides[current].hidden = true;
      current = (current + (index ? 1 : -1) + slides.length) % slides.length;
      slides[current].hidden = false;
    });
  });
});
