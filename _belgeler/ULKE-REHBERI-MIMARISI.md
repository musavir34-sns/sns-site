# Ülke rehberi mimarisi ve şablonu (Libya → Katar → Irak)

> Hazırlayan: Claude · 11.12.2026 · Dayanak: SNS-MASTER-R04 madde 4 (Serdar Bey onayı: `/uluslararasi-ticaret/libya/`)
> Durum: **Mimari ve şablon. Sayfa yayımlanmadı, mevzuat içeriği yazılmadı.** İçerik ChatGPT kaynak denetiminden sonra girer.
> Veri şablonu: `kaynak/ulke/_sablon.json` · Libya iskeleti: `kaynak/ulke/libya.json` (bölümler boş, statüler "taslak")

## 1. Adresler ve dil sürümleri

| Dil | Adres | Not |
|---|---|---|
| TR | `/uluslararasi-ticaret/libya/` | Onaylı adres; `x-default` |
| EN | `/en/international/libya/` | Mevcut `/en/international/` hiyerarşisi |
| AR | `/ar/international/libya/` | RTL; Arapça metin ayrı yazılır, makine çevirisi yayımlanmaz |
| FA | — | Bu aşamada yok; şablon destekler (`/fa/international/libya/`), ayrı kararla açılır |

- Katar: `/uluslararasi-ticaret/katar/`, `/en/international/qatar/`, `/ar/international/qatar/`. Irak: `…/irak/`, `…/iraq/`, `…/iraq/`.
- Her sürüm kendi canonical'ını taşır. hreflang yalnız yayımlanmış sürümler arasında kurulur; yayımlanmamış dil listelenmez.
- **Mevcut Libya yazısı ve adresi korunur:** `/yazilar/libyaya-ihracatta-akreditif-ve-tahsilat/`. Ülke sayfası bu yazıya "ayrıntılı yazı" olarak bağlanır; yazıdaki içerik ülke sayfasına kopyalanmaz (kopya içerik ve iki yerde güncelleme riski).
- Ana sayfadaki hedef pazar haritası (`araclar/ui_a1plus.py`, `REHBER`) ülke sayfası yayımlandığında LBY için bu adrese yönlendirilir; sayfa yoksa bağlantı oluşmaz (mevcut davranış).

## 2. Ortak bölüm yapısı (her ülke, her dil aynı sıra)

| # | Bölüm | İçerik türü | Yayın koşulu |
|---|---|---|---|
| 1 | Kısaca | 4–6 maddelik özet; "son doğrulama" tarihi | Aşağıdaki bölümlerin yayımlanan kısımlarından türetilir |
| 2 | Ticaret ilişkisi | Türkiye–ülke dış ticaret göstergeleri (yıl, kaynak) | Yalnız resmî istatistik (TÜİK, Ticaret Bakanlığı) |
| 3 | Ödeme ve tahsilat | Akreditif, vesaik mukabili, peşin; ülkeye özgü kanallar | Birincil kaynak ya da ChatGPT denetimi |
| 4 | Döviz ve kur | Resmî kur kaynağı (merkez bankası); varsa paralel piyasa notu | **Resmî kur ile paralel piyasa kuru ayrı başlık ve ayrı kaynakla; TCMB verisi olarak gösterilmez** |
| 5 | Alıcı ülkede ithalat rejimi | Kayıt sistemleri, lisans, uygunluk/gözetim belgeleri | Birincil kaynak; yerel mevzuat uyarısı |
| 6 | Türkiye tarafı | İhracat bedeli (180 gün, İBKB, döviz satışı), KDV istisnası, ihracat kazancı indirimi | TCMB/HMB/GİB resmî metni |
| 7 | Vergi anlaşmaları | Çifte vergilendirme anlaşması durumu, stopaj | Resmî Gazete / GİB listesi |
| 8 | Muhasebe kayıtları | Örnek yevmiye kayıtları | SNS kendi içeriği; mevzuat bölümlerine bağlı |
| 9 | Güncel kararlar tablosu | Karar no, tarih, yürürlük, konu, durum, kaynak, doğrulama düzeyi | Her satır ayrı denetlenir |
| 10 | Kontrol listesi | Sevkiyat öncesi yapılacaklar | 3–6. bölümlerden türetilir |
| 11 | Sık sorulan sorular | 5–8 soru (FAQPage) | Cevaplar yayımlanmış bölümlere dayanır |
| 12 | Kaynaklar | Birincil/ikincil ayrımı, erişim tarihi | Zorunlu |
| 13 | İlgili araçlar ve yazılar | Hesaplama Merkezi araçları, ülke yazıları | — |

