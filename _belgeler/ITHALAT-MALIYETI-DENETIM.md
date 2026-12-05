# İthalat maliyeti aracı · bağımsız denetim dosyası (SNS-D003 ve SNS-D007)

> Hazırlayan: Claude · 05.12.2026 · Araç: `https://snsdanismanlik.com.tr/hesaplama-merkezi/ithalat-maliyeti/` · Kaynak dosya: `kaynak/hesap/ithalat.html` (son kod değişikliği: commit 41dde83 ve öncesi; bu dosya hazırlanırken **araçta hiçbir değişiklik yapılmadı**).
> Amaç: ChatGPT'nin ithalat mevzuatı (SNS-D003) ve hesap doğruluğu (SNS-D007) denetimini birlikte yapabilmesi için aracın bugünkü hâlinin eksiksiz dökümü. Bölüm 9'daki eksiklik listesi Claude'un kendi tespitidir; mevzuat yorumu değil, denetlenecek noktalardır.

## 1. Aracın amacı ve kapsamı

- Sayfa başlığı: İthalat maliyeti hesaplama · SNS İş Dünyası Hesaplama Merkezi
- Meta açıklama: FOB, navlun ve sigortadan CIF kıymeti; gümrük vergisi, ilave gümrük vergisi, ÖTV ve KDV ile masrafları ekleyerek tahmini ithalat maliyetini ve birim maliyeti hesaplayın.
- Kapsam: tek kalem (tek GTİP) ithalatın vergileri ve toplam/birim maliyet tahmini. Gerçek beyanname, çok kalemli eşya, rejimler (dahilde işleme, geçici ithalat) ve gümrük kıymetinin düzeltmeleri (royalti, komisyon, ambalaj vb.) kapsam dışı.

## 2. Girdi alanları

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

## 3. Hesaplama formülleri (koddaki sırayla)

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

## 4. Vergi bazında mantık

- **Gümrük vergisi (GV):** oran kullanıcıdan; matrah gümrük kıymeti (CIF × kur). Tercihli menşe (AB, STA, A.TR/EUR.1) için ayrı mantık yok; kullanıcı ilgili oranı girer.
- **İlave gümrük vergisi (İGV):** oran kullanıcıdan; matrah gümrük kıymeti. Menşe bazlı muafiyet mantığı yok.
- **ÖTV:** yalnız oransal ÖTV; matrah KDV Kanunu md. 21'e göre belirlenen matrahın ÖTV ve KDV hariç hâli (ÖTVK md. 11) kabul edildi: gümrük kıymeti + GV + İGV + diğer vergi/harç + beyanname öncesi giderler. Maktu ÖTV alanı yok.
- **KDV:** matrah = ÖTV matrahı + ÖTV (KDVK md. 21: gümrük vergisi matrahı, ithalat sırasında ödenen vergi, resim, harç ve paylar, beyannameye kadar yapılan diğer giderler ve kur farkları). Oran seçimi kullanıcıda. İndirilebilir seçilirse maliyete girmez, yalnız "gümrüğe ödenecek" toplamında görünür.
- **KKDF:** araçta **ayrı alan ve hesap yok**. Kullanıcı tutarı TL olarak "diğer vergi, resim ve harçlar" alanına girerse KDV matrahına ve maliyete dahil olur. Oran, ödeme şekline göre uygulanma ve matrah denetimi istenir (SNS-D003).
- **Damga vergisi, ek mali yükümlülük (EMY), damping/telafi vergileri, gözetim farkı:** ayrı alan yok; "diğer vergi, resim ve harçlar" alanına TL olarak eklenmesi öneriliyor (sayfadaki not). Gözetim, vergi değil kıymet konusu olduğu için ayrıca değerlendirilmelidir (uyarı metninde).

## 5. Gümrük kıymeti ve KDV matrahı bileşenleri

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

## 6. Menşe ve GTİP

- GTİP ve menşe alanları yalnızca bilgi amaçlıdır; hesaba girmez, doğrulama yapılmaz, oran getirmez.
- Kullanıcı Ticaret Bakanlığı TARA tarife sorgulama sisteminden veya gümrük müşavirinden oranları alıp girer (sayfadaki not).
- Tercihli menşe belgeleri, İGV muafiyet listeleri, gözetim ve damping önlemleri araçta otomatik değildir.

## 7. Dahil edilmeyen vergi ve masraflar

- KKDF (ayrı alan yok; elle "diğer" alanına)
- Damga vergisi (beyanname), EMY, damping, telafi vergisi, korunma önlemi (elle "diğer" alanına)
- Maktu GV ve maktu ÖTV
- Gözetim uygulaması (asgari kıymet)
- Antrepo dışında rejim maliyetleri, teminat masrafları, akreditif ve banka masrafları
- Beyanname sonrası giderlerin KDV'si (indirilebilir varsayılır, maliyete girmez)
- Kur farkları (KDVK 21'de matraha dahil; araçta ayrı alan yok)
- Gümrük kıymetine eklenecek/indirilecek düzeltmeler (bölüm 5 sonu)

## 8. Test senaryoları ve sonuçlar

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

## 9. Bilinen eksiklikler ve varsayımlar (Claude tespiti, denetlenecek)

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

## 10. Sayfadaki açıklama metinleri (bugünkü hâliyle)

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

## 11. JavaScript hesaplama kodunun tamamı

Ortak yardımcılar: `HM.sayi` (Türkçe biçimli sayıyı çözer: "1.234,56" → 1234.56), `HM.f(n,d)` (tr-TR biçimiyle yazar), `HM.kurlar()` (`/kurlar.json` okur: `{tarih, kurlar, satis}`), `HM.pbSecenek` (para birimi listesi).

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

## 12. ChatGPT'den beklenen

- SNS-D003: KKDF (uygulama, oran, matrah, ödeme şekline göre), damga vergisi, ticaret politikası önlemleri (EMY/İGV, damping, gözetim), kur kuralı ve sigorta bilinmediğinde uygulama; bölüm 4–7 ve 9'daki her maddenin birincil kaynakla teyidi.
- SNS-D007: bölüm 3 formüllerinin ve bölüm 8 sonuçlarının bağımsız yeniden hesabı; matrah sıralamasının (ÖTV ve KDV matrahı) mevzuata uygunluğu.
- Sonuç gelene kadar araçta değişiklik yapılmayacaktır.
