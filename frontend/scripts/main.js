const params = new URLSearchParams(location.search);
document.documentElement.classList.add('js-enabled');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const isStatic = () => params.has('static') || reduced.matches;
document.documentElement.classList.toggle('static', isStatic());

// Dialogs use native focus trapping and Escape behavior. No information is persisted.
let returnFocus = null;
function openDialog(dialog) {
  if (!dialog || dialog.open) return;
  returnFocus = document.activeElement;
  dialog.showModal();
  document.body.style.overflow = 'hidden';
}
function closeDialog(dialog) { dialog.close(); }
document.querySelectorAll('dialog').forEach(dialog => {
  dialog.querySelectorAll('[data-close]').forEach(button => button.addEventListener('click', () => closeDialog(dialog)));
  dialog.addEventListener('close', () => {
    document.body.style.overflow = '';
    returnFocus?.focus();
    if (dialog.id === 'inquiry-dialog') resetForm();
  });
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const r = dialog.getBoundingClientRect();
    if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) closeDialog(dialog);
  });
});
const menu = document.querySelector('#menu-dialog');
document.querySelectorAll('[data-menu]').forEach(button => button.addEventListener('click', () => openDialog(menu)));
menu?.querySelectorAll('a').forEach(link => link.addEventListener('click', () => closeDialog(menu)));

const inquiry = document.querySelector('#inquiry-dialog');
const form = document.querySelector('#inquiry-form');
const steps = [...form.querySelectorAll('[data-step]')];
const next = document.querySelector('#form-next');
const back = document.querySelector('#form-back');
const status = document.querySelector('#form-status');
let step = 0;
function updateStep(focus = true) {
  steps.forEach((panel, index) => { panel.hidden = index !== step; });
  back.hidden = step === 0;
  next.hidden = false;
  next.textContent = step === 2 ? 'Complete demonstration' : 'Next';
  document.querySelector('#step-count').textContent = `0${step + 1} / 03`;
  status.textContent = '';
  if (step === 2) {
    const property = form.elements.property.selectedOptions[0].textContent;
    document.querySelector('#inquiry-review').textContent = `${form.elements.name.value.trim()}, you are exploring ${property.toLowerCase()}. Your preferred contact method is ${form.elements.method.value}.`;
  }
  if (focus) steps[step].querySelector('h2').focus();
}
function updateContact() {
  const phone = form.elements.method.value === 'phone';
  const input = form.elements.contact;
  input.type = phone ? 'tel' : 'email';
  input.autocomplete = 'off';
  input.value = phone ? '+1 202 555 0100' : 'visitor@example.invalid';
  input.inputMode = phone ? 'tel' : 'email';
  document.querySelector('#contact-label').textContent = phone ? 'Phone number' : 'Email address';
  input.setCustomValidity('');
}
function resetForm() { form.reset(); document.querySelector('#inquiry-review').textContent = ''; step = 0; updateContact(); updateStep(false); }
form.elements.method.addEventListener('change', updateContact);
form.elements.contact.addEventListener('input', () => form.elements.contact.setCustomValidity(''));
form.elements.name.addEventListener('input', () => form.elements.name.setCustomValidity(''));
document.querySelectorAll('[data-inquiry]').forEach(link => link.addEventListener('click', event => {
  event.preventDefault(); resetForm();
  if (link.dataset.property) form.elements.property.value = link.dataset.property;
  openDialog(inquiry); steps[0].querySelector('h2').focus();
}));
back.addEventListener('click', () => { step = Math.max(0, step - 1); updateStep(); });
form.addEventListener('submit', event => {
  event.preventDefault();
  if (step === 1) {
    form.elements.name.setCustomValidity(form.elements.name.value.trim().length < 2 ? 'Please enter a name of at least two characters.' : '');
    const input = form.elements.contact;
    input.setCustomValidity('');
    if (form.elements.method.value === 'phone' && !/^[+()\d\s.-]{7,25}$/.test(input.value.trim())) input.setCustomValidity('Please enter a valid phone number.');
  }
  const invalid = [...steps[step].querySelectorAll('input,select,textarea')].find(input => !input.checkValidity());
  if (invalid) { invalid.reportValidity(); return; }
  if (step < 2) { step++; updateStep(); return; }
  steps.forEach(panel => { panel.hidden = true; });
  status.textContent = 'Demonstration complete. Nothing was sent, saved or booked. Your form details have been cleared.';
  status.tabIndex = -1;
  status.focus();
  form.reset(); document.querySelector('#inquiry-review').textContent = ''; next.hidden = true; back.hidden = true;
});

