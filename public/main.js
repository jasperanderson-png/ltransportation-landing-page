(function () {
  var d = document, b = d.body;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Logo light trail ---------- */
  d.querySelectorAll('svg.logo').forEach(function (s) {
    var t = d.createElementNS('http://www.w3.org/2000/svg', 'path');
    t.setAttribute('d', 'M6 66C40 54 88 49 130 51'); t.setAttribute('class', 'trail'); t.setAttribute('aria-hidden', 'true');
    s.appendChild(t);
  });

  /* ---------- Intro (first visit per session, closes on Thanks) ---------- */
  var intro = d.getElementById('intro');
  function ready() { b.classList.add('ready'); }
  if (intro) {
    var seen = false;
    try { seen = sessionStorage.getItem('lt-intro') === '1'; } catch (e) {}
    // Visitors arriving at a deep link (e.g. /#quote) go straight to that section.
    var deep = false;
    try { deep = location.hash.length > 1 && !!d.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) {}
    if (seen || deep) { intro.remove(); ready(); }
    else {
      b.style.overflow = 'hidden';
      // Keep focus inside the intro dialog: make the page behind it inert.
      var behind = [].filter.call(b.children, function (el) { return el !== intro && el.tagName !== 'SCRIPT'; });
      var setInert = function (on) { behind.forEach(function (el) { el.inert = on; if (on) el.setAttribute('inert', ''); else el.removeAttribute('inert'); }); };
      setInert(true);
      var thanks = intro.querySelector('.thanks'), finished = false;
      var finish = function () {
        if (finished) return; finished = true;
        try { sessionStorage.setItem('lt-intro', '1'); } catch (e) {}
        setInert(false);
        intro.classList.add('out'); b.style.overflow = ''; ready();
        setTimeout(function () { intro.remove(); }, 1250);
      };
      if (thanks) thanks.addEventListener('click', finish);
      d.addEventListener('keydown', function k(e) { if (e.key === 'Escape' && !finished) { finish(); d.removeEventListener('keydown', k); } });
      setTimeout(function () {
        intro.classList.add('info');
        if (thanks) setTimeout(function () { thanks.focus({ preventScroll: true }); }, 1300);
      }, reduce ? 0 : 2300);
    }
  } else { ready(); }

  /* ---------- Scroll reveal ---------- */
  var rv = d.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('on'); }); }

  /* ---------- Header shadow, progress, back to top, mobile bar ---------- */
  var header = d.querySelector('.header'), prog = d.querySelector('.progress'),
      totop = d.querySelector('.totop'), mbar = d.querySelector('.mbar');
  function onScroll() {
    var y = window.scrollY, h = d.documentElement.scrollHeight - innerHeight;
    if (header) header.classList.toggle('scrolled', y > 10);
    if (prog) prog.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, y / h) : 0) + ')';
    if (totop) totop.classList.toggle('show', y > 900);
    if (mbar) mbar.classList.toggle('show', y > 500);
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if (totop) totop.addEventListener('click', function () { scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  /* ---------- Active nav link ---------- */
  var links = d.querySelectorAll('.nav a.l');
  if (links.length && 'IntersectionObserver' in window) {
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var a = map[e.target.id];
        if (e.isIntersecting) {
          links.forEach(function (l) { l.classList.remove('active'); });
          if (a) a.classList.add('active');
        } else if (a) a.classList.remove('active');
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(map).forEach(function (id) { var s = d.getElementById(id); if (s) so.observe(s); });
  }

  /* ---------- Mobile drawer ---------- */
  var drawer = d.querySelector('.drawer'), burger = d.querySelector('.burger');
  // refocus: return focus to the burger on close (not when a drawer link navigates elsewhere)
  function setMenu(open, refocus) {
    b.classList.toggle('menu-open', open);
    if (burger) burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (drawer) drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    b.style.overflow = open ? 'hidden' : '';
    if (open && drawer) { var f = drawer.querySelector('.x'); if (f) setTimeout(function () { f.focus(); }, 200); }
    else if (burger && !open && refocus !== false) burger.focus({ preventScroll: true });
  }
  if (burger) burger.addEventListener('click', function () { setMenu(!b.classList.contains('menu-open')); });
  d.querySelectorAll('[data-close]').forEach(function (el) { el.addEventListener('click', function () { if (b.classList.contains('menu-open')) setMenu(false, el.tagName !== 'A'); }); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && b.classList.contains('menu-open')) setMenu(false); });
  if (drawer) {
    var sx = null, dx = 0;
    drawer.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; dx = 0; drawer.style.transition = 'none'; }, { passive: true });
    drawer.addEventListener('touchmove', function (e) { if (sx === null) return; dx = Math.max(0, e.touches[0].clientX - sx); drawer.style.transform = 'translateX(' + dx + 'px)'; }, { passive: true });
    drawer.addEventListener('touchend', function () { drawer.style.transition = ''; drawer.style.transform = ''; if (dx > 80) setMenu(false); sx = null; });
  }

  /* ---------- Typing state (hides the mobile bottom bar over the keyboard) ---------- */
  var isField = function (el) { return el && el.matches && el.matches('input:not([type=checkbox]):not([type=hidden]), select, textarea'); };
  d.addEventListener('focusin', function (e) { if (isField(e.target)) b.classList.add('typing'); });
  d.addEventListener('focusout', function (e) { if (isField(e.target)) b.classList.remove('typing'); });

  /* ---------- Field validation ---------- */
  function check(field) {
    var wrap = field.closest('.f'); if (!wrap) return true;
    var ok = field.checkValidity();
    wrap.classList.toggle('bad', !ok);
    return ok;
  }
  d.querySelectorAll('.f input, .f select').forEach(function (el) {
    el.addEventListener('blur', function () { if (el.value || el.required) check(el); });
    el.addEventListener('input', function () { if (el.closest('.f').classList.contains('bad')) check(el); });
  });

  /* ---------- Multi-step + AJAX submit (server/forms.js) ---------- */
  d.querySelectorAll('form[data-form]').forEach(function (form) {
    var steps = form.querySelectorAll('.step'), marks = form.querySelectorAll('.steps .st');
    var back = form.querySelector('[data-back]'), next = form.querySelector('[data-next]'), send = form.querySelector('[data-send]');
    var cur = 0;
    // JS handles validation; without JS the browser's own required/pattern checks apply.
    form.noValidate = true;
    function show(i) {
      cur = i;
      steps.forEach(function (s, k) { s.classList.toggle('cur', k === i); });
      marks.forEach(function (m, k) { m.classList.toggle('cur', k === i); m.classList.toggle('done', k < i); });
      if (back) back.style.display = i > 0 ? '' : 'none';
      if (next) next.style.display = i < steps.length - 1 ? '' : 'none';
      if (send) send.style.display = i === steps.length - 1 || !steps.length ? '' : 'none';
    }
    function stepValid(i) {
      var ok = true, first = null;
      var scope = steps.length ? steps[i] : form;
      scope.querySelectorAll('input, select, textarea').forEach(function (el) {
        if (!check(el)) { ok = false; if (!first) first = el; }
      });
      if (first) first.focus();
      return ok;
    }
    if (steps.length) show(0);
    if (next) next.addEventListener('click', function () { if (stepValid(cur)) show(cur + 1); });
    if (back) back.addEventListener('click', function () { show(cur - 1); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      // Enter on an earlier step submits the form: treat it as "Next" instead of sending.
      if (steps.length && cur < steps.length - 1) { if (stepValid(cur)) show(cur + 1); return; }
      // Before sending, re-check every step (a user may have gone Back and cleared a field).
      for (var i = 0; i < (steps.length || 1); i++) {
        var scope = steps.length ? steps[i] : form;
        var allOk = [].every.call(scope.querySelectorAll('input, select, textarea'), function (el) { return el.checkValidity(); });
        if (!allOk) { if (steps.length) show(i); stepValid(i); return; }
      }
      var err = form.querySelector('.form-err'); if (err) err.classList.remove('show');
      if (send) { send.disabled = true; send.dataset.t = send.innerHTML; send.innerHTML = 'Sending…'; }
      var body = new URLSearchParams(new FormData(form)).toString();
      fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: body })
        .then(function (r) { if (!r.ok) throw new Error(r.status); form.closest('.slip').classList.add('sent'); var h = form.closest('.slip').querySelector('.done-panel h3'); if (h) { h.setAttribute('tabindex', '-1'); h.focus(); } })
        .catch(function () { if (err) err.classList.add('show'); })
        .then(function () { if (send) { send.disabled = false; send.innerHTML = send.dataset.t; } });
    });
  });
})();
