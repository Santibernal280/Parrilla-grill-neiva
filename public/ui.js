const toggle = document.querySelector('.toggle');
const nav = document.querySelector('nav');
function setMenu(open) {
  nav.classList.toggle('open', open);
  toggle.setAttribute('aria-expanded', String(open));
  toggle.setAttribute('aria-label', open ? 'Cerrar navegación' : 'Abrir navegación');
}
toggle.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
nav.addEventListener('click', () => setMenu(false));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && nav.classList.contains('open')) {
    setMenu(false);
    toggle.focus();
  }
});
const dialog = document.querySelector('dialog');
document.querySelectorAll('.photo').forEach(link => link.addEventListener('click', event => {
  if (!dialog.showModal) return;
  event.preventDefault();
  const photo = dialog.querySelector('img');
  photo.src = link.href;
  photo.alt = link.querySelector('img').alt;
  dialog.showModal();
}));
dialog.querySelector('button').addEventListener('click', () => dialog.close());
document.querySelector('#year').textContent = new Date().getFullYear();