// Gallery only contains documented views of the current illustrative property.
const galleryItems = [...document.querySelectorAll('[data-gallery]')];
const gallery = document.querySelector('#gallery-dialog');
let galleryIndex = 0;
function renderGallery() {
  const item = galleryItems[galleryIndex];
  const img = document.querySelector('#gallery-image');
  img.src = item.dataset.src;
  img.alt = item.querySelector('img').alt;
  document.querySelector('#gallery-caption').textContent = item.dataset.caption;
  document.querySelector('#gallery-prev').hidden = galleryItems.length < 2;
  document.querySelector('#gallery-next').hidden = galleryItems.length < 2;
}
galleryItems.forEach((item, index) => item.addEventListener('click', () => { galleryIndex = index; renderGallery(); openDialog(gallery); }));
function moveGallery(delta) { if (!galleryItems.length) return; galleryIndex = (galleryIndex + delta + galleryItems.length) % galleryItems.length; renderGallery(); }
document.querySelector('#gallery-prev').addEventListener('click', () => moveGallery(-1));
document.querySelector('#gallery-next').addEventListener('click', () => moveGallery(1));
gallery.addEventListener('keydown', event => { if (event.key === 'ArrowLeft') moveGallery(-1); if (event.key === 'ArrowRight') moveGallery(1); });

// Content is visible by default. Only below-the-fold elements receive entrance effects.
let observer;
function setupReveals() {
  observer?.disconnect();
  document.querySelectorAll('.pending').forEach(el => el.classList.remove('pending'));
  document.documentElement.classList.toggle('motion-ready', !isStatic());
  if (isStatic() || !('IntersectionObserver' in window)) return;
  observer = new IntersectionObserver(entries => entries.forEach(entry => {
    if (entry.isIntersecting) { entry.target.classList.remove('pending'); observer.unobserve(entry.target); }
  }), { rootMargin: '0px 0px 40px 0px', threshold: 0.05 });
  document.querySelectorAll('.reveal').forEach(el => {
    if (el.getBoundingClientRect().top > innerHeight) { el.classList.add('pending'); observer.observe(el); }
  });
}
setupReveals();