Sabit uyarı (her dilde): "Alıcı ülke mevzuatına ilişkin bilgiler kaynaklarda belirtilen tarih itibarıyla derlenmiştir; uygulamadan önce o ülkedeki yetkili meslek mensubuyla teyit edilmelidir. Bu sayfa genel bilgilendirme amaçlıdır."

## 3. Veri modeli (`kaynak/ulke/<ülke>.json`)

- `kod` (ISO 3166-1 alfa-3), `ad` {tr, en, ar, fa}, `adres` {tr, en, ar}, `para_birimi`, `merkez_bankasi` {ad, adres}
- `kur` {`resmi_kaynak`, `resmi_kur_turu`, `paralel_piyasa`: var/yok, `not`} — resmî ve paralel kur **asla aynı alanda tutulmaz**
- `bolumler`: her bölüm için {`durum`: taslak | denetimde | onayli | yayinda, `metin` {tr, en, ar}, `kaynaklar` [kaynak kimlikleri], `son_dogrulama`}
- `kararlar`: [{`no`, `kurum`, `tarih`, `yururluk`, `bitis`, `konu` {tr,en,ar}, `durum`: yürürlükte | geçici | askıda | mülga | teyitsiz, `kaynak`, `dogrulama`: birincil | ikincil | teyitsiz, `denetim`: "ChatGPT SNS-…, tarih"}]
- `kaynaklar`: [{`kimlik`, `baslik`, `kurum`, `adres`, `tur`: birincil | ikincil, `dil`, `erisim_tarihi`}]
- `sss`: [{`soru`, `cevap`} her dil için]
- `ilgili`: araç ve yazı adresleri
- `guncelleme`: sayfanın gerçek içerik güncelleme tarihi (Article `dateModified` ve sitemap `lastmod` buradan; kur botu bu tarihi değiştirmez)

## 4. Yayın kapısı (otomatik denetim, derleyici eklenince)

1. Durumu `onayli` veya `yayinda` olmayan bölüm sayfaya basılmaz; dil sürümünde metni olmayan bölüm o dilde basılmaz.
2. `dogrulama: teyitsiz` olan karar satırı tabloya girmez; `ikincil` satırlar "ikincil kaynak" etiketiyle girer.
3. Her bölümde en az bir kaynak; kaynaksız iddia derlemeyi durdurur.
4. Kur bölümünde resmî ve paralel kur aynı cümle/tabloda karşılaştırma olarak verilmez; paralel kur ancak resmî kaynaklı açıklama varsa ve ayrı başlıkla yazılır.
5. TÜRMOB kuralları: müşteri adı yok, üstünlük iddiası yok, ücret yok; unvan "Serbest Muhasebeci Mali Müşavir".
6. Dil sürümü ancak TR sürümüyle aynı denetimden geçmiş metinle yayımlanır (EN/AR ayrıca okunur).

## 5. Yapılandırılmış veri

- `Article` (yazar Serdar Saraç, `dateModified` = `guncelleme`), `BreadcrumbList` (Ana sayfa › Uluslararası ticaret › Libya), `FAQPage` (yalnız yayımlanan SSS).
- `about`: {`@type`: Country, `name`} · `inLanguage` sürüme göre.
- Canonical kendi adresi; hreflang yayımlanmış sürümler + `x-default` TR.

## 6. İş sırası

1. ✅ Mimari ve şablon (bu belge, 11.12.2026).
2. ChatGPT: Libya birincil kaynak listesi ve `LIBYA-ACIK-MADDELER-2026-12-06.md` açık kalemlerinin denetimi.
3. Claude: denetlenen içeriği `libya.json`'a işler; derleyici (`araclar/ulke_rehberi.py`) ve yayın kapısı testleri; TR önizleme.
4. Serdar Bey onayı → TR yayını → EN/AR metinleri, ayrı denetim → yayın.
5. Katar ve Irak aynı şablonla.
