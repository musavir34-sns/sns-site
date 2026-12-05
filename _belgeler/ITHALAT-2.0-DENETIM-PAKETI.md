# SNS İthalat Maliyeti 2.0 · Bağımsız denetim paketi (SNS-D003 + SNS-D007)

> Hazırlayan: Claude · 06.12.2026
> Durum: **Plan ve denetim paketi. Canlı hesap motorunda hiçbir değişiklik yapılmadı.** Denetim ve Serdar Bey onayı tamamlanmadan motora müdahale edilmeyecek.
> Önceki döküm: `_belgeler/ITHALAT-MALIYETI-DENETIM.md` (05.12.2026). Bu paket onu kapsar ve 2.0 önerilerini ekler.
> İşaretler: **[mevcut]** bugünkü araç · **[öneri]** 2.0 önerisi · **[açık]** mevzuatça kesinleşmemiş (§15)

## 1. Mevcut aracın canlı URL'si

- Araç: https://snsdanismanlik.com.tr/hesaplama-merkezi/ithalat-maliyeti/
- Kaynak dosya (depo): `kaynak/hesap/ithalat.html`; son kod değişikliği commit `41dde83`
- Ortak yardımcılar: `kaynak/hesap/_ortak.js`
- Kur verisi: `/kurlar.json` (TCMB; iş günleri 15:50'de güncellenir)
- Bağlantılı araçlar:
  - FOB · CFR · CIF → `#cif=` ile mal bedeli alanına aktarım
  - Kâr marjı ← `#maliyet=` ile birim maliyet aktarımı

## 2. Mevcut hesaplama motorunun eksiksiz kaynak kodu [mevcut]

### 2.0 Girdi alanları

| # | Alan (sayfadaki etiket) | Kod | Not |
|---|---|---|---|
| 1 | Eşyanın tanımı | `i-tanim` | Bilgi amaçlı, PDF'te görünür; hesaba girmez |
| 2 | GTİP | `i-gtip` | Bilgi amaçlı; oran sorgusu yapılmaz |
| 3 | Menşe ülke | `i-mense` | Bilgi amaçlı; tercihli menşe mantığı yok |
| 4 | Para birimi | `i-pb` | Para birimi (navlun ve sigorta aynı para biriminde kabul edilir) |
| 5 | Kur (TL) · TCMB döviz satış | `i-kur` | Varsayılan: sitedeki `kurlar.json` TCMB döviz satış kuru (iş günleri 15:50 güncellenir); kullanıcı değiştirebilir |
| 6 | Mal bedeli (FOB) | `i-fob` | Mal bedeli; FOB · CFR · CIF aracından CIF aktarılırsa buraya gelir |
| 7 | Navlun | `i-nav` | Giriş yerine kadar navlun |
| 8 | Sigorta | `i-sig` | Sigorta tutarı (oran girilmez) |
| 9 | Miktar ve birim (birim maliyet için) | `i-mik / i-bir` | Birim maliyet için miktar ve birim adı |
| 10 | Gümrük vergisi (%) | `i-gv` | Yüzde; maktu GV desteklenmez |
| 11 | İlave gümrük vergisi (%) | `i-igv` | Yüzde; gümrük kıymeti üzerinden |
| 12 | ÖTV (%) · oransal ise | `i-otv` | Yüzde, oransal ÖTV; maktu ÖTV desteklenmez |
| 13 | KDV oranı | `i-kdv` | Seçenekler: %20, %10, %1, %0/istisna |
| 14 | Diğer vergi, resim ve harçlar (TL) | `i-harc` | TL; damga vergisi, KKDF, EMY, damping vb. elle |
| 15 | Beyanname öncesi giderler (TL) | `i-once` | TL; antrepo, ardiye vb. beyanname tescilinden önceki giderler |
| 16 | Gümrük müşavirliği, liman, yurt içi nakliye (TL, KDV hariç) | `i-sonra` | TL, KDV hariç; gümrük müşavirliği, liman, yurt içi nakliye |
| 17 | İthalatta ödenen KDV | `i-indir` | İndirilebilir (KDV mükellefi) / İndirilemez, maliyete eklenir |

### 2.1 Hesap motoru (`kaynak/hesap/ithalat.html` içindeki betiğin tamamı)

```javascript
(function(){var S=HM.sayi,F=HM.f,el=function(i){return document.getElementById(i)};el('i-pb').innerHTML=HM.pbSecenek('USD');var K={},kurElle=false;
 var ALAN=['i-fob','i-nav','i-sig','i-mik','i-gv','i-igv','i-otv','i-harc','i-once','i-sonra'];
 function z(v){return isFinite(v)?v:0}
 function kurYaz(){if(kurElle)return;var k=+((K.satis||{})[el('i-pb').value]||0);el('i-kur').value=k?F(k,4):''}
 function hes(){var kur=S(el('i-kur').value),fob=z(S(el('i-fob').value)),nv=z(S(el('i-nav').value)),sg=z(S(el('i-sig').value)),pb=el('i-pb').value;
  var cifD=fob+nv+sg,gk=cifD*kur;var gv=gk*z(S(el('i-gv').value))/100,igv=gk*z(S(el('i-igv').value))/100,harc=z(S(el('i-harc').value)),once=z(S(el('i-once').value)),sonra=z(S(el('i-sonra').value));
  var otvM=gk+gv+igv+harc+once,otv=otvM*z(S(el('i-otv').value))/100,kdvM=otvM+otv,kdvO=+el('i-kdv').value,kdv=kdvM*kdvO/100,indir=el('i-indir').value==='1';
  var vergi=gv+igv+otv+harc+kdv,mal=gk+gv+igv+otv+harc+once+sonra+(indir?0:kdv),mik=S(el('i-mik').value),bir=el('i-bir').value||'birim';
  var ok=cifD>0&&kur>0;function tl(v){return ok?F(v)+' TL':'–'}
  var satir=[['Mal bedeli (FOB)',F(fob)+' '+pb,''],['Navlun',F(nv)+' '+pb,''],['Sigorta',F(sg)+' '+pb,''],['CIF',F(cifD)+' '+pb,'b'],['Kur',ok?F(kur,4)+' TL':'–',''],['Gümrük kıymeti',tl(gk),'b'],
   ['Gümrük vergisi',tl(gv),''],['İlave gümrük vergisi',tl(igv),''],['Diğer vergi, resim ve harçlar',tl(harc),''],['Beyanname öncesi giderler',tl(once),''],['ÖTV matrahı',tl(otvM),'k'],['ÖTV',tl(otv),''],['KDV matrahı',tl(kdvM),'k'],['KDV (%'+kdvO+')',tl(kdv),''],['Gümrükleme sonrası masraflar',tl(sonra),'']];
  el('i-dokum').innerHTML=satir.map(function(s){return '<tr><td style="'+(s[2]==='b'?'font-weight:600':s[2]==='k'?'color:#666C72':'')+'">'+s[0]+'</td><td class="sag" style="'+(s[2]==='b'?'font-weight:600':s[2]==='k'?'color:#666C72':'')+'">'+s[1]+'</td></tr>'}).join('');
  el('r-vergi').textContent=tl(vergi);el('r-mal').textContent=tl(mal);el('r-mal2').textContent=ok?(indir?'KDV hariç · ':'KDV dahil · ')+'≈ '+F(mal/kur)+' '+pb:'';
  el('r-birim').textContent=ok&&mik>0?F(mal/mik)+' TL':'–';el('i-kar').href='/hesaplama-merkezi/kar-marji/'+(ok&&mik>0?'#maliyet='+(mal/mik).toFixed(2)+'&pb=TL':'');el('r-birim2').textContent=ok&&mik>0?'1 '+bir+' · ≈ '+F(mal/mik/kur,4)+' '+pb+' · CIF\'e göre ×'+F(mal/gk,3):'Miktar girilirse hesaplanır';}
 ALAN.concat(['i-bir']).forEach(function(i){el(i).addEventListener('input',hes)});['i-kdv','i-indir'].forEach(function(i){el(i).addEventListener('change',hes)});
 el('i-kur').addEventListener('input',function(){kurElle=true;hes()});el('i-pb').addEventListener('change',function(){kurElle=false;kurYaz();hes()});
 el('i-ornek').addEventListener('click',function(){var v={'i-fob':'100.000','i-nav':'4.500','i-sig':'340','i-mik':'1.000','i-gv':'6,5','i-igv':'10','i-otv':'0','i-harc':'0','i-once':'0','i-sonra':'35.000'};Object.keys(v).forEach(function(k){el(k).value=v[k]});el('i-bir').value='adet';el('i-tanim').value='Örnek: endüstriyel bağlantı elemanı';el('i-mense').value='Çin';hes()});
 el('i-temizle').addEventListener('click',function(){ALAN.forEach(function(i){el(i).value=''});hes()});
 el('i-pdf').addEventListener('click',function(){HM.pdf('İthalat maliyeti')});
 var h=location.hash.slice(1).split('&').reduce(function(o,p){var a=p.split('=');o[a[0]]=a[1];return o},{});
 if(h.cif){el('i-fob').value=F(+h.cif);if(h.pb)el('i-pb').value=h.pb;var a=el('i-aktar');a.hidden=false;a.textContent='FOB · CFR · CIF aracından gelen CIF kıymeti mal bedeli alanına aktarıldı; navlun ve sigorta bu tutara dahildir, ayrıca girmeyin.'}
 HM.kurlar().then(function(k){K=k;kurYaz();hes()});hes();})();
```

### 2.2 Ortak yardımcılar (`kaynak/hesap/_ortak.js`, tamamı)

```javascript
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
```

Sayı biçimi: `HM.sayi` Türkçe biçimi okur ("1.234,56" ve "1234,56"). `HM.f` iki ondalıkla gösterir.

## 3. Kullanılan formüller ve hesaplama sırası [mevcut]

### 3.1 Hesaplama formülleri (koddaki sırayla)

| Adım | Formül | Kod değişkeni |
|---|---|---|
| CIF (döviz) | mal bedeli + navlun + sigorta | `cifD=fob+nv+sg` |
| Gümrük kıymeti (TL) | CIF × kur | `gk=cifD*kur` |
| Gümrük vergisi | gümrük kıymeti × GV % | `gv=gk*GV/100` |
| İlave gümrük vergisi | gümrük kıymeti × İGV % | `igv=gk*IGV/100` |
| ÖTV matrahı | gümrük kıymeti + GV + İGV + diğer vergi/harç + beyanname öncesi giderler | `otvM=gk+gv+igv+harc+once` |
| ÖTV | ÖTV matrahı × ÖTV % | `otv=otvM*OTV/100` |
| KDV matrahı | ÖTV matrahı + ÖTV | `kdvM=otvM+otv` |
| KDV | KDV matrahı × KDV % | `kdv=kdvM*kdvO/100` |
| Gümrüğe ödenecek vergiler | GV + İGV + ÖTV + diğer vergi/harç + KDV | `vergi=gv+igv+otv+harc+kdv` |
| Toplam maliyet | gümrük kıymeti + GV + İGV + ÖTV + harç + öncesi + sonrası giderler (+ KDV, indirilemiyorsa) | `mal=gk+gv+igv+otv+harc+once+sonra+(indir?0:kdv)` |
| Birim maliyet | toplam maliyet ÷ miktar | `mal/mik` |
| Döviz karşılığı | toplam maliyet ÷ kur | `mal/kur` |
| CIF'e göre çarpan | toplam maliyet ÷ gümrük kıymeti | `mal/gk` |

Yuvarlama yapılmaz; tüm ara değerler tam hassasiyetle taşınır, ekranda 2 ondalık (kur 4 ondalık) gösterilir.

### 3.2 Vergi bazında mantık

- **Gümrük vergisi (GV):** oran kullanıcıdan; matrah gümrük kıymeti (CIF × kur). Tercihli menşe (AB, STA, A.TR/EUR.1) için ayrı mantık yok; kullanıcı ilgili oranı girer.
- **İlave gümrük vergisi (İGV):** oran kullanıcıdan; matrah gümrük kıymeti. Menşe bazlı muafiyet mantığı yok.
- **ÖTV:** yalnız oransal ÖTV; matrah KDV Kanunu md. 21'e göre belirlenen matrahın ÖTV ve KDV hariç hâli (ÖTVK md. 11) kabul edildi: gümrük kıymeti + GV + İGV + diğer vergi/harç + beyanname öncesi giderler. Maktu ÖTV alanı yok.
- **KDV:** matrah = ÖTV matrahı + ÖTV (KDVK md. 21: gümrük vergisi matrahı, ithalat sırasında ödenen vergi, resim, harç ve paylar, beyannameye kadar yapılan diğer giderler ve kur farkları). Oran seçimi kullanıcıda. İndirilebilir seçilirse maliyete girmez, yalnız "gümrüğe ödenecek" toplamında görünür.
- **KKDF:** araçta **ayrı alan ve hesap yok**. Kullanıcı tutarı TL olarak "diğer vergi, resim ve harçlar" alanına girerse KDV matrahına ve maliyete dahil olur. Oran, ödeme şekline göre uygulanma ve matrah denetimi istenir (SNS-D003).
- **Damga vergisi, ek mali yükümlülük (EMY), damping/telafi vergileri, gözetim farkı:** ayrı alan yok; "diğer vergi, resim ve harçlar" alanına TL olarak eklenmesi öneriliyor (sayfadaki not). Gözetim, vergi değil kıymet konusu olduğu için ayrıca değerlendirilmelidir (uyarı metninde).

### 3.3 Gümrük kıymeti ve KDV matrahı bileşenleri

| Bileşen | Gümrük kıymetine | ÖTV matrahına | KDV matrahına | Maliyete |
|---|---|---|---|---|
| Mal bedeli (FOB) | ✓ | ✓ (kıymet içinde) | ✓ | ✓ |
| Navlun (giriş yerine kadar) | ✓ | ✓ | ✓ | ✓ |
| Sigorta | ✓ | ✓ | ✓ | ✓ |
| Gümrük vergisi | – | ✓ | ✓ | ✓ |
| İGV | – | ✓ | ✓ | ✓ |
| Diğer vergi, resim, harç (KKDF, damga, EMY vb. elle) | – | ✓ | ✓ | ✓ |
| Beyanname öncesi giderler (antrepo, ardiye) | – | ✓ | ✓ | ✓ |
| ÖTV | – | – | ✓ | ✓ |
| KDV | – | – | – | yalnız indirilemiyorsa |
| Beyanname sonrası giderler (müşavirlik, liman, nakliye) | – | – | – | ✓ (KDV'siz) |

Kıymete eklenmesi gereken diğer unsurlar (komisyon, ambalaj, royalti/lisans, yardımlar, sonraki satış hasılatı payı) ve indirilebilecek unsurlar (Türkiye içi taşıma vb.) araçta yok.

## 4. Tespit edilen 12 eksiklik [mevcut]

1. **KKDF** ayrı alan değil; ödeme şekline (peşin, akreditif, kabul kredili, vesaik/mal mukabili) göre uygulanıp uygulanmadığı ve oranı araçta yok.
2. **Kur:** gümrük kıymetinin TL'ye çevrilmesinde hangi günün TCMB satış kurunun kullanıldığı (tescil tarihi / önceki iş günü ilanı) açıklanmıyor; araç sitedeki son kuru getiriyor.
3. **Navlun ve sigorta** mal bedeliyle aynı para biriminde varsayılıyor; farklı dövizli navlun girilemiyor.
4. **Sigorta bilinmiyorsa** uygulanacak yöntem (varsa idari oran) araçta yok; alan boş bırakılırsa 0 alınıyor.
5. **Maktu vergiler** (GV, ÖTV) yok; "diğer" alanına girilen maktu ÖTV teknik olarak ÖTV matrahına da ekleniyor (ÖTV oranı 0 ise etkisiz, oransal ve maktu birlikteyse hatalı olur).
6. **İGV ve GV** menşe ve tercihli rejim mantığı içermiyor; doğruluk kullanıcının girdiği orana bağlı.
7. **Kur farkları** KDV matrahına ayrı kalem olarak eklenmiyor.
8. **Beyanname sonrası giderler** KDV hariç girilip KDV'si maliyete hiç eklenmiyor (indirilebilir varsayımı); KDV indirilemez seçeneği yalnız ithalat KDV'sine uygulanıyor.
9. **Yuvarlama** yok; beyannamede kalem bazında yuvarlama farkı olabilir.
10. **Tek kalem** varsayımı; çok kalemli faturada navlun/sigorta dağıtımı yok.
11. Sayfadaki uyarı "ek mali yükümlülük" diyor; ilave gümrük vergisi ile EMY ayrımının güncel mevzuattaki adlandırması denetlenmeli.
12. Kaynak listesinde İthalat Rejimi Kararı, KKDF mevzuatı (BKK 88/12944 ve ilgili kararlar), Damga Vergisi Kanunu ve TARA bağlantısının resmî dayanağı yok.

## 5. Mevcut mevzuat dayanakları, madde numaraları ve kaynak bağlantıları

### 5.1 Sayfada bugün gösterilenler [mevcut]

| Dayanak | Madde | Araçtaki kullanımı | Bağlantı |
|---|---|---|---|
| 4458 sayılı Gümrük Kanunu | md. 27 | Giriş yerine kadar nakliye ve sigorta kıymete eklenir | https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=4458&MevzuatTur=1&MevzuatTertip=5 |
| Gümrük Yönetmeliği | md. 45/e | Aynı | Madde numarası denetlenecek [açık] |
| 3065 sayılı KDV Kanunu | md. 21 | İthalatta KDV matrahı | https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=3065&MevzuatTur=1&MevzuatTertip=5 |
| 4760 sayılı ÖTV Kanunu | md. 11 | İthalatta ÖTV matrahı (KDV matrahının ÖTV ve KDV hariç hâli) | https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=4760&MevzuatTur=1&MevzuatTertip=5 |
| T.C. Ticaret Bakanlığı | — | Kıymetin TL'ye çevrilmesinde TCMB döviz satış kuru | Dayanak maddesi denetlenecek [açık] |
| Ticaret Bakanlığı TARA | — | Oran sorgulama (kullanıcıya yönlendirme) | https://uygulama.gtb.gov.tr/Tara/ |

### 5.2 2.0 için eklenecek dayanaklar [öneri]

Bağlantılardan mevzuat.gov.tr adresleri 06.12.2026'da açılarak kontrol edildi.

| Dayanak | Madde | Konu | Kaynak / durum |
|---|---|---|---|
| 88/12944 sayılı KKDF Kararı ve KKDF Tebliği | Karar md. 3/d; Tebliğ md. 2 | Kabul kredili, vadeli akreditif ve mal mukabili ithalatta %6 KKDF; peşinde bedelin gümrük yükümlülüğü başlamadan transferi | İkincil kaynaklar (GİB özelgesi aktarımı, muhasebenews; hukukcularevi). Resmî metin teyidi gerekli [açık] |
| 488 sayılı Damga Vergisi Kanunu, (1) sayılı tablo | Gümrük idarelerine verilen beyannameler | Maktu damga vergisi (2026: 1.605,80 TL) | https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=488&MevzuatTur=1&MevzuatTertip=5 ; 71 Seri No.lu DV Genel Tebliği, RG 31.12.2025, 33124 (5. mük.). Tablodaki bölüm numarası [açık] |
| İthalat Rejimi Kararı (yıllık) ve ekleri | — | GV, İGV/EMY oranları ve maktu tutarlar | Yıllık karar ve ekleri; TARA |
| İthalatta gözetim tebliğleri | ör. 2026/39 (RG 11.07.2026) | Gözetim belgesi | https://www.resmigazete.gov.tr/eskiler/2026/07/20260711-42.htm |
| Damping, telafi, korunma tebliğleri | Eşyaya/menşeye özel | Ek vergiler | Tebliğ bazında |
| 7846 sayılı Cumhurbaşkanı Kararı; 57 Seri No.lu KDV Genel Tebliği | — | İndirimi kabul edilmeyen KDV, bildirim | İkincil kaynak (Andersen sirküleri); kapsam [açık] |
| KDVK md. 29/1-c | — | İthalde ödenen KDV'nin indirimi | 3065 sayılı Kanun (yukarıdaki bağlantı) |

## 6. Kullanılan vergi oranları, sabit değerler ve varsayımlar [mevcut]

| Unsur | Bugünkü değer / davranış |
|---|---|
| GV, İGV, ÖTV oranları | Kullanıcı girer; varsayılan yok (örnek veride GV %6,5, İGV %10, ÖTV %0) |
| KDV oranı | Seçenekler: %20, %10, %1, %0/istisna |
| Kur | `/kurlar.json` TCMB döviz satış; kullanıcı elle değiştirirse otomatik güncelleme durur. Para birimi değişirse yeniden otomatik |
| Para birimleri | USD, EUR, GBP, CNY, CHF, JPY, RUB, QAR, AED, SAR (`HM.PB`) |
| Navlun ve sigorta | Mal bedeliyle aynı para birimi varsayılır |
| Sigorta | Tutar olarak girilir; boşsa 0 |
| Diğer vergi/harç, beyanname öncesi giderler, sonrası giderler | TL; sonrası giderler KDV hariç girilir ve KDV'leri hesaba katılmaz (indirilebilir varsayımı) |
| İthalat KDV'si | "İndirilebilir" seçilirse maliyete girmez; "indirilemez" seçilirse maliyete eklenir |
| Yuvarlama | Yok. Ekranda TL 2, kur 4 ondalık |
| Örnek veri (`Örnek` düğmesi) | FOB 100.000, navlun 4.500, sigorta 340, miktar 1.000 adet, GV 6,5, İGV 10, ÖTV 0, harç 0, öncesi 0, sonrası 35.000 TL, menşe Çin |
| Geçerlilik | Mal bedeli + navlun + sigorta > 0 ve kur > 0 değilse sonuç "–" |

### 6.1 Menşe ve GTİP

- GTİP ve menşe alanları yalnızca bilgi amaçlıdır; hesaba girmez, doğrulama yapılmaz, oran getirmez.
- Kullanıcı Ticaret Bakanlığı TARA tarife sorgulama sisteminden veya gümrük müşavirinden oranları alıp girer (sayfadaki not).
- Tercihli menşe belgeleri, İGV muafiyet listeleri, gözetim ve damping önlemleri araçta otomatik değildir.

### 6.2 Dahil edilmeyen vergi ve masraflar

- KKDF (ayrı alan yok; elle "diğer" alanına)
- Damga vergisi (beyanname), EMY, damping, telafi vergisi, korunma önlemi (elle "diğer" alanına)
- Maktu GV ve maktu ÖTV
- Gözetim uygulaması (asgari kıymet)
- Antrepo dışında rejim maliyetleri, teminat masrafları, akreditif ve banka masrafları
- Beyanname sonrası giderlerin KDV'si (indirilebilir varsayılır, maliyete girmez)
- Kur farkları (KDVK 21'de matraha dahil; araçta ayrı alan yok)
- Gümrük kıymetine eklenecek/indirilecek düzeltmeler (bölüm 5 sonu)

## 7. Mevcut test senaryoları ve sonuçları [mevcut]

### 7.1 Test senaryoları ve sonuçlar

Tüm senaryolar sitedeki araçta (yerel kopya, 05.12.2026) Playwright ile çalıştırıldı, kur 50,8999 TL (04.12.2026 TCMB USD satış) sabitlendi. Ayrıca aynı formüller bağımsız Python hesabıyla yeniden hesaplandı; **beş senaryonun tamamında sonuçlar kuruşu kuruşuna aynı**. Ortak girdiler (S1 örnek veri): FOB 100.000 USD, navlun 4.500, sigorta 340, miktar 1.000 adet, GV %6,5, İGV %10, ÖTV %0, KDV %20 indirilebilir, diğer 0, öncesi 0, sonrası 35.000 TL.

| Senaryo | Değişen girdi | Gümrüğe ödenecek vergiler | Toplam maliyet | Birim maliyet |
|---|---|---|---|---|
| S1 Örnek veri (sitedeki) | `—` | 2.123.865,52 TL | 6.251.842,53 TL | 6.251,84 TL |
| S2 KDV indirilemez | `i-indir=0` | 2.123.865,52 TL | 7.495.211,03 TL | 7.495,21 TL |
| S3 ÖTV %20 + harç 5.000 TL + beyanname öncesi 10.000 TL | `i-otv=20, i-harc=5.000, i-once=10.000` | 3.627.507,72 TL | 7.513.211,03 TL | 7.513,21 TL |
| S4 KDV %10, GV %0, İGV %0 (tercihli menşe varsayımı) | `i-kdv=10, i-gv=0, i-igv=0` | 533.634,55 TL | 5.371.345,52 TL | 5.371,35 TL |
| S5 Mal bedeli 0 (sınır) | `i-fob=0, i-nav=0, i-sig=0` | – | – | – |

S1 ayrıntılı döküm (ekrandaki tablo):

| Kalem | Tutar |
|---|---|
| Mal bedeli (FOB) | 100.000,00 USD |
| Navlun | 4.500,00 USD |
| Sigorta | 340,00 USD |
| CIF | 104.840,00 USD |
| Kur | 50,8999 TL |
| Gümrük kıymeti | 5.336.345,52 TL |
| Gümrük vergisi | 346.862,46 TL |
| İlave gümrük vergisi | 533.634,55 TL |
| Diğer vergi, resim ve harçlar | 0,00 TL |
| Beyanname öncesi giderler | 0,00 TL |
| ÖTV matrahı | 6.216.842,53 TL |
| ÖTV | 0,00 TL |
| KDV matrahı | 6.216.842,53 TL |
| KDV (%20) | 1.243.368,51 TL |
| Gümrükleme sonrası masraflar | 35.000,00 TL |

S3 ayrıntılı döküm:

| Kalem | Tutar |
|---|---|
| Mal bedeli (FOB) | 100.000,00 USD |
| Navlun | 4.500,00 USD |
| Sigorta | 340,00 USD |
| CIF | 104.840,00 USD |
| Kur | 50,8999 TL |
| Gümrük kıymeti | 5.336.345,52 TL |
| Gümrük vergisi | 346.862,46 TL |
| İlave gümrük vergisi | 533.634,55 TL |
| Diğer vergi, resim ve harçlar | 5.000,00 TL |
| Beyanname öncesi giderler | 10.000,00 TL |
| ÖTV matrahı | 6.231.842,53 TL |
| ÖTV | 1.246.368,51 TL |
| KDV matrahı | 7.478.211,03 TL |
| KDV (%20) | 1.495.642,21 TL |
| Gümrükleme sonrası masraflar | 35.000,00 TL |

`_belgeler/HESAPLAMA-TESTLERI.md` dosyasındaki otomatik döküm S1 ile aynıdır.

## 8. Önerilen 2.0 hesaplama mimarisi

**İlke:** Hesap motoru arayüzden ayrılır.
- Motor saf bir fonksiyondur: `hesapla(girdi, parametreler) → sonuç`. Tarayıcıya ve sayfaya bağımlı değildir.
- Aynı motor üç yerde kullanılır: sayfa, otomatik testler (Node) ve Excel/PDF raporu.
- Bağımsız bir Python ikizi ile her sürümde test vektörleri karşılaştırılır.

**Katmanlar (hesap sırası):**
1. **Girdi normalizasyonu:** kalem listesi; her tutar için para birimi ve kur kaynağı (TCMB döviz satış, tescil tarihi kuru, elle). Sayı ve biçim kontrolü.
2. **Kalem kıymeti:** kalem bedeli (fatura) + dağıtılan navlun + dağıtılan sigorta + kıymete eklenecek diğer unsurlar (komisyon, ambalaj, royalti; profesyonel mod) − indirilecek unsurlar (Türkiye içi taşıma vb.). Sonuç kalem bazında TL gümrük kıymetidir.
3. **Gözetim kontrolü (bilgi):** girilen birim kıymet, gözetim birim kıymetinin altındaysa uyarı. Gözetim kıymetinin matraha etkisi §15'te açık; kesinleşmeden hesaba katılmaz.
4. **Gümrük vergileri, kalem bazında:**
   - GV: oransal ve/veya maktu (birim başına).
   - İGV/EMY: oransal ve/veya maktu.
   - Ticaret politikası önlemleri (damping, telafi, korunma): oransal (kıymet üzerinden), maktu (birim/kg) ya da asgari tutarlı.
5. **Beyanname bazlı yükler (kalemlere dağıtılmaz, toplamda gösterilir):**
   - damga vergisi (maktu, beyanname başına)
   - KKDF (ödeme şekline bağlı; matrahı §11)
   - beyanname öncesi giderler (antrepo, ardiye)
6. **ÖTV:** kalem bazında oransal, maktu ya da "oransal ama asgari maktu tutardan az olamaz" yapısı. Matrah: KDVK 21'e göre belirlenen matrahtan ÖTV ve KDV düşülmüş tutar (ÖTVK md. 11, mevcut uygulama).
7. **KDV matrahı ve KDV:** kalem kıymeti + kalemin vergileri + dağıtılan beyanname bazlı yükler + ÖTV + tescile kadar yapılan diğer giderler ve kur farkları (KDVK md. 21). KDV oranı kalem bazında.
8. **Üç ayrı sonuç görünümü (§12):** gümrüğe ödenecek tutar, toplam nakit çıkışı, gerçek maliyet.
9. **Birim maliyet:** kalem bazında ve toplamda; birim, kg veya adet.

**Parametre dosyası (`ithalat-parametre.json`):** yıl bazında damga vergisi maktu tutarı, KKDF oranları ve kapsam, KDV oran seçenekleri. Her değerin yanında kaynak (RG tarihi/sayısı, madde), yürürlük tarihi ve son kontrol tarihi yazılır. Yıl değişiminde motor değil yalnız bu dosya güncellenir.

**Hassasiyet ve yuvarlama:** Ara değerler tam hassasiyette taşınır. Profesyonel modda isteğe bağlı "beyanname yuvarlaması" (kalem bazında kuruşa yuvarlama, toplamın yuvarlanmış kalemlerden oluşması) seçilebilir. Hangi yuvarlama kuralının uygulandığı §15'te açık.

**Geriye dönük uyumluluk:**
- Basit mod tek kalem ve bugünkü alanlarla, bugünkü sonuçları kuruşu kuruşuna vermelidir (§7'deki S1–S5 regresyon testi).
- URL ve `#cif=` aktarımı korunur.

## 9. Basit ve profesyonel kullanıcı modu

| | Basit mod (varsayılan) | Profesyonel mod |
|---|---|---|
| Hedef kullanıcı | İlk kez ithalat yapacak işletme, ön fiyat hesabı | Gümrük müşaviri, mali müşavir, düzenli ithalatçı |
| Kalem | Tek kalem | Kalem tablosu (satır ekle/sil, CSV'den yapıştır) |
| Para birimi | Tek para birimi (bugünkü) | Mal bedeli, navlun, sigorta ve masraflar için ayrı para birimi ve kur |
| Navlun/sigorta | Toplam tutar | Toplam + dağıtım yöntemi (§10) |
| Vergiler | GV %, İGV %, ÖTV %, KDV oranı | Oransal + maktu (birim başına), asgari maktu ÖTV, damping/telafi/korunma, EMY |
| KKDF | Ödeme şekli seçimi (peşin, akreditif, vesaik mukabili, kabul kredili, vadeli akreditif, mal mukabili); oran parametre dosyasından | Aynı + matrah tercihi ve elle düzeltme |
| Damga vergisi | Otomatik, beyanname başına (parametre) | Otomatik + beyanname sayısı |
| Gözetim | — | Gözetim birim kıymeti girilirse uyarı |
| Kıymete eklenecek/indirilecek unsurlar | — | Komisyon, ambalaj, royalti, yardımlar, Türkiye içi taşıma |
| KDV indirimi | İndirilebilir / indirilemez | Kalem bazında; masraf KDV'leri ayrı |
| Kur | Son TCMB döviz satış kuru, değiştirilebilir | Tescil tarihi girilir; kur kaynağı ve tarihi raporda |
| Çıktı | Özet + PDF | Kalem dökümü + Excel + PDF |

Mod tercihi tarayıcıda saklanır ve `#mod=pro` ile paylaşılabilir. Basit moddan profesyonele geçişte girilen veriler korunur.

## 10. Çok kalemli fatura, farklı döviz cinsleri, navlun ve sigorta dağıtımı

**Kalem tablosu alanları:** tanım, GTİP, menşe, miktar, birim, brüt kg, net kg, fatura bedeli (döviz), GV % / maktu, İGV % / maktu, ÖTV % / maktu / asgari, KDV oranı, önlem (tür, oran/maktu), KDV indirilebilir mi.

**Navlun ve sigorta dağıtımı (kullanıcı seçer):**

| Yöntem | Formül | Ne zaman |
|---|---|---|
| Kıymet oranında (varsayılan önerisi) | kalem payı = kalem bedeli ÷ toplam fatura bedeli | Sigorta için doğal yöntem; navlunda ağırlık bilgisi yoksa |
| Brüt ağırlık oranında | kalem payı = kalem brüt kg ÷ toplam brüt kg | Navlun ağırlık esaslı faturalandığında |
| Hacim/miktar oranında | kalem payı = kalem miktarı ÷ toplam miktar | Homojen eşya |
| Elle | Kullanıcı her kaleme tutar girer; toplam tutmazsa uyarı | Taşıyıcı ayrı faturaladığında |

Hangi yöntemin gümrük uygulamasında esas alınması gerektiği §15'te açık.

**Yuvarlama farkı:** Dağıtılmış tutarların toplamı asıl tutara eşit olmalı. Kuruş farkı en büyük kaleme eklenir ("en büyük kalan" yöntemi).

**Farklı döviz cinsleri:**
- Her tutarın kendi para birimi ve kuru olur. Gümrük kıymeti TL'ye her bileşen kendi kuruyla çevrilerek bulunur.
- Kur kaynağı: varsayılan sitedeki TCMB döviz satış kuru. Profesyonel modda tescil tarihi ve "bir önceki iş günü ilan edilen kur" seçeneği eklenir; kur kuralı §15'te açık.
- Rapor her kurun değerini, kaynağını ve tarihini gösterir.

**Beyanname bazlı yüklerin kalemlere dağıtımı (KDV matrahı için):** damga vergisi, KKDF ve beyanname öncesi giderler. Varsayılan dağıtım kıymet oranında yapılır. Bu yükler kalem birim maliyetlerine de aynı oranda yüklenir.

## 11. KKDF, maktu vergiler, gözetim, korunma önlemleri ve KDV matrahı yaklaşımı

| Konu | Önerilen yaklaşım | Dayanak (denetlenecek) | Açık nokta |
|---|---|---|---|
| **KKDF** | Ödeme şekli seçimi. Kabul kredili, vadeli akreditif ve mal mukabili ithalatta %6; peşin (bedel gümrük yükümlülüğü başlamadan transfer edilmişse) ve görüldüğünde ödemeli akreditifte 0. Oran ve kapsam parametre dosyasında | 88/12944 sayılı KKDF Kararı md. 3/d ve KKDF Tebliği md. 2 (ikincil kaynaklardan: muhasebenews / GİB özelgesi, hukukcularevi) | Vesaik mukabili ithalatın konumu (kaynaklar farklı). Matrah: "ithalat bedeli" fatura bedeli mi, CIF mi, kur günü hangisi? KKDF'nin KDV matrahına girip girmediği |
| **Damga vergisi** | Beyanname başına maktu tutar. 2026: gümrük idarelerine verilen beyannameler 1.605,80 TL | 488 sayılı DVK (1) sayılı tablo; 71 Seri No.lu DV Genel Tebliği (RG 31.12.2025, 33124 5. mük.) | Tablo bölüm numarası (ikincil kaynaklarda IV/2-c ve IV-e farklı geçiyor). KDV matrahına dahil mi (KDVK 21/b) |
| **Maktu GV ve maktu EMY/İGV** | Birim (adet, kg, çift vb.) başına tutar × miktar. Oransal ile birlikteyse ikisi toplanır | İthalat Rejimi Kararı ve ekleri (yıllık) | Birimin ve döviz cinsinin (EUR/USD/TL) parametre olarak alınması; "asgari/azami" yapılı oranlar |
| **Maktu ve asgari maktu ÖTV** | ÖTV listesine göre oransal, maktu ya da "oransal, asgari maktu tutardan az olamaz" | 4760 sayılı ÖTVK md. 11 ve ekli listeler | Liste bazında matrah ve asgari tutar uygulaması |
| **Damping, telafi, korunma önlemleri** | Önlem türü + oransal (kıymet üzerinden) veya maktu (birim/kg). Ayrı satırda gösterilir | İlgili önlem tebliğleri (eşyaya ve menşeye özel) | Önlemlerin KDV matrahına girişi; firma bazlı oranlar |
| **Gözetim** | Gözetim belgesi zorunluluğu bilgisi + birim kıymet karşılaştırma uyarısı; vergi hesabına doğrudan katılmaz | İthalatta Gözetim Uygulanmasına İlişkin Tebliğler (ör. 2026/39, RG 11.07.2026) | Gözetim kıymetinin vergi matrahına etkisi |
| **KDV matrahı** | Gümrük kıymeti + ithalat sırasında ödenen vergi, resim, harç ve paylar (GV, İGV/EMY, önlemler, ÖTV, damga, KKDF) + tescile kadar yapılan diğer giderler + kur farkları | 3065 sayılı KDVK md. 21 | Damga ve KKDF'nin "ithalat sırasında ödenen" kapsamındaki konumu; tescil sonrası giderlerin dışarıda kalması |
| **ÖTV matrahı** | KDV matrahından ÖTV ve KDV çıkarılmış tutar (bugünkü uygulama) | 4760 sayılı ÖTVK md. 11 | Bugünkü uygulamanın teyidi |

## 12. İndirilebilir KDV, toplam nakit çıkışı ve gerçek maliyet ayrımı

Bugün araç tek bir "toplam maliyet" gösteriyor ve beyanname sonrası giderlerin KDV'sini hiç hesaba katmıyor (eksiklik 8). 2.0'da üç ayrı sonuç gösterilir:

| Görünüm | Formül | Kullanım |
|---|---|---|
| **A. Gümrüğe ödenecek** | GV + İGV/EMY + önlemler + ÖTV + damga + KKDF (gümrükte tahsil ediliyorsa) + ithalat KDV'si | Tescil günü nakit planı |
| **B. Toplam nakit çıkışı** | mal bedeli (TL) + navlun + sigorta + A + beyanname öncesi giderler + beyanname sonrası giderler + bu giderlerin KDV'si | Finansman ve likidite |
| **C. Gerçek maliyet (stok maliyeti)** | B − indirilebilir KDV (ithalat KDV'si + gider KDV'leri, yalnız indirilebilir olanlar) | Satış fiyatı, kâr marjı, stok değerlemesi |

**Kurallar:**
- KDV indirilebilirliği kalem ve gider bazında seçilir. İndirilemeyen KDV C'ye girer.
- **7846 sayılı Cumhurbaşkanı Kararı kapsamında "indirimi kabul edilmeyen KDV"** için ayrı bir uyarı gösterilir. Kararın kapsamı, ilgili ithalat türleri, 57 Seri No.lu KDV Genel Tebliği bildirim yükümlülüğü ve 2026 eşiği §15'te açık; kesinleşmeden otomatik hesaba katılmaz.
- Kâr marjı aracına aktarım C (gerçek maliyet) üzerinden yapılır. Bugünkü aktarım da toplam maliyet üzerinden.
- Muhasebe kaydı önerisi (rapora ek, bilgi amaçlı):
  - 153 Ticari Mallar ← C
  - 191 İndirilecek KDV ← indirilebilir KDV
  - 102/320 ← ödemeler
  - KKDF'nin maliyet ya da gider niteliği §15'te açık.

## 13. Excel ve PDF raporlarının önerilen içeriği

**PDF (bugünkü yazdır/PDF düğmesi geliştirilir):**
1. Başlık, tarih, hesap kimliği (zaman damgası), mod
2. Eşya ve işlem bilgileri: tanım, GTİP, menşe, ödeme şekli, Incoterm
3. Kur tablosu: her para birimi, kur değeri, kaynak, tarih
4. Kıymet tablosu: kalem bazında fatura bedeli, navlun payı, sigorta payı, eklemeler/indirimler, gümrük kıymeti (TL)
5. Vergi tablosu: kalem × vergi türü (GV, İGV/EMY, önlemler, ÖTV, KDV) ve toplamlar; beyanname bazlı yükler (damga, KKDF, öncesi giderler)
6. Üç sonuç: gümrüğe ödenecek, toplam nakit çıkışı, gerçek maliyet; birim maliyetler
7. Varsayımlar ve uyarılar: girilen oranların kullanıcıya ait olduğu, kur kuralı, dağıtım yöntemi, kesinleşmemiş konular
8. Dayanaklar: madde numaraları ve parametre dosyasının sürüm tarihi
9. Altbilgi: "Tahmini hesaptır; kesin vergiler beyanname tescilinde belirlenir"; SNS Danışmanlık ve site adresi. TÜRMOB kurallarına uygun: ücret ve üstünlük iddiası yok.

**Excel (.xlsx, profesyonel mod):**
- Sayfa 1 `Girdiler`: kalem tablosu ve genel girdiler, düzenlenebilir hücreler
- Sayfa 2 `Hesap`: formüllü kıymet, vergi ve dağıtım hesapları. Excel'de değerleri değiştiren kullanıcı sonucu yeniden görebilir; formüller sitedeki motorla birebir olmalı
- Sayfa 3 `Özet`: üç sonuç görünümü
- Sayfa 4 `Parametreler`: damga, KKDF, KDV oranları ve kaynakları
- Sayfa 5 `Muhasebe`: önerilen kayıt şablonu (§12)
- Biçim: TL için iki ondalık, kur için dört ondalık; ilk satır dondurulmuş; yazdırma alanı tanımlı
- Üretim tarayıcıda yapılır, sunucuya veri gönderilmez (KVKK). Kitaplık seçimi ve boyut etkisi ayrıca değerlendirilir.

## 14. Dünya çapındaki benzer araçlarla karşılaştırma önerisi

**Amaç:** Özellik eksiklerini görmek. Hiçbir aracın sonucu veya oranı kopyalanmaz; mevzuat kaynağı her zaman Türk mevzuatıdır.

| Karşılaştırılacak araç türü | Örnekler (incelenecek) | Bakılacak özellikler |
|---|---|---|
| Resmî tarife ve vergi sorgulama | Ticaret Bakanlığı TARA; AB TARIC; Birleşik Krallık Trade Tariff (duty calculator) | Oran getirme, önlemlerin gösterimi, menşe ve tercih mantığı, maktu vergiler |
| Ticari "landed cost" hesaplayıcıları | Freightos, Flexport, Zonos, Avalara, SimplyDuty, DHL ve UPS gümrük/vergi tahmin araçları | Çok kalemli giriş, Incoterm ile kıymet bağlantısı, navlun dağıtımı, kur yönetimi, CSV/Excel çıktısı, açıklama ve uyarı dili |
| Gümrük müşaviri yazılımları (Türkiye) | Beyanname hazırlama yazılımları (genel işlev düzeyinde) | Kalem bazında vergi dökümü, yuvarlama, beyanname bazlı yükler |

**Karşılaştırma çıktısı:** özellik matrisi (var/yok/kısmi). 2.0'da hangi özelliklerin alınacağı ve hangilerinin bilinçli olarak dışarıda bırakılacağı (ör. otomatik GTİP oran getirme: resmî API yoksa yapılmaz) gerekçesiyle yazılır.

**Not:** Bu ortamdan araçların bir kısmına erişilemeyebilir. Karşılaştırmada ChatGPT'nin bağımsız erişimi ve Serdar Bey'in gümrük müşaviri gözlemleri önemlidir.

## 15. Mevzuat bakımından kesinleştirilemeyen konular (ChatGPT denetimi istenir)

1. **KKDF:**
   - Vesaik mukabili ithalatın kapsamı (ikincil kaynaklar farklı).
   - Matrah: fatura bedeli mi, CIF mi?
   - Hangi tarihin kuru kullanılır?
   - Gümrükte tahsil edilip KDV matrahına girer mi?
   - KKDF'nin maliyet unsuru mu, finansman gideri mi olduğu.
2. **Damga vergisi:**
   - Gümrük beyannamesi maktu tutarının (2026: 1.605,80 TL) DVK (1) sayılı tablodaki tam yeri.
   - KDV matrahına dahil olup olmadığı.
   - Beyanname başına mı, sayfa/nüsha başına mı uygulandığı.
3. **Kur kuralı:** gümrük kıymetinin TL'ye çevrilmesinde hangi günün TCMB döviz satış kuru kullanılır (tescil günü / bir önceki iş günü ilanı)? Bunun dayanak maddesi.
4. **Navlun ve sigorta dağıtımı:** çok kalemli beyannamede gümrük uygulamasının esas aldığı dağıtım yöntemi (kıymet mi, ağırlık mı).
5. **Sigorta bilinmiyorsa:** idari bir oran veya kabul uygulaması var mı?
6. **Gözetim kıymeti:** beyan edilen kıymet gözetim kıymetinin altındaysa vergi matrahına etkisi.
7. **Ticaret politikası önlemleri:** damping, telafi ve korunma vergilerinin ÖTV ve KDV matrahına girişi.
8. **EMY / İGV adlandırması:** güncel İthalat Rejimi Kararı'nda "ilave gümrük vergisi" ile "ek mali yükümlülük"ün ayrımı ve araçtaki adlandırma.
9. **Maktu ÖTV ve asgari maktu ÖTV:** liste bazında matrah uygulaması.
10. **7846 sayılı Cumhurbaşkanı Kararı:** "indirimi kabul edilmeyen KDV"nin kapsamı, ilgili ithalat türleri, 57 Seri No.lu KDV Genel Tebliği bildirimi ve 2026 eşiği (ikincil kaynakta 2.600.000 TL). Araçta nasıl gösterilmeli?
11. **Kur farkları:** KDVK 21/c kapsamında tescile kadar oluşan kur farklarının hesaplanma biçimi.
12. **Yuvarlama:** beyannamede kalem bazında yuvarlama kuralı.
13. **Kıymete eklenecek/indirilecek unsurlar:** Gümrük Kanunu md. 27 ve Gümrük Yönetmeliği'ndeki güncel madde numaraları.

## Ek A. Sayfadaki açıklama metinleri (bugünkü hâliyle) [mevcut]


**Giriş:**

> Mal bedeli, navlun ve sigortadan gümrük kıymetini; ardından gümrük vergisi, ilave gümrük vergisi, ÖTV ve KDV'yi hesaplar. Masraflarla birlikte toplam ve birim maliyeti gösterir.

**Kıymet bölümü notu:**

> Vergi oranları eşyanın GTİP'ine, menşeine ve ithalat rejimine (AB, serbest ticaret anlaşmaları, ek mali yükümlülük, damping) göre değişir. Oranları Ticaret Bakanlığı TARA tarife sorgulama sisteminden ya da gümrük müşavirinizden teyit ederek girin. (TARA bağlantısı: https://uygulama.gtb.gov.tr/Tara/)

**Aktarım notu (yalnız FOB · CFR · CIF aracından gelindiğinde görünür):**

> FOB · CFR · CIF aracından gelen CIF kıymeti mal bedeli alanına aktarıldı; navlun ve sigorta bu tutara dahildir, ayrıca girmeyin.

**Kur ve diğer tutarlar notu:**

> Kur alanına sitede yayımlanan son TCMB döviz satış kuru otomatik gelir; beyanname tescil tarihindeki kuru biliyorsanız değiştirin. Maktu ÖTV, ek mali yükümlülüğün maktu kısmı, gözetim ve damping gibi tutarlar varsa “diğer vergi, resim ve harçlar” alanına TL olarak ekleyin.

**Nasıl hesaplanır?:**

```
Gümrük kıymeti (CIF) = (mal bedeli + navlun + sigorta) × kur

Gümrük vergisi = gümrük kıymeti × GV oranı · İGV = gümrük kıymeti × İGV oranı

ÖTV matrahı = gümrük kıymeti + GV + İGV + diğer vergi ve harçlar + beyanname öncesi giderler (ÖTV ve KDV hariç)

KDV matrahı = gümrük kıymeti + GV + İGV + ÖTV + diğer vergi ve harçlar + beyanname öncesi giderler

Toplam maliyet = gümrük kıymeti + GV + İGV + ÖTV + harçlar + öncesi ve sonrası giderler; KDV indirilebiliyorsa maliyete girmez.
```

**Uyarı:**

> Tahmini hesaptır; kesin vergiler gümrük beyannamesinin tescilinde belirlenir. Antrepo, gözetim, ek mali yükümlülük ve ticaret politikası önlemleri ayrıca değerlendirilmelidir.

**Kaynaklar (sayfadaki liste):**

- 4458 sayılı Gümrük Kanunu md. 27 ve Gümrük Yönetmeliği md. 45/e: giriş yerine kadar nakliye ve sigorta gümrük kıymetine eklenir
- 3065 sayılı KDV Kanunu md. 21: ithalatta matrah; gümrük vergisi matrahı, ithalat sırasında ödenen vergi, resim, harç ve paylar, beyannameye kadar yapılan diğer giderler ve kur farkları
- 4760 sayılı ÖTV Kanunu md. 11: ithalatta ÖTV matrahı KDV Kanununa göre belirlenen matrahtır (ÖTV ve KDV hariç)
- T.C. Ticaret Bakanlığı: gümrük kıymetinin TL'ye çevrilmesinde TCMB döviz satış kuru

## Ek B. Önerilen uygulama sırası (onaydan sonra)

1. ChatGPT denetimi (SNS-D003 mevzuat, SNS-D007 hesap) → bulgular ve §15'in kapanması
2. Serdar Bey onayı: kapsam, modlar, rapor içeriği
3. Motorun ayrılması (saf fonksiyon) ve S1–S5 regresyon testi: bugünkü sonuçlarla kuruşu kuruşuna aynı
4. Basit mod eklemeleri: ödeme şekline göre KKDF, otomatik damga, üç sonuç görünümü, gider KDV'si
5. Profesyonel mod: kalem tablosu, çoklu döviz, dağıtım, maktu vergiler, önlemler
6. Excel ve PDF raporları
7. Bağımsız Python ikiziyle test vektörleri (en az 15 senaryo); HESAPLAMA-TESTLERI.md güncellemesi
8. Canlıya alma: önce test ortamında, sonra kullanıcı onayı

## Ek C. ChatGPT'den beklenen

- **SNS-D003 (mevzuat):** §5, §11 ve §15'teki her maddenin birincil kaynakla teyidi; madde numaraları; açık noktalar için önerilen uygulama.
- **SNS-D007 (hesap):** §3 formüllerinin ve §7 sonuçlarının bağımsız yeniden hesabı; matrah sıralaması; §8 mimarisinde ve §10 dağıtım yöntemlerinde hata riski.
- **Genel:** §9 modları, §12 üç sonuç ayrımı, §13 rapor içeriği ve §14 karşılaştırma listesi hakkında görüş.
- Denetim sonucu gelene kadar canlı araçta değişiklik yapılmayacaktır.
