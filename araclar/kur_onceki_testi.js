// Önceki iş günü verisi ile A1 Plus kur bandı uyumu (SNS-MASTER-R04 madde 2). Kullanım (depo kökünde, yerel sunucu 8765 açıkken): node araclar/kur_onceki_testi.js
const {chromium}=require('playwright');const fs=require('fs');
const K=JSON.parse(fs.readFileSync('kurlar.json','utf8'));
(async()=>{const b=await chromium.launch();let hata=0;const ok=(a,k,x='')=>{hata+=!k;console.log((k?'TAMAM ':'HATA  ')+a+(x?' · '+x:''))};
 // statik HTML (JS çalıştırmayan okuyucu)
 const ham=fs.readFileSync('index.html','utf8');
 ok('statik HTML: bülten tarihi '+K.tarih, ham.includes('data-tarih="'+K.tarih+'"'));
 ok('statik HTML: önceki iş günü notu '+K.onceki.tarih, ham.includes(K.onceki.tarih));
 ok('statik HTML: değişim okları var', (ham.match(/class="fb-d [ysa]"/g)||[]).length>0);
 const sen=async(ad,veri,beklenen)=>{const p=await b.newPage({viewport:{width:1366,height:900}});
  await p.route(/metricool|cloudflareinsights/,r=>r.abort());
  await p.route(/\/kurlar\.json/,r=>r.fulfill({contentType:'application/json',body:JSON.stringify(veri)}));
  await p.goto('http://localhost:8765/',{waitUntil:'networkidle'});await p.waitForTimeout(500);
  const r=await p.evaluate(()=>{const fb=document.querySelector('.fb');const li=fb.querySelector('.fb-seri li');
   return {d:fb.querySelectorAll('.fb-seri')[0].querySelectorAll('.fb-d').length,usd:li?li.textContent:'',
    not:(()=>{const n=fb.querySelector('.fb-not');return n?getComputedStyle(n).display:'yok'})(),eski:fb.querySelector('.fb-et').classList.contains('eski'),t:fb.querySelector('.fb-et time').textContent}});
  beklenen(r);await p.close();};
 const yz=((+K.kurlar.USD/+K.onceki.kurlar.USD-1)*100);
 await sen('gerçek veri',K,r=>{ok('JS: önceki bülten varken 12 kalemde değişim',r.d===12,JSON.stringify(r));
   ok('JS: USD yüzdesi doğru ('+yz.toFixed(2)+')',r.usd.replace(/,/g,'.').includes(Math.abs(yz).toFixed(2)),r.usd);ok('JS: "önceki iş günü" notu görünür',r.not!=='none');ok('JS: güncellik uyarısı yok',!r.eski)});
 const a=JSON.parse(JSON.stringify(K));delete a.onceki;
 await sen('önceki yok',a,r=>{ok('JS: önceki yoksa değişim gösterilmez',r.d===0,JSON.stringify(r));ok('JS: önceki yoksa not gizli',r.not==='none')});
 const c=JSON.parse(JSON.stringify(K));c.onceki.tarih=K.tarih;
 await sen('aynı gün',c,r=>ok('JS: önceki tarihi = bülten tarihi ise değişim yok',r.d===0,JSON.stringify(r)));
 const d=JSON.parse(JSON.stringify(K));d.onceki.kurlar.USD='';
 await sen('eksik kalem',d,r=>ok('JS: eksik kalemde yalnız o kalemin değişimi gizlenir',r.d===11,JSON.stringify(r)));
 const e=JSON.parse(JSON.stringify(K));e.tarih='01.12.2026';e.onceki.tarih='30.11.2026';
 await sen('eski veri',e,r=>ok('JS: 2+ TCMB iş günü eski bültende "güncel değil" uyarısı (SNS-UI-005)',r.eski,r.t));
 await b.close();console.log('HATA SAYISI',hata);process.exit(hata?1:0)})();
