var HM=(function(){
 function sayi(v){if(v==null)return NaN;v=String(v).trim().replace(/\s/g,'');if(!v)return NaN;
  if(v.indexOf(',')>=0){v=v.replace(/\./g,'').replace(',','.')}else if(/^-?\d{1,3}(\.\d{3})+$/.test(v)){v=v.replace(/\./g,'')}return parseFloat(v)}
 function f(n,d){if(!isFinite(n))return '–';return n.toLocaleString('tr-TR',{minimumFractionDigits:d==null?2:d,maximumFractionDigits:d==null?2:d})}
 function bugun(){return new Date().toLocaleDateString('tr-TR',{day:'2-digit',month:'2-digit',year:'numeric'})}
 function pdf(baslik){var eski=document.title;document.title=baslik+' · '+bugun().replace(/\./g,'-');
  document.querySelectorAll('details.hm-acilir').forEach(function(d){d.open=true});
  document.querySelectorAll('.pdf-tarih').forEach(function(e){e.textContent=bugun()});
  window.print();setTimeout(function(){document.title=eski},500)}
 return {sayi:sayi,f:f,bugun:bugun,pdf:pdf};
})();
HM.kurlar=function(){if(!HM._k)HM._k=fetch('/kurlar.json',{cache:'no-store'}).then(function(r){return r.json()}).catch(function(){return {kurlar:{},satis:{}}});return HM._k};
HM.PB=[['USD','ABD doları'],['EUR','Euro'],['GBP','İngiliz sterlini'],['CNY','Çin yuanı'],['CHF','İsviçre frangı'],['JPY','Japon yeni'],['RUB','Rus rublesi'],['QAR','Katar riyali'],['AED','BAE dirhemi'],['SAR','Suudi riyali']];
HM.pbSecenek=function(sec){return HM.PB.map(function(p){return '<option value="'+p[0]+'"'+(p[0]===sec?' selected':'')+'>'+p[0]+' · '+p[1]+'</option>'}).join('')};
/* Araçlar arası veri aktarımı (SNS-D007-28 · İthalat 2.0 adım 1, 11.12.2026): tutarlar adres satırına yazılmaz.
   Gönderen bağlantıya tıklanınca veri yalnız bu sekmeye özel sessionStorage'a yazılır; hedef araç okur ve hemen siler (en çok 10 dk geçerli).
   Eski #tutar bağlantıları geçiş süresince okunur ve okunur okunmaz adres satırından temizlenir. Veri sunucuya, analitiğe veya üçüncü tarafa gitmez. */
HM.aktarGonder=function(a,veri){if(!a)return;a._aktar=veri||null;if(a._aktarBagli)return;a._aktarBagli=1;
 a.addEventListener('click',function(){try{if(a._aktar)sessionStorage.setItem('hm-aktar',JSON.stringify({yol:a.pathname,v:a._aktar,t:Date.now()}));else sessionStorage.removeItem('hm-aktar')}catch(e){}})};
HM.aktarAl=function(anahtarlar){var v=null;
 try{var s=sessionStorage.getItem('hm-aktar');if(s){sessionStorage.removeItem('hm-aktar');var o=JSON.parse(s);if(o&&o.yol===location.pathname&&Date.now()-o.t<600000&&o.v)v=o.v}}catch(e){}
 if(location.hash.length>1){var h=location.hash.slice(1).split('&').reduce(function(o,p){var x=p.split('=');try{o[x[0]]=decodeURIComponent(x[1]||'')}catch(e){o[x[0]]=''}return o},{});
  if(anahtarlar.some(function(k){return k in h})){if(!v){v={};anahtarlar.forEach(function(k){if(h[k])v[k]=h[k]})}
   try{history.replaceState(history.state,'',location.pathname+location.search)}catch(e){}}}
 return v};