const clamp = value => Math.max(0, Math.min(1, value));
const statement = document.querySelector('.statement');
const expansion = document.querySelector('.statement-expansion');
const living = document.querySelector('.living');
const livingImage = document.querySelector('.living-image img');
const clock = document.querySelector('.living-clock');
const note = document.querySelector('#living-note');
const timeButtons = [...document.querySelectorAll('[data-time]')];
const times = ['06:00', '09:00', '14:00', '18:00', '22:00'];
const notes = ['Notice how the light meets the spaces you use first.', 'Make room for the simple rituals that make a place your own.', 'Find a corner to pause, read or simply do nothing.', 'Think about where you gather, and how the rooms connect.', 'A home should feel like somewhere you can return to yourself.'];
let activeTime = -1, manualTime = false;
function setTime(index) {
  if (!living || index === activeTime) return;
  activeTime = index;
  clock.textContent = times[index]; note.textContent = notes[index];
  timeButtons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === index)));
  // Coherent apartment stills, with editorial times explicitly labeled as imagined.
  const stems = ['skyline', 'skyline-kitchen', 'skyline', 'skyline-kitchen', 'skyline-bath'];
  const stem = stems[index];
  const mobileSource = livingImage.parentElement.querySelector('source');
  if (mobileSource) mobileSource.srcset = `assets/images/${stem}-mobile.webp`;
  livingImage.srcset = `assets/images/${stem}-640.webp 640w, assets/images/${stem}-1200.webp 1200w, assets/images/${stem}-1920.webp 1920w`;
  livingImage.src = `assets/images/${stem}-1200.webp`;
  livingImage.alt = `Illustrative apartment ${index === 4 ? 'bathroom' : index % 2 ? 'kitchen' : 'living room'} from the same documented photographic collection`;
  livingImage.style.objectPosition = `${40 + index * 5}% 50%`;
}
timeButtons.forEach((button, index) => button.addEventListener('click', () => { manualTime = true; setTime(index); schedule(); }));
setTime(0);
const sections = [...document.querySelectorAll('[data-chapter]')];
const progress = document.querySelector('.progress');
let bounds = [], statementBounds, livingBounds;
function measure() {
  const y = scrollY;
  bounds = sections.map(el => ({ el, top: el.getBoundingClientRect().top + y, height: el.offsetHeight }));
  statementBounds = bounds.find(b => b.el === statement);
  livingBounds = bounds.find(b => b.el === living);
}
let debug;
if (['localhost','127.0.0.1'].includes(location.hostname) && params.has('debug')) { debug = document.createElement('pre'); debug.className = 'debug-panel'; debug.setAttribute('aria-hidden', 'true'); document.body.append(debug); }
let scheduled = false;
function schedule() { if (!scheduled) { scheduled = true; requestAnimationFrame(render); } }
function render() {
  scheduled = false;
  const y = scrollY, vh = innerHeight;
  const current = bounds.filter(b => b.top <= y + vh * .35).at(-1);
  progress.textContent = current?.el.dataset.chapter || 'Discover';
  progress.classList.toggle('visible', y > vh * .7 && y < document.documentElement.scrollHeight - vh * 1.5);
  const sp = statementBounds ? clamp((y - statementBounds.top) / Math.max(1, statementBounds.height - vh)) : 0;
  const lp = livingBounds ? clamp((y - livingBounds.top) / Math.max(1, livingBounds.height - vh)) : 0;
  if (!isStatic()) {
    if (expansion && statementBounds && y + vh > statementBounds.top && y < statementBounds.top + statementBounds.height) {
      const p = clamp((sp - .15) / .65);
      expansion.style.opacity = String(clamp(p * 5));
      expansion.style.clipPath = `inset(${(1-p)*44}% ${(1-p)*43}% round ${(1-p)*60}px)`;
    }
    if (livingBounds && y + vh > livingBounds.top && y < livingBounds.top + livingBounds.height) {
      if (!manualTime) setTime(Math.min(4, Math.floor(lp * 5)));
      livingImage.style.transform = `scale(${1.12 - lp * .06}) translateY(${(lp-.5)*2}%)`;
    }
  }
  if (debug) debug.textContent = `Section: ${current?.el.dataset.chapter || 'Hero'}\nScroll: ${Math.round(y)}px\nStatement: ${sp.toFixed(3)}\nLiving: ${lp.toFixed(3)} / still ${activeTime + 1}\nMode: ${isStatic() ? 'static' : 'motion'}\nImages: ${[...document.images].filter(i => i.complete && i.naturalWidth).length}/${document.images.length}\nPending rAF: 0`;
}
addEventListener('scroll', () => { manualTime = false; schedule(); }, { passive:true });
addEventListener('resize', () => { measure(); schedule(); }, { passive:true });
addEventListener('load', () => { measure(); schedule(); });
reduced.addEventListener('change', () => { document.documentElement.classList.toggle('static', isStatic()); setupReveals(); measure(); schedule(); });
document.fonts.ready.then(() => { measure(); schedule(); });
document.querySelectorAll('img').forEach(img => {
  const fail = () => { img.classList.add('image-unavailable'); img.alt = `Photograph unavailable — ${img.alt}`; };
  img.addEventListener('error', fail, {once:true});
  if (img.complete && !img.naturalWidth && img.getAttribute('src')) fail();
});
measure(); schedule();
