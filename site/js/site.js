// iPennedIt Publishing — small progressive enhancements. The site works without JavaScript.
(function () {
  document.documentElement.classList.add('js');

  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var list = document.getElementById('nav-list');
  if (toggle && list) {
    toggle.addEventListener('click', function () {
      var open = list.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Gentle reveal as sections scroll into view
  var items = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window) || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    items.forEach(function (el) { el.classList.add('in'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -10% 0px' });
  items.forEach(function (el) { io.observe(el); });
})();

// Mailing-list sign-up: submit in place, with a plain form post as the fallback.
(function () {
  var forms = document.querySelectorAll('form[data-signup]');
  var EMAIL_RE = /^[^\s@<>"',;]+@[^\s@<>"',;]+\.[a-z]{2,}$/i;
  forms.forEach(function (form) {
    form.elements.t.value = String(Date.now());
    form.elements.page.value = location.pathname;
    var status = form.querySelector('.form-status');
    var email = form.elements.email;
    var err = form.querySelector('.field-err');
    var btn = form.querySelector('button[type=submit]');

    function showErr(msg) {
      email.setAttribute('aria-invalid', 'true');
      err.textContent = msg; err.hidden = false; email.focus();
    }
    email.addEventListener('input', function () { email.removeAttribute('aria-invalid'); err.hidden = true; });

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      status.className = 'form-status'; status.textContent = '';
      var value = email.value.trim();
      if (!value) return showErr('Please enter your email address.');
      if (!EMAIL_RE.test(value)) return showErr('Please enter a valid email address.');
      var checked = form.querySelector('input[name=interest]:checked');
      var payload = {
        name: form.elements.name.value, email: value,
        interest: checked ? checked.value : 'reader',
        website: form.elements.website.value, t: Number(form.elements.t.value), page: form.elements.page.value
      };
      btn.disabled = true; btn.textContent = 'Joining…';
      fetch('/api/subscribe', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) })
        .then(function (r) { return r.json().catch(function () { return { ok: false }; }); })
        .then(function (res) {
          if (res && res.ok) {
            form.reset();
            form.elements.t.value = String(Date.now()); form.elements.page.value = location.pathname;
            status.className = 'form-status ok';
            status.textContent = "Thank you. You're on the list.";
          } else if (res && res.fields && res.fields.email) {
            showErr(res.fields.email === 'Required.' ? 'Please enter your email address.' : res.fields.email);
          } else {
            status.className = 'form-status err';
            status.textContent = (res && res.error) || 'Something went wrong. Please try again in a moment.';
          }
        })
        .catch(function () {
          status.className = 'form-status err';
          status.textContent = 'Something went wrong. Please check your connection and try again.';
        })
        .then(function () { btn.disabled = false; btn.textContent = 'Join the list'; });
    });
  });
})();

// Reading progress bar and share button (issue pages).
(function () {
  var bar = document.querySelector('.progress span');
  if (bar) {
    var update = function () {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.width = (h > 0 ? Math.min(100, (window.scrollY / h) * 100) : 0) + '%';
    };
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  }
  document.querySelectorAll('[data-share]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var url = location.origin + location.pathname + '#' + (btn.closest('article') || {}).id;
      var data = { title: btn.dataset.title, text: btn.dataset.text, url: url };
      if (navigator.share) { navigator.share(data).catch(function () {}); return; }
      var done = function () { var t = btn.textContent; btn.textContent = 'Link copied'; setTimeout(function () { btn.textContent = t; }, 2000); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, function () { prompt('Copy this link:', url); });
      else prompt('Copy this link:', url);
    });
  });
})();
