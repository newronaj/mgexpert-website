// Language switch: French (original) plus English, Spanish and Arabic.
// The translations are produced by Google Translate, loaded only when a
// visitor picks a language (the choice is kept in the "googtrans" cookie).
(function(){
  var LANGS = ['en', 'es', 'ar'];
  function current(){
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
    setCookie(want === 'fr' ? null : '/fr/' + want);
    location.reload();
  });
  mark();
  var l = current();
  if (l !== 'fr') load(l);
})();
