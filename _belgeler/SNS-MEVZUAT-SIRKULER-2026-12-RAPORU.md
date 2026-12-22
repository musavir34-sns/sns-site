# SNS-MEVZUAT-001 — TÜRMOB / İSMMMO sirküler kontrolü (20.12.2026)

Dal: `taslak/mevzuat-sirkuler-2026-12` (temel `origin/main` 7ed8ac8). Serdar Bey talimatı: "turmob ismmmo mevzuat sirküler kontrol et revize et ona göre sayfamı".

## Taranan sirkülerler
- TÜRMOB Mevzuat Sirkülerleri: 2026/129–137 (en yenisi 10.12.2026/137; 20.12.2026 itibarıyla daha yenisi yok).
- İSMMMO 2026 Mevzuat Sirkülerleri: 2026/84–97 (en yenisi 11.12.2026/97) ve 10.12.2026 e-Defter ceza duyurusu.

## Site içeriğiyle karşılaştırma
| Sirküler | Konu | Sitedeki durum | İşlem |
|---|---|---|---|
| TÜRMOB 130 / İSMMMO 91 | Gecikme zammı, gecikme faizi, pişmanlık ve izahat zammı aylık %3,2 | Doğru; izahat zammı yazılmamıştı | Gecikme zammı yazısına izahat zammı (VUK md. 370) eklendi |
| TÜRMOB 131 / İSMMMO 92 | Tecil faizi yıllık %29 | Doğru | — |
| TÜRMOB 129 / İSMMMO 90 | SGK tecil %29, geç ödeme zammı %3,2 | Doğru | — |
| TÜRMOB 134 / İSMMMO 95 | Tahsilat GT Seri B No 21: %18, 48/60/72 ay, 5 Şubat 2027 | Doğru; %10 kuralı "Bakanlık açıklamasına göre" diye yazılmıştı | %10 kuralının tebliğde olduğu netleştirildi |
| TÜRMOB 133 / İSMMMO 94 | **SGK Genelgesi 2026/24: prim borçlarına %18 tecil, 48/72 ay, başvuru ve peşinat 1 Şubat 2027** | **Eksik:** 72 ay yazısı "SGK prim borçları kapsam dışı, kendi kuralları uygulanır", gecikme zammı yazısı "SGK tecil faizi %29" diyordu | 72 ay yazısına 8. bölüm (SGK) eklendi; gecikme zammı yazısındaki SGK satırı, özeti ve öneri güncellendi |
| TÜRMOB 135 | 2027 defter tutma hadleri: resmi tebliğ yok; TÜRMOB mük. 414 ile hesapladı; 2026 hacmi 2027 hadleriyle karşılaştırılır (GİB görüşü) | 2027 yazısı yalnız 14.12 duyurusuna atıf yapıyordu | 2027 yazısı 8. maddeye mekanizma ve GİB görüşü eklendi; **hesaplanmış tutarlar yazılmadı** (kesinleşmemiş 2027 değeri yayımlama kuralı) |
| TÜRMOB 132 / İSMMMO 93 | Konaklama vergisi indirimli oran süresi | Sitede konu yok | — |
| TÜRMOB 136 / İSMMMO 96 | 2017 öncesi GSS prim borçları silindi | Sitede konu yok | — |
| TÜRMOB 137 / İSMMMO 97 | 6111 teşvik süresi 31.12.2028'e uzatıldı | Sitede konu yok | — |
| İSMMMO 87, 88 | YDO %27,83; e-belge değişiklikleri (598) | Doğru | — |

2027 yazısının 9. maddesine vergi (5 Şubat 2027) ve SGK (1 Şubat 2027) tecil süreleri eklendi.

## Değişmeyenler
Hesap motorları (`vergi-borcu-taksitlendirme`, `gecikme-zammi-faizi`) incelendi; yalnız vergi dairesi borçlarını kapsıyor ve sirkülerlerle uyumlu, dokunulmadı. Duyuru botu verisi (`duyurular.json`, son güncelleme 10.12.2026) TÜRMOB tarafında güncel; İSMMMO tarafında yalnız ana sayfa duyurusunu alıyor, İSMMMO mevzuat sirkülerlerini (94–97) listelemiyor. Bot değişmeyenler arasında olduğu için ayrı onay gerekir.

## Testler
Derleme hatasız; regresyon (ana dal ↔ taslak) yalnız beklenen farklar: üç yazının açıklama/tarih verisi, `llms.txt`, Gündem bandında güncellenen yazıların öne çıkması. Kırık iç bağlantı ve çapa yok; axe (4 sayfa × 2 görünüm) bulgu yok; mobil taşma yok.
