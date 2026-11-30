// Mobile menu
const toggle = document.querySelector('.nav-toggle');
const nav = document.querySelector('.nav');
if (toggle && nav) {
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
  });
}

// Profit Pig photo viewer
const box = document.querySelector('.lightbox');
if (box) {
  const img = box.querySelector('img');
  const cap = box.querySelector('p');
  const close = () => { box.classList.remove('open'); img.src = ''; };
  document.querySelectorAll('.gallery a').forEach(a => {
    a.addEventListener('click', e => {
      e.preventDefault();
      img.src = a.href;
      img.alt = a.dataset.caption || '';
      cap.textContent = a.dataset.caption || '';
      box.classList.add('open');
      box.querySelector('button').focus();
    });
  });
  box.addEventListener('click', e => { if (e.target === box || e.target.tagName === 'BUTTON') close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
}

// Contact form: sends through Formspree to joyelle@profithubfargo.com.
// Until the Formspree form ID is filled in, it opens an email instead so no message is lost.
const form = document.querySelector('#contact-form');
if (form) {
  const status = form.querySelector('.form-status');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const data = new FormData(form);
    if (data.get('_gotcha')) return;
    const notSetUp = form.action.includes('YOUR_FORM_ID');
    if (notSetUp) {
      const body = `Name: ${data.get('name')}\nEmail: ${data.get('email')}\nPhone: ${data.get('phone') || ''}\nInterested in: ${data.get('service')}\n\n${data.get('message')}`;
      window.location.href = `mailto:joyelle@profithubfargo.com?subject=${encodeURIComponent('Website inquiry from ' + data.get('name'))}&body=${encodeURIComponent(body)}`;
      return;
    }
    const btn = form.querySelector('button[type="submit"]');
    btn.disabled = true; btn.textContent = 'Sending…';
    try {
      const res = await fetch(form.action, { method: 'POST', body: data, headers: { Accept: 'application/json' } });
      if (!res.ok) throw new Error();
      form.reset();
      status.className = 'form-status ok';
      status.textContent = 'Thank you! Your message is on its way. We\'ll get back to you soon.';
    } catch {
      status.className = 'form-status err';
      status.textContent = 'Sorry, something went wrong. Please call 701-639-2505 or email joyelle@profithubfargo.com.';
    }
    btn.disabled = false; btn.textContent = 'Send Message';
  });
}

document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });
