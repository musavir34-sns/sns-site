"""SNS-UI-008 · Yazı tiplerinin yerel barındırılması (SNS-MASTER-R06, 11.12.2026).

Google Fonts'un sitede kullandığı istekle (Fraunces opsz 9..144 wght 300..500, Manrope 400..700,
JetBrains Mono 500, Noto Naskh Arabic 400..600, display=swap) aynı yazı tiplerini WOFF2 olarak üretir.
Çizim Google'daki dosyalarla piksel düzeyinde aynıdır (11.12.2026, Windows Chrome, tuval karşılaştırması %0,00 fark):
- Fraunces: Google SOFT=0 ve WONK=0 sabitliyor (WONK'un dosyadaki varsayılanı 1'dir; bırakılırsa bazı harfler
  eğik biçimde çizilir); kalınlık ve optik boyut aralıkları daraltılmaz.
- Manrope: kalınlık aralığı daraltılmaz (400–700'e daraltmak 600'de %2 piksel farkı yaratıyordu).
- JetBrains Mono 500'e sabitlenir, Noto Naskh Arabic 400–600 (ikisinde de fark %0,00).

Kaynak: github.com/google/fonts (ofl/fraunces, ofl/manrope, ofl/jetbrainsmono, ofl/notonaskharabic).
Lisans: dördü de SIL Open Font License 1.1; OFL.txt dosyaları yazi-tipleri/<aile>/ altında korunur.
Yazı tipi dosyasındaki ad (name) tablosu, telif ve lisans kayıtlarıyla birlikte korunur.

Yalnız sitede kullanılan diller için alt küme üretilir: latin ve latin-ext (TR/EN), arabic (AR/FA).
Tanım sırası Google'daki gibidir (latin-ext önce, latin sonra); tarayıcı bir karakter için önce sonraki tanıma bakar.
Kiril, Yunanca, Vietnamca, matematik ve sembol alt kümeleri üretilmez (sitede kullanılan oklar ve ▲▼●
Noto Naskh Arabic'te yoktur; Google'dan yüklemede de sistem yazı tipiyle çiziliyordu).

Kullanım: python3 araclar/yazi_tipi_uret.py <google-fonts-ofl-dizini>
Çıktı: yazi-tipleri/*.woff2, yazi-tipleri/<aile>/OFL.txt, yazi-tipleri/yazi-tipleri.json (unicode-range ve boyutlar)
Gerekli: fontTools, brotli (pip install fonttools brotli)
"""
import json
import os
import shutil
import subprocess
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

# Google Fonts css2 yanıtındaki unicode-range değerleri (11.12.2026)
LATIN = "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD"
LATIN_EXT = "U+0100-011D, U+0120-012F, U+0132-015D, U+0160-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF"
# Türkçe harfler (Ğ ğ İ Ş ş) latin dosyasına alındı: sitede latin-ext alanından yalnız bunlar kullanılıyor;
# böylece Türkçe metin için ayrı latin-ext dosyası indirilmez (SNS-UI-008, CLS ve bayt tasarrufu).
LATIN = LATIN + ", U+011E-011F, U+0130, U+015E-015F"
# Arapça alt küme: Arapça/Farsça harflerin bulunduğu ana blok ve birleştiriciler. AR/FA sayfalarında bu blok dışında
# Arapça karakter yok (11.12.2026 taraması); Urduca vb. uzantılar ve sunum biçimleri dosyayı iki katına çıkarıyordu (85 → 42 KB).
ARABIC = "U+0600-06FF, U+200C-200E, U+2010-2011, U+204F, U+2E41"

