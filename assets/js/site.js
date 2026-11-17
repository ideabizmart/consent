/* Product page behaviour. Plain JS, no dependencies (the host CSP allows scripts from
   'self' only, and no inline scripts).

   Edit CONFIG to change links without touching the HTML. */
(function () {
  'use strict';

  var CONFIG = {
    // Where the demo journeys live. Blank = this site's own origin (consent.ideamart.io).
    demoBase: '',
    // Consent portal (manager sign-in).
    portalUrl: '/manage',
    // IdeaBiz account sign-up. Confirm the exact sign-up URL with the IdeaBiz team.
    signupUrl: 'https://ideabiz.lk/',
    // A ready MSISDN Detect demo link (/web/v1/authorize?client_id=…&ref=…). Blank = "Ask for access".
    msisdnDemoUrl: '',
    // Contact form. Blank endpoint = open the visitor's mail app with the message filled in.
    // To send directly, set a same-origin endpoint that accepts JSON
    // {name,email,company,phone,product,topic,message,website} and answers {ok,message}.
    contactEndpoint: '',
    contactEmail: 'support@ideabiz.lk'
  };

  var FALLBACK_ORIGIN = 'https://consent.ideamart.io';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  function origin() {
    if (CONFIG.demoBase) return CONFIG.demoBase.replace(/\/+$/, '');
    return /^https?:$/.test(location.protocol) ? location.origin : FALLBACK_ORIGIN;
  }

  function demoUrl(slug, query) {
    return origin() + '/v2/offer/' + encodeURIComponent(slug) + (query ? '?' + query : '');
  }

  // ── Configured links ───────────────────────────────────────────────
  function applyConfig() {
    $all('[data-cfg-href]').forEach(function (a) {
      var v = CONFIG[a.getAttribute('data-cfg-href')];
      if (v) {
        a.setAttribute('href', v);
        if (a.getAttribute('data-cfg-href') === 'msisdnDemoUrl') {
          a.textContent = 'Open ↗';
          a.setAttribute('target', '_blank');
          a.setAttribute('rel', 'noopener');
        }
      } else if (a.hasAttribute('data-cfg-fallback')) {
        a.setAttribute('href', a.getAttribute('data-cfg-fallback'));
      }
    });
    $all('[data-cfg-mail]').forEach(function (a) {
      var v = CONFIG[a.getAttribute('data-cfg-mail')];
      if (v) { a.setAttribute('href', 'mailto:' + v); a.textContent = v; }
    });
    $all('a[data-demo]').forEach(function (a) {
      a.setAttribute('href', demoUrl(a.getAttribute('data-demo'), a.getAttribute('data-demo-query') || ''));
    });
  }

  // ── Mobile menu ────────────────────────────────────────────────────
  function menu() {
    var btn = $('.menu-btn'), nav = $('#nav');
    if (!btn || !nav) return;
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    $all('a', nav).forEach(function (a) {
      a.addEventListener('click', function () { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); });
    });
  }

  // ── Highlight the section in view ──────────────────────────────────
  function activeNav() {
    if (!('IntersectionObserver' in window)) return;
    var links = {};
    $all('#nav a[href^="#"]').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var a = links[e.target.id];
        if (!a) return;
        if (e.isIntersecting) {
          Object.keys(links).forEach(function (k) { links[k].classList.remove('active'); });
          a.classList.add('active');
        }
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    Object.keys(links).forEach(function (id) { var s = document.getElementById(id); if (s) io.observe(s); });
  }

  // ── Copy demo links ────────────────────────────────────────────────
  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function (resolve, reject) {
      var t = document.createElement('textarea');
      t.value = text; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
      document.body.appendChild(t); t.select();
      try { document.execCommand('copy') ? resolve() : reject(new Error('copy failed')); } catch (e) { reject(e); }
      document.body.removeChild(t);
    });
  }
  function copyButtons() {
    $all('[data-copy-demo]').forEach(function (b) {
      b.addEventListener('click', function () {
        var url = demoUrl(b.getAttribute('data-copy-demo'), b.getAttribute('data-demo-query') || '');
        var label = b.textContent;
        copyText(url).then(function () { b.textContent = 'Copied ✓'; }, function () { b.textContent = url; })
          .then(function () { setTimeout(function () { b.textContent = label; }, 2200); });
      });
    });
  }

  // ── Screenshot placeholders: load assets/img/<file> if it exists ────
  function screenshots() {
    $all('.shot[data-img]').forEach(function (box) {
      var img = new Image();
      img.alt = box.getAttribute('aria-label') || '';
      img.decoding = 'async';
      img.loading = 'lazy';
      img.onload = function () {
        box.textContent = '';
        box.removeAttribute('role');
        box.appendChild(img);
        box.classList.add('loaded');
      };
      img.src = box.getAttribute('data-img');
    });
  }

  // ── Contact form ───────────────────────────────────────────────────
  var EMAIL_RE = /^[^@\s]{1,64}@[^@\s]{1,190}\.[A-Za-z]{2,24}$/;

  function contactForm() {
    var form = $('#contact-form');
    if (!form) return;
    var status = $('#cf-status');
    var btn = $('button[type="submit"]', form);

    function say(text, kind) { status.textContent = text; status.className = 'form-status' + (kind ? ' ' + kind : ''); }
    function mark(el, bad) { el.setAttribute('aria-invalid', bad ? 'true' : 'false'); }

    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var d = {};
      ['name', 'email', 'company', 'phone', 'product', 'topic', 'message', 'website'].forEach(function (k) {
        d[k] = (form.elements[k] && form.elements[k].value || '').trim();
      });
      var problems = [];
      mark(form.elements.name, d.name.length < 2); if (d.name.length < 2) problems.push('your name');
      mark(form.elements.email, !EMAIL_RE.test(d.email)); if (!EMAIL_RE.test(d.email)) problems.push('a valid email');
      mark(form.elements.message, d.message.length < 10); if (d.message.length < 10) problems.push('a message of at least 10 characters');
      if (problems.length) {
        say('Please add ' + problems.join(', ') + '.', 'err');
        var first = $('[aria-invalid="true"]', form); if (first) first.focus();
        return;
      }
      if (d.website) { say('Thanks, we will be in touch.', 'ok'); form.reset(); return; }   // bot

      if (!CONFIG.contactEndpoint) {
        var subject = '[' + d.product + '] ' + d.topic + ' - ' + d.name;
        var body = d.message + '\n\n--\nName: ' + d.name + '\nEmail: ' + d.email +
          '\nCompany: ' + (d.company || '-') + '\nPhone: ' + (d.phone || '-') +
          '\nProduct: ' + d.product + '\nTopic: ' + d.topic;
        location.href = 'mailto:' + CONFIG.contactEmail + '?subject=' + encodeURIComponent(subject) +
          '&body=' + encodeURIComponent(body);
        say('Your mail app should open with the message ready. If it does not, email ' + CONFIG.contactEmail + '.', 'ok');
        return;
      }

      btn.disabled = true; say('Sending…');
      fetch(CONFIG.contactEndpoint, {
        method: 'POST', credentials: 'same-origin',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(d)
      }).then(function (r) {
        return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok && j.ok !== false, j: j }; });
      }).then(function (res) {
        if (res.ok) { say(res.j.message || 'Thanks, we will be in touch.', 'ok'); form.reset(); }
        else say(res.j.message || ('We could not send that. Please email ' + CONFIG.contactEmail + '.'), 'err');
      }, function () {
        say('We could not send that. Please email ' + CONFIG.contactEmail + '.', 'err');
      }).then(function () { btn.disabled = false; });
    });
  }

  function year() { var y = $('#year'); if (y) y.textContent = String(new Date().getFullYear()); }

  function init() { applyConfig(); menu(); activeNav(); copyButtons(); screenshots(); contactForm(); year(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
