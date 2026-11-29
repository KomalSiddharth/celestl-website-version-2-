// Celestl: navigation, hero plan box, workflow demo, filters, form, scroll reveal.
(function () {
  // ---- SETTINGS -----------------------------------------------------------
  // Form backend: create a free access key at https://web3forms.com (2 minutes, uses komal@celestl.in)
  // and paste it below. Until then, the form opens the visitor's email app instead.
  var WEB3FORMS_KEY = '951cb7b5-3b0c-4ea6-9d99-b088cb1ad3b0';
  // -------------------------------------------------------------------------

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function track(name, params) { if (window.gtag) window.gtag('event', name, params || {}); }

  // Theme toggle (dark / light), remembered per visitor
  var root = document.documentElement;
  document.querySelectorAll('.theme-toggle').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      root.setAttribute('data-theme', t);
      try { localStorage.setItem('theme', t); } catch (e) {}
      if (window.Cal && window.Cal.ns && window.Cal.ns.celestl) window.Cal.ns.celestl('ui', { theme: t });
      track('theme_toggle', { theme: t });
    });
  });

  // Booking tabs: "Book a call" / "Send a brief"
  var tabCall = document.getElementById('tab-call'), tabBrief = document.getElementById('tab-brief');
  function showTab(which) {
    if (!tabCall) return;
    var brief = which === 'brief';
    tabCall.setAttribute('aria-selected', !brief); tabBrief.setAttribute('aria-selected', brief);
    document.getElementById('panel-call').hidden = brief; document.getElementById('panel-brief').hidden = !brief;
  }
  if (tabCall) {
    tabCall.addEventListener('click', function () { showTab('call'); });
    tabBrief.addEventListener('click', function () { showTab('brief'); track('brief_tab'); });
    if (location.hash === '#brief') showTab('brief');
    window.addEventListener('hashchange', function () { if (location.hash === '#brief') showTab('brief'); });
  }

  // Inline Cal.com calendar, loaded only when the booking section is near the screen
  var calEl = document.getElementById('cal-inline');
  function loadCal() {
    if (!calEl || calEl.dataset.loaded) return; calEl.dataset.loaded = '1';
    (function (C, A, L) { var p = function (a, ar) { a.q.push(ar); }; var d = C.document; C.Cal = C.Cal || function () { var cal = C.Cal; var ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement('script')).src = A; cal.loaded = true; } if (ar[0] === L) { var api = function () { p(api, arguments); }; var namespace = ar[1]; api.q = api.q || []; if (typeof namespace === 'string') { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ['initNamespace', namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, 'https://app.cal.com/embed/embed.js', 'init');
    var theme = root.getAttribute('data-theme') === 'light' ? 'light' : 'dark';
    Cal('init', 'celestl', { origin: 'https://cal.com' });
    Cal.ns.celestl('inline', { elementOrSelector: '#cal-inline', calLink: calEl.getAttribute('data-cal-link'), config: { layout: 'month_view', theme: theme } });
    Cal.ns.celestl('ui', { theme: theme, hideEventTypeDetails: false, layout: 'month_view', cssVarsPerTheme: { dark: { 'cal-brand': '#F5F5F4' }, light: { 'cal-brand': '#121214' } } });
    Cal.ns.celestl('on', { action: 'linkReady', callback: function () { var f = document.getElementById('cal-fallback'); if (f) f.style.display = 'none'; } });
    Cal.ns.celestl('on', { action: 'bookingSuccessful', callback: function () { track('book_call_success'); } });
  }
  if (calEl) {
    if ('IntersectionObserver' in window) {
      var cio = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { loadCal(); cio.disconnect(); } }, { rootMargin: '600px' });
      cio.observe(calEl);
    } else loadCal();
  }

  // Cookie consent banner (analytics loads only after "Accept")
  var bar = document.getElementById('cookie-bar'), consent = null;
  try { consent = localStorage.getItem('cookie_consent'); } catch (e) {}
  if (bar && !consent) bar.hidden = false;
  document.querySelectorAll('[data-consent]').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.getAttribute('data-consent');
      try { localStorage.setItem('cookie_consent', v); } catch (e) {}
      bar.hidden = true;
      if (v === 'yes' && window.celestlLoadAnalytics) window.celestlLoadAnalytics();
    });
  });
  document.querySelectorAll('[data-cookie-reset]').forEach(function (b) {
    b.addEventListener('click', function () { try { localStorage.removeItem('cookie_consent'); } catch (e) {} if (bar) bar.hidden = false; });
  });

  // Mobile menu
  var toggle = document.querySelector('.nav-toggle'), links = document.getElementById('nav-links');
  if (toggle && links) toggle.addEventListener('click', function () {
    var open = links.classList.toggle('open'); toggle.setAttribute('aria-expanded', open);
  });

  // Click tracking for anything with data-track
  document.addEventListener('click', function (e) {
    var el = e.target.closest('[data-track]'); if (el) track(el.getAttribute('data-track'), { link_url: el.href || '' });
  });

  // Hero "describe what you want to automate" box -> prefills the contact form
  var ask = document.getElementById('ask-form'), askInput = document.getElementById('ask-input');
  document.querySelectorAll('.chip[data-fill]').forEach(function (c) {
    c.addEventListener('click', function () { askInput.value = c.getAttribute('data-fill'); askInput.focus(); });
  });
  if (ask) ask.addEventListener('submit', function (e) {
    e.preventDefault();
    var txt = askInput.value.trim();
    var proj = document.getElementById('cf-project');
    if (proj && txt) proj.value = txt;
    track('hero_plan_submit');
    showTab('brief');
    document.getElementById('book').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    setTimeout(function () { var n = document.getElementById('cf-name'); if (n) n.focus({ preventScroll: true }); }, 600);
  });

  // Animated workflow card in the hero
  var steps = document.querySelectorAll('.flow-steps .step');
  if (steps.length) {
    var i = 0;
    var tick = function () {
      steps.forEach(function (s, k) { s.classList.toggle('done', k < i); s.classList.toggle('on', k === i); });
      i = (i + 1) % (steps.length + 2);
    };
    if (reduce) steps.forEach(function (s) { s.classList.add('done'); }); else { tick(); setInterval(tick, 1100); }
  }

  // Workflow library filters
  var filters = document.getElementById('wf-filters');
  if (filters) filters.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    filters.querySelectorAll('button').forEach(function (x) { x.classList.toggle('active', x === b); });
    var f = b.getAttribute('data-f');
    document.querySelectorAll('#wf-grid [data-cat]').forEach(function (c) { c.style.display = (f === 'all' || c.getAttribute('data-cat') === f) ? '' : 'none'; });
  });

  // Video embeds (Loom, YouTube, Google Drive, Vimeo)
  function toEmbed(u) {
    var m;
    if ((m = u.match(/loom\.com\/(?:share|embed)\/([\w-]+)/))) return 'https://www.loom.com/embed/' + m[1];
    if ((m = u.match(/youtu\.be\/([\w-]+)/)) || (m = u.match(/youtube\.com\/(?:watch\?v=|embed\/|shorts\/)([\w-]+)/))) return 'https://www.youtube.com/embed/' + m[1] + '?rel=0';
    if ((m = u.match(/drive\.google\.com\/file\/d\/([\w-]+)/))) return 'https://drive.google.com/file/d/' + m[1] + '/preview';
    if ((m = u.match(/vimeo\.com\/(\d+)/))) return 'https://player.vimeo.com/video/' + m[1];
    return null;
  }
  document.querySelectorAll('.demo-embed[data-video-url]').forEach(function (box) {
    var src = toEmbed(box.getAttribute('data-video-url') || '');
    if (!src) { box.remove(); return; }
    var f = document.createElement('iframe');
    f.src = src; f.title = 'Workflow demo video'; f.loading = 'lazy'; f.allow = 'autoplay; fullscreen; picture-in-picture'; f.allowFullscreen = true;
    f.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;border:0';
    box.appendChild(f);
  });

  // Contact form
  var form = document.getElementById('contact-form'), status = document.getElementById('form-status');
  if (form) form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    if (!form.checkValidity()) { form.reportValidity(); return; }
    var d = {}; new FormData(form).forEach(function (v, k) { d[k] = v; });
    if (d.botcheck) return;
    track('generate_lead', { budget: d.budget || '', timeline: d.timeline || '' });
    if (!WEB3FORMS_KEY) {
      var body = 'Name: ' + d.name + '\nEmail: ' + d.email + '\nCompany: ' + (d.company || '') + '\nBudget: ' + (d.budget || '') + '\nTimeline: ' + (d.timeline || '') + '\n\n' + d.project;
      window.location.href = 'mailto:komal@celestl.in?subject=' + encodeURIComponent('New project enquiry from ' + d.name) + '&body=' + encodeURIComponent(body);
      return;
    }
    var btn = form.querySelector('button[type=submit]'); btn.disabled = true; btn.textContent = 'Sending…';
    d.access_key = WEB3FORMS_KEY; d.subject = 'New Celestl enquiry from ' + d.name; d.from_name = 'Celestl website';
    fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(d) })
      .then(function (r) { return r.json(); })
      .then(function (r) {
        if (r.success) { form.reset(); status.style.color = ''; status.textContent = 'Thanks! Komal will reply within 24 hours. Want to talk sooner? Pick a time in the Book a call tab.'; }
        else throw new Error();
      })
      .catch(function () { status.style.color = '#F0965A'; status.textContent = 'Something went wrong. Please email komal@celestl.in directly.'; })
      .finally(function () { btn.disabled = false; btn.textContent = 'Send project details'; });
  });

  // Scroll reveal
  if (!reduce && 'IntersectionObserver' in window) {
    var items = document.querySelectorAll('.sec .sec-head, .sec .grid > *, .scenes > *, .scenes-cta, .process > *, .feed, .flow, .founder > *, .faq, .cta-band, .problem-list');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    items.forEach(function (el) { if (el.getBoundingClientRect().top > window.innerHeight * 0.9) { el.classList.add('reveal'); io.observe(el); } });
  }
})();
