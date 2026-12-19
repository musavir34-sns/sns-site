# P-17 · Vergi borcu taksitlendirme aracı denetimi (R10 madde 3)

> Tarih: 19.12.2026 · Araç: `kaynak/hesap/vergi-borcu-taksit.html` (`/hesaplama-merkezi/vergi-borcu-taksitlendirme/`)
> **Değişiklik yapılmadı.** %18 oranı korunuyor. Seri B/21 kapsamındaki özel tecil faizi %18'dir; 27.11.2026'da değişen genel tecil faizi (%29) bu oranı etkilemez.
> Dayanak: Tahsilat Genel Tebliği (Seri: B Sıra No: 21), RG 03.12.2026 / 33449, yayımı tarihinde yürürlükte. Genel tecil faizi: 27.11.2026 tarihli düzenleme ile yıllık %39'dan %29'a (ChatGPT resmî kaynaktan doğruladı).

## 1. Kural kural karşılaştırma

| # | Konu | Tebliğ | Araç | Sonuç |
|---|---|---|---|---|
| 1 | Kapsam | Vadesi 30.11.2026 (dahil) itibarıyla gelmiş, ödenmemiş, vergi dairelerince takip edilen alacaklar (md. 3/1) | "Vadesi 30 Kasım 2026 ve öncesi olan vergi borçları" | ✅ |
| 2 | Kapsam dışı | ÖTV, BSMV ve 2026 yılı gelir / kurumlar geçici vergisi ile bunlara bağlı ceza, faiz, zam ve damga vergisi (md. 3/2) | "ÖTV, banka ve sigorta muameleleri vergisi ve 2026 yılı geçici vergisi kapsam dışıdır" | 🟡 Doğru ama eksik: "bunlara bağlı ceza, faiz, zam ve damga vergisi" ibaresi yok; "geçici vergi"nin gelir ve kurumlar geçici vergisi olduğu yazmıyor |
| 3 | KDV taksiti | KDV ve buna bağlı ceza, faiz, zam ile KDV beyannamesinin damga vergisi: 36 eşit taksit (md. 5/1-b) | KDV alanı "KDV ve bağlı gecikme zammı / ceza"; taksit sayısı en çok 36 | 🟡 Kural doğru; alan etiketinde "KDV beyannamesinin damga vergisi" yok. Kullanıcı bu tutarı "diğer" alanına yazarsa 72 aya kadar taksit hesaplanır |
| 4 | Taksit sayısı | Defter tutan faal mükellef: likidite ≥ 0,50 → 48; 0,30–0,50 → 60; ≤ 0,30 → 72; diğer borçlular 60 (md. 5/1-a) | Aynı eşikler; defter tutmayan / diğer 60 | ✅ (sınır değerleri tebliğ ifadesiyle aynı: 0,50 ve üzeri 48; 0,30 ve altı 72) |
| 5 | Belediye vb. | İl özel idaresi, belediye, YİKOB ve bağlı kuruluşlar: 72 (md. 5/1-c) | Seçenek yok | 🟡 Kapsam notu yeterli; hedef kitle dışı |
| 6 | Taksit düzeni | İlk taksit Şubat 2027; aylık eşit taksit (md. 5/1) | İlk taksit Şubat 2027; eşit anapara | ✅ |
| 7 | Başvuru | 5.2.2027 (dahil); her vergi dairesine ayrı, oradaki tüm kapsamdaki borçlar için (md. 4) | "Son başvuru 5 Şubat 2027" | 🟡 "her vergi dairesine ayrı ve o dairedeki tüm kapsamdaki borçlar için başvuru" bilgisi yok |
| 8 | Faiz oranı | Yıllık %18 (md. 6/1) | Varsayılan 18, kullanıcı değiştirebilir | ✅ (oran korunacak) |
| 9 | Faiz hesabı | Her taksitin faizi ödeme planında gösterilen ayın son günü itibarıyla hesaplanır; erken ödemede fiilî ödeme tarihi esas alınır (md. 6, 7/2) | `k'ıncı taksit faizi = (borç ÷ n) × %18 × k ÷ 12`, tecilin Ocak 2027'de yapıldığı varsayımı açıkça yazılı | 🟡 Yaklaşık. Gerçek faiz tecil tarihinden her taksit ayının son gününe kadar geçen süreye göre hesaplanır; tecil Aralık 2026'da yapılırsa ilk taksit faizi 1 aydan uzun, ay uzunlukları da farklı. Gün esaslı hesabın (gün ÷ 365) tebliğ/iç genelge metninden teyidi gerekir; teyitsiz formül değişikliği önerilmiyor |
| 10 | Teminat | 10 milyon TL'ye kadar (dahil) teminat yok; aşan kısmın yarısı kadar teminat (md. 8/1) | "10 milyon TL'yi aşan borçlarda teminat istenir" | 🟡 "aşan kısmın yarısı" ölçüsü yazmıyor |
| 11 | İhlal | Bir takvim yılında en çok iki taksit, izleyen taksit süresinde ödenirse ihlal sayılmaz (md. 12/1) | Aynı | ✅ |
| 12 | Mevcut teciller | Ödenmekte olan teciller (Seri B/20 dahil) için yayım tarihinden sonraki taksitlere başvurusuz %18; yeni sürelerden yararlanmak için 5.2.2027'ye kadar başvuru (md. 6/2) | Yok | 🟡 Bilgi notu önerilir |
| 13 | Genel tecil faizi | Kapsam dışı borçlar ve süresinde başvurmayanlar için genel tecil (6183 md. 48), yıllık %29 | Yok | 🟡 Karışıklığı önlemek için not önerilir; araç oranı değişmemeli |

## 2. Ödeme planı formülünün sayısal kontrolü

- Araçtaki toplam faiz formülü, taksit faizlerinin toplamıyla tutarlı: `Σ_{k=1..n} (B/n)·r·k/12 = B·r·(n+1)/24`.
- Örnek: 720.000 TL, 72 taksit, %18 → aylık anapara 10.000 TL; 1. taksit faizi 150 TL, 72. taksit faizi 10.800 TL; toplam faiz 394.200 TL (= 720.000 × 0,18 × 73 ÷ 24).
- Fark kaynağı yalnız tecil tarihi varsayımı ve ay / gün esası (madde 9).

## 3. Öneriler (onaya; formül değişikliği yok)

1. Metin: kapsam dışı satırına "bunlara bağlı ceza, faiz, zam ve damga vergisi"; "2026 yılı gelir ve kurumlar geçici vergisi".
2. Metin: KDV alanı etiketine "ve KDV beyannamesinin damga vergisi".
3. Metin: başvuru notuna "her vergi dairesine ayrı, o dairedeki kapsamdaki tüm borçlar için".
4. Metin: teminat notuna "aşan kısmın yarısı kadar".
5. Metin: mevcut teciller ve genel tecil faizi (%29) için iki kısa not.
6. Formül (ChatGPT teyidinden sonra, ayrı onay): "Tecil tarihi" alanı ve gün esaslı faiz seçeneği.
