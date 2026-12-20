"""SNS-UI-010-R03 · SNS özel geometrik ikon ailesi (Signature)

Tasarım kaynağı: Claude tarafından bu proje için çizildi (19.12.2026); hazır ikon kütüphanesi veya CDN kullanılmadı.
Kurallar:
- 48 birimlik tek ızgara; her işaret 4–44 aralığında (ortak 4 birim dış boşluk).
- Yalnız kare/dikdörtgen, yatay-dikey çubuklar ve dolu şekiller; eğri yok (logodaki beş çubuklu S'nin dili).
- Üç ton: --i1 koyu (#171B1A), --i2 orman yeşili (#0E4B36), --i3 SNS yeşili (#1FA86D). Koyu zeminde --i1 açık tona çevrilir.
- Boşluklar çoğunlukla gerçek boşluktur; yalnız iki işarette (gayrimenkul pencereleri, belge satırları) --i0 zemin rengi kullanılır.
- Bitişik metin varsa süs niteliğindedir (aria-hidden); tek başına kullanılırsa erişilebilir ad zorunludur.
Anlamlar: Hesaplama Merkezi'nin dokuz kategorisi (kaynak/hesap/index.html ile aynı kimlikler).
"""

K1, K2, K3 = "var(--i1,#171B1A)", "var(--i2,#0E4B36)", "var(--i3,#1FA86D)"


def r(x, y, w, h, f):
    return '<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>' % (x, y, w, h, f)


IKON = {
    # Dış ticaret ve lojistik: üst üste konteyner / aktarım blokları (üstteki konteynerde oluklar)
    "dis": ("Dış ticaret ve lojistik",
            r(4, 27, 23, 15, K2) + r(30, 27, 14, 15, K1)
            + "".join(r(x, 9, 3, 15, K3) for x in (11, 16, 21, 26, 31, 36))
            + r(11, 9, 28, 3, K3) + r(11, 21, 28, 3, K3)),
    # Vergi ve muhasebe: defter sırtı + kayıt satırları
    "vergi": ("Vergi ve muhasebe",
              r(6, 5, 6, 38, K1) + r(16, 7, 26, 6, K3) + r(16, 17, 26, 5, K2) + r(16, 26, 26, 5, K2) + r(16, 35, 16, 5, K2)),
    # Finans ve yatırım: dolu kademeli sütunlar (temsili)
    "finans": ("Finans ve yatırım",
               r(6, 28, 9, 13, K1) + r(19, 18, 9, 23, K2) + r(32, 6, 10, 35, K3) + r(4, 42, 40, 2, K1)),
    # Personel ve SGK: iki sade geometrik figür
    "personel": ("Personel ve SGK",
                 r(9, 7, 9, 9, K1) + r(5, 19, 17, 23, K1) + r(29, 12, 9, 9, K3) + r(26, 24, 16, 18, K2)),
    # Şirket yönetimi: bağlantılı organizasyon blokları
    "sirket": ("Şirket yönetimi",
               r(17, 4, 14, 10, K3) + r(23, 14, 2, 7, K1) + r(9, 20, 30, 2, K1)
               + r(9, 22, 2, 6, K1) + r(23, 22, 2, 6, K1) + r(37, 22, 2, 6, K1)
               + r(4, 28, 12, 10, K1) + r(18, 28, 12, 10, K2) + r(32, 28, 12, 10, K1)),
    # Uluslararası vergilendirme: koordinat / meridyen ızgarası (dört çeyrek ve kesişen eksenler)
    "ulus": ("Uluslararası vergilendirme",
             r(8, 8, 14, 14, K2) + r(26, 8, 14, 14, K3) + r(8, 26, 14, 14, K3) + r(26, 26, 14, 14, K2)
             + r(23, 4, 2, 40, K1) + r(4, 23, 40, 2, K1)),
    # Gayrimenkul ve araç: mimari kesit (kademeli kütleler, pencere boşlukları)
    "gayri": ("Gayrimenkul ve araç",
              r(5, 19, 13, 22, K2) + r(20, 7, 12, 34, K1) + r(34, 26, 9, 15, K3) + r(4, 41, 40, 3, K1)
              + "".join(r(24, y, 4, 3, "var(--i0,#F6F4EF)") for y in (12, 19, 26))),
    # Belge ve dilekçeler: örtüşen belge blokları
    "belge": ("Belge ve dilekçeler",
              r(5, 4, 24, 31, K3) + r(15, 12, 28, 32, K1)
              + r(20, 19, 18, 2.5, "var(--i0,#F6F4EF)") + r(20, 25, 18, 2.5, "var(--i0,#F6F4EF)") + r(20, 31, 11, 2.5, "var(--i0,#F6F4EF)")),
    # Pratik bilgiler: takvim / tablo modülleri (başlık satırı koyu)
    "pratik": ("Pratik bilgiler",
               "".join(r(5 + c * 13, 6, 11, 8, K1) for c in range(3))
               + "".join(r(5 + c * 13, 17 + s * 9, 11, 7, K2 if (c + s) % 2 else K3) for c in range(3) for s in range(3))),
}
# kategori kimliği (Hesaplama Merkezi) → ikon
KATEGORI = {"k-dis-ticaret": "dis", "k-vergi": "vergi", "k-finans": "finans", "k-personel": "personel", "k-sirket": "sirket",
            "k-uluslararasi": "ulus", "k-gayrimenkul": "gayri", "k-belge": "belge", "k-pratik": "pratik"}


def sprite():
    return ('<svg xmlns="http://www.w3.org/2000/svg"><defs>'
            + "".join('<symbol id="ss-%s" viewBox="0 0 48 48">%s</symbol>' % (k, v[1]) for k, v in IKON.items())
            + "</defs></svg>\n")


def kullan(k, sinif="ss-ik", ad=None):
    """<use> ile ikon. ad verilirse erişilebilir ad taşır; yoksa süs (aria-hidden)."""
    nit = ('role="img" aria-label="%s"' % ad) if ad else 'aria-hidden="true" focusable="false"'
    return '<svg class="%s" viewBox="0 0 48 48" %s><use href="/tasarim/ikonlar.svg#ss-%s"/></svg>' % (sinif, nit, k)


def satir_ici(k, boyut=48, zemin=None):
    """Pano ve bağımsız görseller için sembolsüz, satır içi SVG."""
    stil = (' style="--i0:%s"' % zemin) if zemin else ""
    return '<svg viewBox="0 0 48 48" width="%d" height="%d"%s aria-hidden="true">%s</svg>' % (boyut, boyut, stil, IKON[k][1])
