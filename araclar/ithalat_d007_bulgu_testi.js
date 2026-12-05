// SNS-D007-R01 bulgu testi (06.12.2026): mevcut ithalat aracının davranışını ölçer, araçta değişiklik yapmaz.
// Çalıştırma: depo kökünde site derlenmiş ve yerel sunucu açıkken (python3 -m http.server 8765)
//   NODE_PATH=$(npm root -g) node araclar/ithalat_d007_bulgu_testi.js
const { chromium } = require('playwright');
const URL='http://localhost:8765/hesaplama-merkezi/ithalat-maliyeti/';
(async()=>{const b=await chromium.launch(); const sonuc={};
async function sayfa(hash){const p=await b.newPage(); await p.route(/metricool|cloudflareinsights/,r=>r.abort());
 await p.goto(URL+(hash||''),{waitUntil:'networkidle'}); await p.waitForTimeout(300); return p;}
async function doldur(p,v){for(const [k,x] of Object.entries(v)){await p.fill('#'+k,x); } await p.waitForTimeout(150);}
const oku=p=>p.evaluate(()=>({vergi:document.getElementById('r-vergi').textContent,mal:document.getElementById('r-mal').textContent,birim:document.getElementById('r-birim').textContent}));
const temel={'i-kur':'50,0000','i-fob':'1000','i-nav':'0','i-sig':'0','i-mik':'1','i-gv':'0','i-igv':'0','i-otv':'0','i-harc':'0','i-once':'0','i-sonra':'0'};
// D007-13: CIF aktarımından sonra navlun girilirse tekrar eklenir mi
{const p=await sayfa('#cif=1000&pb=USD'); await doldur(p,{'i-kur':'50,0000','i-nav':'100'}); const r=await oku(p);
 const not=await p.evaluate(()=>{const a=document.getElementById('i-aktar');return a&&!a.hidden}); sonuc['D007-13']={aktarimNotu:not, navlunEklendi:r.mal, beklenenCIFyalniz:'50.000,00 TL'}; await p.close();}
// D007-14: negatif girdi
{const p=await sayfa(); await doldur(p,{...temel,'i-fob':'-1000'}); const a=await oku(p); await doldur(p,{'i-fob':'1000','i-sonra':'-5000'}); const c=await oku(p);
 sonuc['D007-14']={negatifFOB:a.mal, negatifGider:c.mal}; await p.close();}
// D007-15: kısmen geçersiz sayı
{const p=await sayfa(); await doldur(p,{...temel,'i-fob':'1000abc'}); sonuc['D007-15']={'1000abc':(await oku(p)).mal}; await p.close();}
// D007-16: biçim karışması
{const p=await sayfa(); const r={}; for(const v of ['1.500','1.5','1,500','1500.50','1.500,50']){await doldur(p,{...temel,'i-fob':v}); r[v]=(await oku(p)).mal;} sonuc['D007-16']=r; await p.close();}
// D007-19: KDV seçenekleri
{const p=await sayfa(); sonuc['D007-19']=await p.evaluate(()=>[...document.getElementById('i-kdv').options].map(o=>o.value+'='+o.text)); await p.close();}
// D007-20: kur tarihi gösterimi/kontrolü
{const p=await sayfa(); sonuc['D007-20']=await p.evaluate(()=>{const t=document.body.innerText; const m=t.match(/(\d{2}\.\d{2}\.\d{4})[^\n]{0,40}/g); return {kurNotu:(document.querySelector('label[for="i-kur"]')||{}).innerText, tarihIzleri:(m||[]).slice(0,4)}}); await p.close();}
// D007-21: örnek düğmesi tercihleri sıfırlıyor mu
{const p=await sayfa(); await p.selectOption('#i-kdv','10'); await p.selectOption('#i-indir',{index:1}); await p.selectOption('#i-pb','EUR'); await p.fill('#i-kur','99,0000'); await p.fill('#i-gtip','8501');
 await p.click('#i-ornek'); await p.waitForTimeout(200);
 sonuc['D007-21']=await p.evaluate(()=>({kdv:i('i-kdv'),indir:i('i-indir'),pb:i('i-pb'),kur:i('i-kur'),gtip:i('i-gtip')}).valueOf()).catch(async()=>await p.evaluate(()=>{const g=x=>document.getElementById(x).value;return {kdv:g('i-kdv'),indir:g('i-indir'),pb:g('i-pb'),kur:g('i-kur'),gtip:g('i-gtip')}})); await p.close();}
// D007-22: temizle
{const p=await sayfa(); await p.click('#i-ornek'); await p.fill('#i-gtip','8501'); await p.click('#i-temizle'); await p.waitForTimeout(200);
 sonuc['D007-22']=await p.evaluate(()=>{const g=x=>document.getElementById(x).value;return {tanim:g('i-tanim'),gtip:g('i-gtip'),mense:g('i-mense'),bir:g('i-bir'),kur:g('i-kur'),kdv:g('i-kdv'),indir:g('i-indir'),fob:g('i-fob')}}); await p.close();}
// Regresyon S1
{const p=await sayfa(); await p.click('#i-ornek'); await p.fill('#i-kur','50,8999'); await p.waitForTimeout(200); sonuc['Regresyon-S1']=await oku(p); await p.close();}
console.log(JSON.stringify(sonuc,null,1)); await b.close();})();