AILELER = [
    # (css adı, dosya öneki, kaynak dizin, kaynak dosya, eksen sınırları, ağırlık aralığı css, alt kümeler)
    ("Fraunces", "fraunces", "fraunces", "Fraunces[SOFT,WONK,opsz,wght].ttf",
     {"SOFT": 0, "WONK": 0}, "300 500", [("latin-ext", LATIN_EXT), ("latin", LATIN)]),
    ("Manrope", "manrope", "manrope", "Manrope[wght].ttf",
     {}, "400 700", [("latin-ext", LATIN_EXT), ("latin", LATIN)]),
    ("JetBrains Mono", "jetbrains-mono", "jetbrainsmono", "JetBrainsMono[wght].ttf",
     {"wght": 500}, "500", [("latin-ext", LATIN_EXT), ("latin", LATIN)]),
    ("Noto Naskh Arabic", "noto-naskh-arabic", "notonaskharabic", "NotoNaskhArabic[wght].ttf",
     {"wght": (400, 600)}, "400 600", [("arabic", ARABIC), ("latin-ext", LATIN_EXT), ("latin", LATIN)]),
]


# Yükleme sırasında kullanılan yedek (sistem) yazı tiplerinin ölçüleri web yazı tipine eşitlenir: satır yüksekliği
# (ascent/descent/line-gap) aynı kalır, genişlik (size-adjust) yaklaştırılır; yazı tipi gelince menü, başlık ve bantlar kaymaz.
# Her sistem yazı tipi ayrı bir yedek yüzdür (kendi genişlik oranıyla); tarayıcı yüklü olan ilkini kullanır.
# Genişlik oranları sitenin gerçek metinleriyle ölçüldü (11.12.2026): Windows Chrome'da canlı sitede Google Fonts ile
# sistem yazı tipleri karşılaştırıldı; Linux değerleri bu ortamda (Liberation = Times New Roman/Arial ölçülerinde, DejaVu) ölçüldü.
#   Fraunces başlık: Times New Roman masaüstünde (66 px) 0,981, mobilde (~38 px, optik boyut ekseni nedeniyle) ~0,93 → ara değer %105
#   Manrope: Segoe UI paragraf 0,964 / logo alt satırı 0,974 / menü 0,932 → %104,5; Arial paragraf 0,98, büyük harfli
#            metin 1,07–1,10 → %97 (üst bant ve logo satırının bölünmemesi öncelikli); Android Roboto ölçülmedi → %100
#   Noto Naskh Arabic: Android'de sistemde aynı yazı tipi → %100; Windows Times New Roman başlık 0,858 / paragraf 0,898 /
#            menü 0,852 → %115; Linux DejaVu Sans paragraf 1,17 → %86. Arapça yedekler Naskh'ın bütün karakterlerini (boşluk, rakam, noktalama dahil) kapsar:
#            aynı satırda ölçüsü eşitlenmemiş ikinci bir yazı tipi satırı büyütüp kaydırıyordu (4G ölçümü, 11.12.2026).
YEDEK = {
    "Fraunces": [("SNS Fraunces Yedek", ["Times New Roman", "TimesNewRomanPSMT", "Liberation Serif", "Tinos", "Times"], 1.05, None),
                 ("SNS Fraunces Yedek 2", ["Noto Serif", "Georgia"], 1.0, None)],
    "Manrope": [("SNS Manrope Yedek", ["Segoe UI"], 1.045, None),
                ("SNS Manrope Yedek 2", ["Arial", "ArialMT", "Liberation Sans", "Arimo", "Helvetica"], 0.97, None),
                ("SNS Manrope Yedek 3", ["Roboto"], 1.0, None)],
    "JetBrains Mono": [("SNS JetBrains Yedek", ["Consolas", "Menlo", "Courier New", "Liberation Mono", "DejaVu Sans Mono"], 1.0, None)],
    "Noto Naskh Arabic": [("SNS Naskh Yedek", ["Noto Naskh Arabic", "NotoNaskhArabic-Regular"], 1.0, None),
                          ("SNS Naskh Yedek 2", ["Times New Roman", "TimesNewRomanPSMT"], 1.15, None),
                          ("SNS Naskh Yedek 3", ["DejaVu Sans"], 0.86, None)],
}
# Büyük harfli, harf aralıklı logo alt satırı (TR/EN) aynı yazı tipindeki gövde metninden ~%10 geniş çiziliyor; satırın mobilde
# bölünüp başlığın yükselmemesi için yalnız bu satırda daha dar yedekler kullanılır (Segoe UI 0,974 → %101; Arial ~1,08 → %92,5).
YEDEK_OZEL = {"Manrope": [("SNS Manrope Dar", ["Segoe UI"], 1.01, None),
                          ("SNS Manrope Dar 2", ["Arial", "ArialMT", "Liberation Sans", "Arimo", "Helvetica"], 0.925, None)]}
