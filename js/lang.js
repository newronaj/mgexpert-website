// French / Arabic switch. Arabic is produced by Google Translate, loaded only
// when a visitor picks Arabic (the choice is kept in the "googtrans" cookie).
(function(){
  var LANG = 'ar';
  var isAr = function(){ return new RegExp('googtrans=/fr/' + LANG).test(document.cookie); };
  function setCookie(val){
    var host = location.hostname, base = host.replace(/^www\./, '');
    var exp = val ? '' : ';expires=Thu, 01 Jan 1970 00:00:00 GMT';
    ['', ';domain=' + host, ';domain=.' + base].forEach(function(d){
      document.cookie = 'googtrans=' + (val || '') + ';path=/' + d + exp;
    });
  }
  var loaded = false;
  function load(){
    if (loaded) return; loaded = true;
    document.documentElement.classList.add('lang-ar');
    var f = document.createElement('link'); f.rel = 'stylesheet';
    f.href = 'https://fonts.googleapis.com/css2?family=Noto+Kufi+Arabic:wght@500;600&family=Noto+Sans+Arabic:wght@400;500;600&display=swap';
    document.head.appendChild(f);
    var box = document.createElement('div'); box.id = 'gt-el'; box.hidden = true; document.body.appendChild(box);
    window.mgGtInit = function(){
      new google.translate.TranslateElement({pageLanguage:'fr', includedLanguages:LANG, autoDisplay:false}, 'gt-el');
    };
    var s = document.createElement('script');
    s.src = 'https://translate.google.com/translate_a/element.js?cb=mgGtInit';
    document.head.appendChild(s);
  }
  function mark(){
    var ar = isAr();
    document.querySelectorAll('.lang button').forEach(function(b){
      b.classList.toggle('on', (b.dataset.l === 'ar') === ar);
      b.setAttribute('aria-pressed', (b.dataset.l === 'ar') === ar);
    });
  }
  document.addEventListener('click', function(e){
    var b = e.target.closest('.lang button'); if (!b) return;
    if (b.dataset.l === 'ar' && !isAr()){ setCookie('/fr/' + LANG); mark(); load(); if (window.google && google.translate) location.reload(); }
    else if (b.dataset.l === 'fr' && isAr()){ setCookie(null); location.reload(); }
  });
  mark();
  if (isAr()) load();
})();
