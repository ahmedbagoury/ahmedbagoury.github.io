/* ==========================================================================
   Ahmed Bagoury — site behaviour
   No dependencies. Everything degrades without JS.
   ========================================================================== */
(function () {
  'use strict';

  var CFG = window.SITE_CONFIG || {};
  var root = document.documentElement;

  /* ---------- analytics ---------- */
  function track(name, params) {
    try {
      if (window.dataLayer) window.dataLayer.push(Object.assign({ event: name }, params || {}));
      if (typeof window.gtag === 'function') window.gtag('event', name, params || {});
    } catch (e) { /* analytics must never break the page */ }
  }
  window.siteTrack = track;

  /* ---------- theme ---------- */
  var toggle = document.getElementById('themeToggle');
  function setTheme(t) {
    root.setAttribute('data-theme', t);
    try { localStorage.setItem('ab-theme', t); } catch (e) {}
    if (toggle) {
      var next = t === 'dark' ? (toggle.dataset.lightLabel || 'Light mode') : (toggle.dataset.darkLabel || 'Dark mode');
      toggle.setAttribute('aria-label', next);
      toggle.setAttribute('aria-pressed', t === 'light' ? 'true' : 'false');
      toggle.setAttribute('title', next);
    }
  }
  if (toggle) {
    toggle.addEventListener('click', function () {
      setTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
    });
    var stored = null;
    try { stored = localStorage.getItem('ab-theme'); } catch (e) {}
    setTheme(stored || root.getAttribute('data-theme') || 'dark');
  }

  /* ---------- header ---------- */
  var nav = document.querySelector('.nav');
  if (nav) {
    var onScroll = function () {
      nav.classList.toggle('is-stuck', window.scrollY > 8);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });

    var burger = document.getElementById('menuBtn');
    if (burger) {
      burger.addEventListener('click', function () {
        var open = nav.classList.toggle('is-open');
        burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
      nav.addEventListener('click', function (e) {
        if (e.target.closest('.nav-links a')) {
          nav.classList.remove('is-open');
          burger.setAttribute('aria-expanded', 'false');
        }
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && nav.classList.contains('is-open')) {
          nav.classList.remove('is-open');
          burger.setAttribute('aria-expanded', 'false');
        }
      });
    }
  }

  /* ---------- reveal on scroll ---------- */
  var revealEls = Array.prototype.slice.call(document.querySelectorAll('[data-reveal]'));
  if (revealEls.length) {
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            en.target.classList.add('in');
            io.unobserve(en.target);
          }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
      revealEls.forEach(function (el) { io.observe(el); });
    } else {
      revealEls.forEach(function (el) { el.classList.add('in'); });
    }
  }

  /* ---------- project board modal ---------- */
  var modal = document.getElementById('boardModal');
  if (modal) {
    var mImg = document.getElementById('boardImg');
    var mTitle = document.getElementById('boardTitle');
    var lastFocus = null;

    var openBoard = function (btn) {
      lastFocus = btn;
      mImg.style.maxWidth = '';
      mImg.onload = function () {
        if (mImg.naturalWidth) mImg.style.maxWidth = mImg.naturalWidth + 'px';
      };
      mImg.src = btn.getAttribute('data-board');
      if (mImg.complete && mImg.naturalWidth) mImg.style.maxWidth = mImg.naturalWidth + 'px';
      mImg.alt = btn.getAttribute('data-board-alt') || '';
      mTitle.textContent = btn.getAttribute('data-board-title') || '';
      modal.classList.add('is-open');
      modal.setAttribute('aria-hidden', 'false');
      document.body.style.overflow = 'hidden';
      var closeBtn = modal.querySelector('.modal-close');
      if (closeBtn) closeBtn.focus();
    };
    var closeBoard = function () {
      modal.classList.remove('is-open');
      modal.setAttribute('aria-hidden', 'true');
      document.body.style.overflow = '';
      mImg.removeAttribute('src');
      if (lastFocus) lastFocus.focus();
    };

    document.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-board]');
      if (btn) { e.preventDefault(); openBoard(btn); return; }
      if (e.target === modal || e.target.closest('.modal-close')) closeBoard();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && modal.classList.contains('is-open')) closeBoard();
    });
  }

  /* ---------- outbound click tracking ---------- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (href.indexOf('wa.me') > -1) track('whatsapp_clicked', { link_url: href, page: location.pathname });
    else if (href.indexOf('linkedin.com') > -1) track('linkedin_clicked', { link_url: href, page: location.pathname });
    else if (/\/work\//.test(href)) track('case_study_viewed', { link_url: href });
  });

  /* ---------- UTM + source capture ---------- */
  var params = new URLSearchParams(location.search);
  var utm = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'];
  var form = document.getElementById('inquiryForm');

  if (form) {
    var setVal = function (name, value) {
      var el = form.querySelector('[name="' + name + '"]');
      if (el && value) el.value = value;
    };
    utm.forEach(function (k) { setVal(k, params.get(k)); });
    setVal('page_url', location.href);
    setVal('page_path', location.pathname);
    var ref = document.referrer || '';
    if (ref && ref.indexOf(location.host) === -1) setVal('referrer', ref);
    setVal('lang', root.getAttribute('lang') || '');

    /* started event, once */
    var started = false;
    var markStart = function () {
      if (started) return;
      started = true;
      track('project_inquiry_started', { page: location.pathname });
    };
    form.addEventListener('focusin', markStart, { once: true });

    /* ---------- validation ---------- */
    var fields = [
      { id: 'f-name', name: 'name', msg: CFG.msgName || 'Please enter your name.' },
      { id: 'f-email', name: 'email', msg: CFG.msgEmail || 'Please enter a valid business email.' },
      { id: 'f-company', name: 'company', msg: CFG.msgCompany || 'Please add your company or brand.' },
      { id: 'f-message', name: 'message', msg: CFG.msgMessage || 'Tell me a little about the project (at least 20 characters).' }
    ];

    var setErr = function (input, on) {
      var wrap = input.closest('.field');
      if (!wrap) return;
      wrap.classList.toggle('has-err', on);
      input.setAttribute('aria-invalid', on ? 'true' : 'false');
    };

    var validate = function () {
      var ok = true;
      var firstBad = null;
      fields.forEach(function (f) {
        var input = form.querySelector('#' + f.id);
        if (!input) return;
        var v = (input.value || '').trim();
        var bad = !v;
        if (f.name === 'email') bad = !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
        if (f.name === 'message') bad = v.length < 20;
        setErr(input, bad);
        if (bad && !firstBad) firstBad = input;
        if (bad) ok = false;
      });
      var svc = form.querySelector('input[name="service"]:checked');
      var svcWrap = document.getElementById('serviceField');
      if (!svc) {
        if (svcWrap) svcWrap.classList.add('has-err');
        if (!firstBad) firstBad = form.querySelector('input[name="service"]');
        ok = false;
      } else if (svcWrap) svcWrap.classList.remove('has-err');

      if (firstBad) firstBad.focus();
      return ok;
    };

    form.addEventListener('input', function (e) {
      var t = e.target;
      if (t.matches('input,select,textarea')) setErr(t, false);
    });

    /* ---------- submit ---------- */
    var status = document.getElementById('formStatus');
    var submitBtn = form.querySelector('[type="submit"]');

    var show = function (cls, msg) {
      if (!status) return;
      status.className = 'form-status ' + cls;
      status.textContent = msg;
    };

    var fallbackMail = function () {
      var get = function (n) { var el = form.querySelector('[name="' + n + '"]'); return el ? el.value.trim() : ''; };
      var svc = form.querySelector('input[name="service"]:checked');
      var body = [
        'Name: ' + get('name'),
        'Email: ' + get('email'),
        'Company: ' + get('company'),
        'Website: ' + get('website'),
        'Service: ' + (svc ? svc.value : ''),
        'Budget: ' + get('budget'),
        'Source: ' + (params.get('utm_source') || 'direct') + ' / ' + location.href,
        '',
        get('message')
      ].join('\n');
      return 'mailto:' + (CFG.contactEmail || 'bagouri.ahmed@gmail.com') +
        '?subject=' + encodeURIComponent('Project inquiry — ' + (get('company') || get('name') || 'new')) +
        '&body=' + encodeURIComponent(body);
    };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.querySelector('[name="_gotcha"]') && form.querySelector('[name="_gotcha"]').value) return;
      if (!validate()) {
        show('is-err', CFG.msgFix || 'Please check the highlighted fields.');
        return;
      }

      var endpoint = (CFG.formEndpoint || '').trim();
      if (!endpoint) {
        /* No endpoint configured yet: hand the lead over through the user's own mail client
           rather than pretending the form was delivered. */
        window.location.href = fallbackMail();
        show('is-ok', CFG.msgMailto || 'Opening your email app with the inquiry filled in. Press send and it reaches me directly.');
        track('project_inquiry_mailto', { page: location.pathname });
        return;
      }

      var data = new FormData(form);
      /* One flat JSON payload: the hidden fields already carry utm_*, page_url,
         page_path, referrer and lang, so a Google Apps Script or any endpoint
         receives the lead, its source and the landing page in one row. */
      var payload = {};
      data.forEach(function (v, k) { if (k !== '_gotcha') payload[k] = v; });
      payload.submitted_at = new Date().toISOString();
      payload.user_agent = navigator.userAgent;
      if (submitBtn) { submitBtn.disabled = true; }
      var original = submitBtn ? submitBtn.textContent : '';
      if (submitBtn) submitBtn.textContent = CFG.msgSending || 'Sending…';

      fetch(endpoint, {
        method: 'POST',
        /* text/plain keeps this a simple request: no CORS preflight, which
           Apps Script web apps cannot answer. */
        body: JSON.stringify(payload),
        headers: { 'Content-Type': 'text/plain;charset=utf-8', Accept: 'application/json' }
      }).then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        form.reset();
        show('is-ok', CFG.msgOk || 'Thank you. Your inquiry is in — I will reply personally.');
        track('project_inquiry_submitted', { page: location.pathname, service: (payload.service || '') });
        var okBox = document.getElementById('formSuccess');
        if (okBox) { okBox.hidden = false; }
      }).catch(function () {
        show('is-err', CFG.msgFail || 'That did not go through. Opening your email app so nothing is lost.');
        window.location.href = fallbackMail();
      }).then(function () {
        if (submitBtn) { submitBtn.disabled = false; submitBtn.textContent = original; }
      });
    });
  }

  /* ---------- analytics loader (only when IDs are configured) ---------- */
  if (CFG.ga4) {
    var g = document.createElement('script');
    g.async = true;
    g.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(CFG.ga4);
    document.head.appendChild(g);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', CFG.ga4, { anonymize_ip: true });
  }
  if (CFG.clarity) {
    (function (c, l, a, r, i, t, y) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
      y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, 'clarity', 'script', CFG.clarity);
  }
})();