def _araliklar(kodlar):
    kodlar = sorted(kodlar); out = []; bas = onceki = None
    for k in kodlar:
        if bas is None: bas = onceki = k
        elif k == onceki + 1: onceki = k
        else: out.append((bas, onceki)); bas = onceki = k
    if bas is not None: out.append((bas, onceki))
    return ", ".join("U+%X" % a if a == b else "U+%X-%X" % (a, b) for a, b in out)


def main(kaynak, cikti="yazi-tipleri"):
    os.makedirs(cikti, exist_ok=True)
    kayit = []; yedekler = []
    for css, onek, dizin, dosya, eksen, agirlik, altlar in AILELER:
        f = TTFont(os.path.join(kaynak, dizin, dosya))
        varsayilan = {a.axisTag: a.defaultValue for a in f["fvar"].axes}
        limit = {k: (varsayilan[k] if v is None else v) for k, v in eksen.items()}  # istenmeyen eksen: varsayılan değer (Google ile aynı)
        f = instancer.instantiateVariableFont(f, limit, updateFontNames=False)
        ara = os.path.join("/tmp", onek + "-ara.ttf")
        f.save(ara)
        upm = f["head"].unitsPerEm; os2 = f["OS/2"]
        kodlar = {"tum": set(), "arabic": set()}
        os.makedirs(os.path.join(cikti, onek), exist_ok=True)
        shutil.copy(os.path.join(kaynak, dizin, "OFL.txt"), os.path.join(cikti, onek, "OFL.txt"))
        for ad, aralik in altlar:
            hedef = os.path.join(cikti, "%s-%s.woff2" % (onek, ad))
            subprocess.run(["pyftsubset", ara, "--unicodes=" + aralik.replace("U+", "").replace(" ", ""),
                            "--layout-features=*", "--flavor=woff2", "--name-IDs=*", "--name-languages=*",
                            "--notdef-outline", "--no-hinting", "--desubroutinize", "--output-file=" + hedef], check=True)
            _c = TTFont(hedef)
            _k = {k for tb in _c["cmap"].tables if tb.isUnicode() for k in tb.cmap}
            kodlar["tum"] |= _k
            if ad == "arabic":
                kodlar["arabic"] |= _k
            kayit.append({"aile": css, "dosya": "/" + hedef.replace(os.sep, "/"), "agirlik": agirlik, "alt_kume": ad,
                          "unicode_range": aralik, "bayt": os.path.getsize(hedef)})
        for yad, yerel, oran, kapsam in YEDEK[css] + YEDEK_OZEL.get(css, []):
            yedekler.append({"aile": css, "yedek": yad, "yerel": yerel, "size_adjust": oran, "ozel": yad.startswith("SNS Manrope Dar"),
                             "ascent": round(os2.sTypoAscender / upm / oran * 100, 2),
                             "descent": round(-os2.sTypoDescender / upm / oran * 100, 2),
                             "line_gap": round(os2.sTypoLineGap / upm / oran * 100, 2),
                             "unicode_range": _araliklar(kodlar[kapsam or "tum"])})
    json.dump({"dosyalar": kayit, "yedekler": yedekler}, open(os.path.join(cikti, "yazi-tipleri.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    for k in kayit:
        print("%-55s %7d bayt" % (k["dosya"], k["bayt"]))
    print("Toplam: %d bayt" % sum(k["bayt"] for k in kayit))
    for y in yedekler:
        print("%-22s size-adjust %6.1f%%  ascent %6.2f%%  descent %6.2f%%  %s" % (y["yedek"], y["size_adjust"] * 100, y["ascent"], y["descent"], ", ".join(y["yerel"][:2])))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "/tmp/gf/ofl")
