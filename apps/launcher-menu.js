/* flove launcher menu — one highlighted item named after the launcher.
   Self-contained: injects its own styles, tile, panel and About.
   Usage (before </body>):
   <script src="<rel>/launcher-menu.js"
           data-launcher="Bio"
           data-profile="../language/sys/appy/index.html"
           data-download="https://raw.githubusercontent.com/.../apps/biology/index.html"
           data-parents="Apps|../index.html"
           data-why="One sentence about this launcher."
           data-tour="../tools/dev/assets/start.html?tour=1"></script>
   data-parents is "Label|href;Label|href". Language and Theme rows appear
   only when the page already has radios or a theme button. */
(function () {
  var script = document.currentScript || (function () {
    var all = document.querySelectorAll('script[data-launcher]');
    return all[all.length - 1];
  })();
  if (!script || document.getElementById('flmTile')) return;

  var d = script.dataset;
  var name = d.launcher || 'Apps';
  var profile = d.profile || '';
  var download = d.download || '';
  var why = d.why || 'This launcher collects the apps of its field.';
  var tour = d.tour || '';
  var parents = (d.parents || '').split(';').filter(Boolean).map(function (p) {
    var i = p.indexOf('|');
    return i < 0 ? [p, '#'] : [p.slice(0, i), p.slice(i + 1)];
  });
  if (!parents.length) parents = [['Flove.org', 'https://flove.org/']];

  function langNow(){
    var r = document.querySelector('input[name="lang"]:checked, input[name="ui-lang"]:checked');
    if (r) return r.id.indexOf('es') > -1 ? 'es' : 'en';
    return document.documentElement.lang === 'es' ? 'es' : 'en';
  }
  function pair(en, es){
    return '<span class="flm-en">' + en + '</span><span class="flm-es">' + es + '</span>';
  }
  function syncLang(){ document.documentElement.lang = langNow(); }
  syncLang();
  document.querySelectorAll('input[name="lang"], input[name="ui-lang"]').forEach(function (r) {
    r.addEventListener('change', syncLang);
  });

  var css = ''
    + '.flm-tile{position:fixed;right:16px;bottom:16px;z-index:55;appearance:none;cursor:pointer;'
    + 'display:flex;flex-direction:column;align-items:center;justify-content:center;gap:.4rem;'
    + 'padding:.7rem .9rem;border-radius:18px;border:2px solid #ff8a3e;'
    + 'background:linear-gradient(160deg,rgba(255,255,255,.94),rgba(255,247,238,.9));'
    + 'box-shadow:0 14px 32px -16px rgba(120,70,20,.55),0 0 0 4px rgba(255,138,62,.12);'
    + 'color:#241f36;font-family:"JetBrains Mono",ui-monospace,monospace;font-weight:700;'
    + 'letter-spacing:.08em;text-transform:uppercase;font-size:.68rem;line-height:1;'
    + 'transition:transform .2s ease,box-shadow .2s ease}'
    + '.flm-tile:hover,.flm-tile:focus-visible{outline:none;transform:translateY(-3px) scale(1.04);'
    + 'box-shadow:0 20px 40px -16px rgba(120,70,20,.7),0 0 0 5px rgba(255,138,62,.2)}'
    + '.flm-tile svg{width:30px;height:30px;display:block}'
    + '.flm-tile .flm-name{font-size:.78rem;letter-spacing:.12em}'
    + '.flm-es{display:none}html[lang="es"] .flm-en{display:none}html[lang="es"] .flm-es{display:inline}'
    + '@media(max-width:520px){.flm-tile{right:10px;bottom:10px;padding:.55rem .7rem}'
    + '.flm-tile svg{width:24px;height:24px}}'
    + '.flm-back{position:fixed;inset:0;z-index:70;background:rgba(20,12,30,.3);opacity:0;'
    + 'pointer-events:none;transition:opacity .2s ease}'
    + '.flm-back.on{opacity:1;pointer-events:auto}'
    + '.flm-panel{position:fixed;z-index:71;top:50%;left:50%;width:min(340px,calc(100vw - 2rem));'
    + 'transform:translate(-50%,-46%) scale(.96);padding:.7rem;border-radius:22px;'
    + 'background:rgba(255,252,248,.98);border:1px solid rgba(20,16,32,.14);'
    + 'box-shadow:0 32px 70px -24px rgba(30,18,50,.55);opacity:0;pointer-events:none;'
    + 'transition:opacity .2s ease,transform .24s cubic-bezier(.2,.9,.25,1);'
    + 'font-family:Inter,system-ui,sans-serif}'
    + '.flm-panel.on{opacity:1;pointer-events:auto;transform:translate(-50%,-50%) scale(1)}'
    + '.flm-block{padding:.35rem 0}'
    + '.flm-block+.flm-block{border-top:1px solid rgba(20,16,32,.14);margin-top:.35rem;padding-top:.6rem}'
    + '.flm-kicker{margin:0;padding:.3rem .75rem .45rem;'
    + 'font:700 .58rem/1 "JetBrains Mono",ui-monospace,monospace;letter-spacing:.16em;'
    + 'text-transform:uppercase;color:#6f6a7d}'
    + '.flm-row{display:flex;align-items:center;gap:.6rem;width:100%;padding:.6rem .75rem;'
    + 'border:0;border-radius:12px;background:none;color:#1a1820;text-decoration:none;'
    + 'text-align:left;cursor:pointer;font:600 .92rem/1.2 Inter,system-ui,sans-serif}'
    + '.flm-row:hover,.flm-row:focus-visible{background:rgba(255,138,62,.14);outline:none}'
    + '.flm-ic{width:1.25rem;text-align:center;color:#ff8a3e;flex:none}'
    + '.flm-parents{margin:0}'
    + '.flm-parents>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:.6rem;'
    + 'padding:.6rem .75rem;border-radius:12px;font:600 .92rem/1.2 Inter,system-ui,sans-serif}'
    + '.flm-parents>summary::-webkit-details-marker{display:none}'
    + '.flm-parents>summary::after{content:"▾";margin-left:auto;opacity:.55;font-size:.8em}'
    + '.flm-parents[open]>summary::after{content:"▴"}'
    + '.flm-parents>summary:hover{background:rgba(255,138,62,.14)}'
    + '.flm-parents a.flm-row{padding-left:2.4rem}'
    + '.flm-lang{display:flex;gap:.4rem;padding:.5rem .75rem;flex-wrap:wrap}'
    + '.flm-lang label{display:inline-flex;align-items:center;padding:.4rem .7rem;'
    + 'border:1px solid rgba(20,16,32,.14);border-radius:999px;'
    + 'font:600 .8rem/1 Inter,system-ui,sans-serif;cursor:pointer}'
    + '.flm-lang label.on{color:#ff8a3e;border-color:#ff8a3e;font-weight:700}'
    + '.flm-about{position:fixed;z-index:72;top:50%;left:50%;width:min(560px,calc(100vw - 2rem));'
    + 'max-height:86vh;overflow:auto;transform:translate(-50%,-48%) scale(.97);padding:1.4rem;'
    + 'border-radius:22px;background:#fffdf8;border:1px solid rgba(20,16,32,.14);'
    + 'box-shadow:0 32px 70px -24px rgba(30,18,50,.55);opacity:0;pointer-events:none;'
    + 'transition:opacity .2s ease,transform .24s cubic-bezier(.2,.9,.25,1)}'
    + '.flm-about.on{opacity:1;pointer-events:auto;transform:translate(-50%,-50%) scale(1)}'
    + '.flm-about h2{margin:0 0 .5rem;font-size:1.15rem}'
    + '.flm-about p{margin:0 0 .6rem;color:#6f6a7d;line-height:1.6;font-size:.92rem}'
    + '.flm-x{position:absolute;top:.7rem;right:.7rem;width:36px;height:36px;border-radius:50%;'
    + 'border:1px solid rgba(20,16,32,.14);background:none;cursor:pointer;font-size:1.1rem;color:inherit}'
    + '.flm-actions{display:flex;justify-content:flex-end;margin-top:.8rem}'
    + '.flm-tour{padding:.65rem 1.1rem;border:1px solid #ff8a3e;border-radius:999px;'
    + 'background:#ff8a3e;color:#1a0d02;font:700 .85rem/1 Inter,system-ui,sans-serif;cursor:pointer}'
    + 'body.flm-open{overflow:hidden}';

  var style = document.createElement('style');
  style.textContent = css;
  document.head.appendChild(style);

  function el(tag, attrs, html) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    if (html != null) n.innerHTML = html;
    return n;
  }

  var tile = el('button', {
    type: 'button', class: 'flm-tile', id: 'flmTile',
    'aria-haspopup': 'true', 'aria-expanded': 'false', 'aria-controls': 'flmPanel',
    'aria-label': name + ' · menu / menú'
  }, '<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="#ff8a3e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="12" width="48" height="40" rx="8"/><path d="M8 24h48"/><path d="M18 34h18M18 42h28"/></g><circle cx="46" cy="18" r="2.6" fill="#ff8a3e"/></svg><span class="flm-name">' + name + '</span>');
  var back = el('div', { class: 'flm-back', id: 'flmBack' });
  var panel = el('div', { class: 'flm-panel', id: 'flmPanel', role: 'dialog', 'aria-modal': 'true', 'aria-label': name + ' menu' });
  var about = el('div', { class: 'flm-about', id: 'flmAbout', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'About ' + name });

  var appBlock = el('div', { class: 'flm-block' });
  var whyBtn = el('button', { type: 'button', class: 'flm-row', 'data-flm': 'why' }, '<span class="flm-ic">?</span>' + pair('Why','Por qué'));
  var aboutBtn = el('button', { type: 'button', class: 'flm-row', 'data-flm': 'about' }, '<span class="flm-ic">i</span>' + pair('About','Acerca de'));
  var profileRow = profile ? el('a', { class: 'flm-row', href: profile }, '<span class="flm-ic">◉</span>' + pair('Profile','Perfil')) : null;
  appBlock.appendChild(whyBtn);
  appBlock.appendChild(aboutBtn);
  if (profileRow) appBlock.appendChild(profileRow);

  var floveBlock = el('div', { class: 'flm-block' });
  floveBlock.appendChild(el('p', { class: 'flm-kicker' }, pair('Flove','Flove')));
  var parentsBox = el('details', { class: 'flm-parents' });
  parentsBox.appendChild(el('summary', null, '<span class="flm-ic">⌂</span>' + pair('Parents','Padres')));
  parents.forEach(function (p) {
    parentsBox.appendChild(el('a', { class: 'flm-row', href: p[1] }, p[0]));
  });
  floveBlock.appendChild(parentsBox);
  if (download) floveBlock.appendChild(el('a', { class: 'flm-row', href: download, download: '' }, '<span class="flm-ic">⬇</span>' + pair('Download','Descargar')));
  floveBlock.appendChild(el('a', { class: 'flm-row', href: 'https://flove.org/', target: '_blank', rel: 'noopener' }, '<span class="flm-ic">✿</span>Flove.org'));

  var langRadios = document.querySelectorAll('input[name="lang"], input[name="ui-lang"]');
  var langRow = null;
  if (langRadios.length) {
    langRow = el('div', { class: 'flm-lang', role: 'group', 'aria-label': 'Language' });
    [['en', 'English'], ['es', 'Español']].forEach(function (pair) {
      var lab = el('label', { 'data-flm-lang': pair[0] }, pair[1]);
      lab.addEventListener('click', function () {
        var r = null;
        langRadios.forEach(function (x) { if (x.id.indexOf(pair[0]) > -1) r = x; });
        if (r) { r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); }
        syncLang();
      });
      langRow.appendChild(lab);
    });
    floveBlock.appendChild(langRow);
  }

  panel.appendChild(appBlock);
  panel.appendChild(floveBlock);

  about.appendChild(el('button', { type: 'button', class: 'flm-x', 'aria-label': 'Close' }, '×'));
  about.appendChild(el('h2', null, name + pair(' · launcher',' · lanzadera')));
  about.appendChild(el('p', null, why));
  about.appendChild(el('p', null, pair('The standard menu keeps the same two blocks everywhere: this app on top, Flove below.', 'El menú estándar mantiene los mismos dos bloques en todas partes: esta app arriba, Flove abajo.')));
    var actions = el('div', { class: 'flm-actions' });
  actions.appendChild(el('button', { type: 'button', class: 'flm-tour', id: 'flmTour' }, pair('Take the tour','Hacer el recorrido')));
  about.appendChild(actions);

  document.body.appendChild(tile);
  document.body.appendChild(back);
  document.body.appendChild(panel);
  document.body.appendChild(about);

  function syncLang() {
    if (!langRow) return;
    var cur = null;
    langRadios.forEach(function (x) { if (x.checked) cur = x; });
    var key = cur ? (cur.id.indexOf('es') > -1 ? 'es' : 'en') : 'en';
    langRow.querySelectorAll('label').forEach(function (l) {
      l.classList.toggle('on', l.dataset.flmLang === key);
    });
  }
  function bodyLock() {
    document.body.classList.toggle('flm-open',
      panel.classList.contains('on') || about.classList.contains('on'));
  }
  function setMenu(open) {
    panel.classList.toggle('on', open);
    back.classList.toggle('on', open);
    tile.setAttribute('aria-expanded', String(open));
    bodyLock();
    if (open) {
      syncLang();
      whyBtn.focus();
    }
  }
  function setAbout(open) {
    about.classList.toggle('on', open);
    back.classList.toggle('on', open);
    bodyLock();
    if (open) about.querySelector('.flm-x').focus();
  }
  function goTour() {
    setMenu(false); setAbout(false);
    if (tour) location.href = tour;
  }
  tile.addEventListener('click', function (e) { e.stopPropagation(); setMenu(!panel.classList.contains('on')); });
  back.addEventListener('click', function () { setMenu(false); setAbout(false); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (about.classList.contains('on')) { setAbout(false); tile.focus(); }
    else if (panel.classList.contains('on')) { setMenu(false); tile.focus(); }
  });
  whyBtn.addEventListener('click', goTour);
  aboutBtn.addEventListener('click', function () { setMenu(false); setAbout(true); });
  about.querySelector('.flm-x').addEventListener('click', function () { setAbout(false); tile.focus(); });
  about.querySelector('#flmTour').addEventListener('click', goTour);
  langRadios.forEach(function (r) { r.addEventListener('change', syncLang); });
  syncLang();
})();
