/* Form sending via Web3Forms (https://web3forms.com).
   Messages go to the inbox linked to the access key (contact@mgexpert.ma).
   The key is public by design: it can only send to that inbox.
   If the key is empty or sending fails, the request opens in WhatsApp instead. */
window.MG_FORM = (function(){
  var KEY = 'd6267a9c-ce9a-42af-a4b6-81f7de5672d6';           // Web3Forms access key
  var WA = '212665378868';

  function wa(text){
    window.open('https://api.whatsapp.com/send?phone=' + WA + '&text=' + encodeURIComponent(text), '_blank');
  }

  // fields: {Nom:'…', Téléphone:'…', …}; opts: {subject, replyto, form, button}
  function send(fields, opts){
    var lines = Object.keys(fields).map(function(k){ return k + ' : ' + (fields[k] || '—'); }).join('\n');
    var waText = 'Bonjour MG Expert Service,\n\n' + lines;
    if(!KEY){ wa(waText); return Promise.resolve('wa'); }

    var hp = opts.form && opts.form.querySelector('input[name="botcheck"]');
    if(hp && hp.checked) return Promise.resolve('ok'); // spam bot

    var data = {access_key: KEY, subject: opts.subject, from_name: 'Site mgexpert.ma'};
    if(opts.replyto) data.replyto = opts.replyto;
    Object.keys(fields).forEach(function(k){ data[k] = fields[k] || '—'; });

    var btn = opts.button, label = btn && btn.innerHTML;
    if(btn){ btn.disabled = true; btn.textContent = 'Envoi…'; }

    return fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: {'Content-Type': 'application/json', 'Accept': 'application/json'},
      body: JSON.stringify(data)
    }).then(function(r){ return r.json(); })
      .then(function(j){ if(!j.success) throw new Error(j.message); return 'ok'; })
      .catch(function(){ wa(waText); return 'wa'; })
      .finally(function(){ if(btn){ btn.disabled = false; btn.innerHTML = label; } });
  }

  return {send: send, wa: wa, enabled: function(){ return !!KEY; }};
})();
