/* flove launcher motion + focus return (W39/W40).
   - One press transition for cards, balls and nodes (scale + opacity, 180 ms).
   - Reduced motion disables it.
   - Clicking an app link remembers it; returning to the launcher focuses the
     same card, ball or node and draws a visible return ring. */
(function () {
  var script = document.currentScript || (function () {
    var all = document.querySelectorAll('script[data-launcher-focus]');
    return all[all.length - 1];
  })();
  if (!script || document.getElementById('floveFocusCss')) return;

  var KEY = 'flove:launcher-focus';
  var SELECTOR = '.bub, a.fig, .apps a';

  var css = ''
    + '@keyframes flove-press{50%{scale:.96;opacity:.86}}'
    + '.bub:active,a.fig:active,.apps a:active{animation:flove-press .18s cubic-bezier(.2,.9,.25,1)}'
    + '.flove-return{outline:3px solid #ff8a3e !important;outline-offset:4px;border-radius:12px}'
    + '@media (prefers-reduced-motion: reduce){'
    + '.bub:active,a.fig:active,.apps a:active{animation:none!important}'
    + '}';
  var style = document.createElement('style');
  style.id = 'floveFocusCss';
  style.textContent = css;
  document.head.appendChild(style);

  function links() {
    return Array.prototype.slice.call(document.querySelectorAll(SELECTOR));
  }

  // remember the card/ball/node that opened an app
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest(SELECTOR);
    if (!a) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button) return;
    try {
      sessionStorage.setItem(KEY, a.getAttribute('href') || '');
    } catch (_) {}
  }, true);

  // returning to the launcher: focus the same element
  function restore() {
    var href = null;
    try { href = sessionStorage.getItem(KEY); } catch (_) {}
    if (!href) return;
    var match = links().filter(function (a) {
      return (a.getAttribute('href') || '') === href;
    })[0];
    try { sessionStorage.removeItem(KEY); } catch (_) {}
    if (!match) return;
    match.classList.add('flove-return');
    try { match.focus({ preventScroll: true }); } catch (_) { try { match.focus(); } catch (__) {} }
    setTimeout(function () { match.classList.remove('flove-return'); }, 1600);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', restore);
  else restore();
})();
