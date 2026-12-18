// Language switch: French (original) plus English, Spanish and Arabic.
// Pages that have a real Arabic version (home, service pages) point to it with
// <link rel="alternate" hreflang="ar">: the ع button opens that page. Elsewhere,
// and for English and Spanish, Google Translate translates the French page; it is
// loaded only when a visitor picks a language (kept in the "googtrans" cookie).
(function(){
  var LANGS = ['en', 'es', 'ar'];
  var isAr = document.documentElement.lang === 'ar';
  function alt(l){
    var a = document.querySelector('link[rel="alternate"][hreflang="' + l + '"]');
    return a ? a.getAttribute('href').replace(/^https?:\/\/[^\/]+/, '') : null;
  }
  function current(){
    if (isAr) return 'ar';
    var m = document.cookie.match(/googtrans=\/fr\/([a-z]{2})/);
    return m && LANGS.indexOf(m[1]) > -1 ? m[1] : 'fr';
  }
  function setCookie(val){
    var host = location.hostname, base = host.replace(/^www\./, '');
    var exp = val ? '' : ';expires=Thu, 01 Jan 1970 00:00:00 GMT';
    ['', ';domain=' + host, ';domain=.' + base].forEach(function(d){
      document.cookie = 'googtrans=' + (val || '') + ';path=/' + d + exp;
    });
  }
  var loaded = false;
  function load(l){
    if (loaded) return; loaded = true;
    document.documentElement.classList.add('lang-' + l);
    if (l === 'ar'){
      var f = document.createElement('link'); f.rel = 'stylesheet';
      f.href = 'https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@500;600&family=Noto+Sans+Arabic:wght@400;500;600&display=swap';
      document.head.appendChild(f);
    }
    var box = document.createElement('div'); box.id = 'gt-el'; box.hidden = true; document.body.appendChild(box);
    window.mgGtInit = function(){
      new google.translate.TranslateElement({pageLanguage:'fr', includedLanguages:LANGS.join(','), autoDisplay:false}, 'gt-el');
    };
    var s = document.createElement('script');
    s.src = 'https://translate.google.com/translate_a/element.js?cb=mgGtInit';
    document.head.appendChild(s);
  }
  function mark(){
    var l = current();
    document.querySelectorAll('.lang button').forEach(function(b){
      b.classList.toggle('on', b.dataset.l === l);
      b.setAttribute('aria-pressed', b.dataset.l === l);
    });
  }
  document.addEventListener('click', function(e){
    var b = e.target.closest('.lang button'); if (!b) return;
    var want = b.dataset.l, now = current();
    if (want === now) return;
    if (want === 'ar' && !isAr && alt('ar')){ setCookie(null); location.href = alt('ar'); return; }
    setCookie(want === 'fr' ? null : '/fr/' + want);
    if (isAr){ location.href = alt('fr') || '/'; return; }
    location.reload();
  });
  // A visitor who picked Arabic earlier reaches a page that has a real Arabic version
  if (!isAr && current() === 'ar' && alt('ar')){ setCookie(null); location.replace(alt('ar')); return; }
  mark();
  var l = current();
  if (!isAr && l !== 'fr') load(l);
})();
