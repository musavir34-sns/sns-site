#!/usr/bin/env python3
"""SNS-D011 · 2027 parametre envanteri testi (SNS-MASTER-R09 madde 1).

Ne doğrular:
  A. Yapı: CSV 8 sütun, P-01…P-38 eksiksiz ve sıralı, durum Y/S/T/A,
     Y satırlarında deger_2027 dolu; "ilan edilmedi" dışındaki her 2027
     değeri resmî dayanak (RG / Tebliğ / Karar / Kanun) içermek zorunda.
  B. Belge eşliği: MEVZUAT-2027-GECIS.md tablosundaki kodlar ve durumlar CSV ile aynı.
  C. Site eşliği: her P kodunun envanterde yazan 2026 değeri, envanterin
     gösterdiği kaynak dosyada gerçekten bulunuyor (38/38 kod, en az bir kontrol).
  D. Tahmin yasağı: ilan edilmemiş 2027 değeri araçlara girmemiş
     (deger-artis IST/TR'de 2027 anahtarı yok; CSV'de deger_2027 "ilan edilmedi"
     olan bir kod için sitede 2027 değeri tanımlanmamış).

Ne doğrulamaz: değerlerin mevzuata uygunluğu (bu, envanterdeki "dayanak"
sütunundaki resmî kaynaklarla ayrıca denetlenir).

Kullanım: python3 araclar/mevzuat_envanter_testi.py   (depo kökünde)
Çıkış kodu: hata yoksa 0.
"""
import csv, io, os, re, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(KOK, "_belgeler", "mevzuat-2027-parametre-envanteri.csv")
MD = os.path.join(KOK, "_belgeler", "MEVZUAT-2027-GECIS.md")
SUTUN = ["kod", "parametre_2026", "dayanak", "kaynak_dosyalar",
         "etkilenen_araclar", "durum", "not_2027", "deger_2027"]

_onbellek = {}


def oku(yol):
    if yol not in _onbellek:
        tam = os.path.join(KOK, "kaynak", yol)
        _onbellek[yol] = open(tam, encoding="utf-8").read()
    return _onbellek[yol]


def H(arac):
    return "hesap/%s.html" % arac


GV_UCRET_DISI = r"\[\[190000,0\.15\],\[400000,0\.20\],\[1000000,0\.27\],\[5300000,0\.35\],\[Infinity,0\.40\]\]"
GV_UCRET = r"\[\[190000,0\.15\],\[400000,0\.20\],\[1500000,0\.27\],\[5300000,0\.35\],\[Infinity,0\.40\]\]"

# kod -> [(dosya, düzenli ifade, açıklama)]
KONTROL = {
    "P-01": [(H("deger-artis"), r"2026:" + GV_UCRET_DISI, "TR[2026]"),
             (H("hizmet-ihracati"), r"TAR=" + GV_UCRET_DISI, "TAR"),
             (H("kar-dagitimi"), r"D=" + GV_UCRET_DISI, "D"),
             (H("kira-geliri"), r"D=" + GV_UCRET_DISI, "D"),
             (H("para-cekme"), r"DD=" + GV_UCRET_DISI, "DD"),
             (H("sahis-limited"), r"DD=" + GV_UCRET_DISI, "DD"),
             ("bulten/_tablolar-2026.html", r"190\.000", "bülten tablosu")],
    "P-02": [(H("huzur-hakki"), r"D=" + GV_UCRET, "D"),
             (H("para-cekme"), r"DU=" + GV_UCRET, "DU"),
             (H("sahis-limited"), r"DU=" + GV_UCRET, "DU")],
    "P-03": [(H("huzur-hakki"), r"ASG=33030\b", "ASG"),
             (H("issizlik-maasi"), r"ASG=33030\b", "ASG"),
             (H("para-cekme"), r"ASG=33030\b", "ASG"),
             (H("sahis-limited"), r"ASG=33030\b", "ASG"),
             (H("is-kurma-maliyeti"), r'id="k-ucr"[^>]*value="33030"', "k-ucr"),
             ("tek-sayfa.html", r"33\.030", "Pratik bilgiler")],
    "P-04": [(H("huzur-hakki"), r"TAVAN=297270\b", "TAVAN"),
             (H("issizlik-maasi"), r"PEK=297270\b", "PEK"),
             (H("para-cekme"), r"TAV=297270\*12", "TAV")],
    "P-05": [(H("huzur-hakki"), r"SGK=0\.15\b", "SGK"),
             (H("para-cekme"), r"AM=ASG\*0\.85", "işçi payı %15")],
    "P-06": [(H("para-cekme"), r'id="p-sr"[^>]*value="21,75"', "p-sr"),
             (H("sahis-limited"), r'id="s-sgk".*?value="0\.2175".*?value="0\.1875"', "s-sgk"),
             (H("is-kurma-maliyeti"), r'id="k-sgk".*?value="0\.2175"', "k-sgk")],
    "P-07": [(H("amortisman"), r"SIN=\{gider:1380000,maliyet:2600000\}", "SIN"),
             (H("arac-al-kirala"), r"KIRA=46000,OKG=1200000,AL1=1380000,AL2=2600000,KS=0\.70", "sabitler"),
             (H("binek-arac"), r"46\.000 TL", "not"),
             ("bulten/_tablolar-2026.html", r"1\.380\.000", "bülten tablosu")],
    "P-08": [(H("deger-artis"), r"IST=\{2025:120000,2026:150000\}", "IST")],
    "P-09": [(H("deger-artis"), r"U=\{2019:\[", "U tablosu 2019'dan"),
             (H("deger-artis"), r"2026:\[(?:[\d.]+,){10}[\d.]+\]", "2026 Ocak–Kasım (11 ay)")],
    "P-10": [(H("kar-dagitimi"), r"BS=400000\b", "BS"),
             (H("kira-geliri"), r"BS=400000\b", "BS"),
             (H("para-cekme"), r"BS=400000\b", "BS"),
             (H("sahis-limited"), r"BS=400000\b", "BS")],
    "P-11": [(H("kira-geliri"), r"IST=58000\b", "IST")],
    "P-12": [(H("kira-geliri"), r"BS0=22000\b", "BS0")],
    "P-13": [(H("kira-geliri"), r"1\.500\.000 TL", "not metni")],
    "P-14": [(H("kdv-tevkifat"), r'id="t-sinir"[^>]*value="12\.000"', "t-sinir")],
    "P-15": [(H("yeniden-degerleme"), r'id="r-oran"[^>]*value="27,83"', "r-oran"),
             (H("yeniden-degerleme"), r"599", "tebliğ notu")],
    "P-16": [(H("gecikme-zammi"), r"\['2025-11-13',3\.7\],\['2026-11-27',3\.2\]", "R listesi son iki kayıt")],
    "P-17": [(H("vergi-borcu-taksit"), r'id="l-fz"[^>]*value="18"', "l-fz"),
             (H("vergi-borcu-taksit"), r"y=2027\+", "y=2027")],
    "P-18": [(H("mevduat"), r"%17,5</code> · 1 yıla kadar <code>%15</code> · 1 yıldan uzun <code>%10</code>", "oran notu")],
    "P-19": [(H("kar-dagitimi"), r"ST=0\.15\b", "ST"),
             (H("gercek-vergi-yuku"), r'id="g-st"[^>]*value="15"', "g-st"),
             (H("ortulu-sermaye"), r'id="o-r"[^>]*value="15"', "o-r"),
             (H("para-cekme"), r'id="p-st"[^>]*value="15"', "p-st"),
             (H("sahis-limited"), r'id="s-st"[^>]*value="15"', "s-st"),
             (H("is-kurma-maliyeti"), r'id="k-wht"[^>]*value="15"', "k-wht")],
    "P-20": [(H("kurumlar-vergisi"), r'<option value="25">%25', "genel %25"),
             (H("kurumlar-vergisi"), r'<option value="30">%30', "finans %30"),
             (H("kurumlar-vergisi"), r"%12,5", "2027 üretim kazancı notu"),
             (H("basa-bas"), r'id="b-kv"[^>]*value="25"', "b-kv"),
             (H("finansman-gider"), r'id="f-k"[^>]*value="25"', "f-k"),
             (H("ortulu-sermaye"), r'id="o-v"[^>]*value="25"', "o-v"),
             (H("para-cekme"), r'id="p-kv"[^>]*value="25"', "p-kv"),
             (H("sahis-limited"), r'id="s-kv"[^>]*value="25"', "s-kv"),
             (H("yatirim-geri-donus"), r'id="y-kv"[^>]*value="25"', "y-kv"),
             (H("leasing-kredi"), r'id="l-kv"[^>]*value="25"', "l-kv"),
             (H("binek-arac"), r'id="b-v"[^>]*value="25"', "b-v"),
             (H("yeniden-degerleme"), r'id="r-kv"[^>]*value="25"', "r-kv")],
    "P-21": [(H("hizmet-ihracati"), r'id="h-o"[^>]*value="100"', "h-o")],
    "P-22": [(H("finansman-gider"), r'id="f-r"[^>]*value="10"', "f-r")],
    "P-23": [(H("kar-marji"), r'value="20" selected>%20</option><option value="10">%10</option><option value="1">%1', "KDV listesi"),
             (H("isletme-sermayesi"), r'id="i-kdv"[^>]*value="20"', "i-kdv"),
             (H("tasima"), r'value="20" selected>%20', "KDV listesi")],
    "P-24": [(H("kira"), r'id="k-stp"[^>]*value="20"', "k-stp"),
             (H("kira-geliri"), r"ST=0\.20\b", "ST"),
             (H("serbest-meslek"), r'<option value="20">%20', "stopaj"),
             (H("yurt-disi-odeme"), r'value="ghak"', "oran tablosu")],
    "P-25": [(H("huzur-hakki"), r"DV=0\.00759\b", "DV"),
             (H("issizlik-maasi"), r"DV=0\.00759\b", "DV"),
             (H("para-cekme"), r"DV=0\.00759\b", "DV"),
             (H("sahis-limited"), r"DV=0\.00759\b", "DV")],
    "P-26": [("bulten/_tablolar-2026.html", r"Maktu damga vergisi", "tablo başlığı"),
             ("bulten/_tablolar-2026.html", r"791,00 TL", "KDV/muhtasar beyannamesi")],
    "P-27": [("bulten/_tablolar-2026.html", r"660,60 TL", "çocuk yardımı"),
             ("bulten/_tablolar-2026.html", r"260,39 TL", "yemek"),
             ("bulten/_tablolar-2026.html", r"9\.909,00 TL", "ÖSS/BES")],
    "P-28": [(H("kredi"), r"TUR=\{ihtiyac:\{k:15,b:15", "TUR tüketici"),
             (H("erken-kapama"), r'id="e-v"[^>]*value="5"', "e-v"),
             (H("leasing-kredi"), r'id="l-kb"[^>]*value="5"', "l-kb"),
             (H("leasing-kredi"), r'id="l-kk"[^>]*value="0"', "l-kk"),
             (H("faktoring"), r'id="f-b"[^>]*value="5"', "f-b"),
             (H("faktoring"), r'id="f-kk"[^>]*value="0"', "f-kk"),
             (H("cek-senet-iskonto"), r'id="c-b"[^>]*value="5"', "c-b"),
             (H("arac-al-kirala"), r'id="a-b"[^>]*value="5"', "a-b")],
    "P-29": [(H("kredi"), r"binde 5", "tahsis ücreti")],
    "P-30": [(H("erken-kapama"), r"01\.07\.2024 sonrası\): TCMB azami formülü", "formül seçeneği")],
    "P-31": [(H("tapu-harci"), r'id="t-o"[^>]*value="20"', "t-o")],
    "P-32": [(H("is-kurma-maliyeti"), r"on binde dördü", "rekabet payı"),
             (H("is-kurma-maliyeti"), r'id="k-res"[^>]*value="17000"', "k-res")],
    "P-33": [(H("cvoa"), r"var YOK=\[", "YOK"),
             (H("cvoa"), r"09\.09\.2026", "gözden geçirme tarihi")],
    "P-34": [(H("sirketim-ne-kadar"), r"var SEK=\[", "SEK"),
             (H("sirketim-ne-kadar"), r"Damodaran \(Ocak 2026\)", "kaynak notu")],
    "P-35": [(H("amortisman"), r'id="a-yil"[^>]*value="2026"', "a-yil"),
             (H("nakit-akis"), r"<option>2026</option><option selected>2027</option><option>2028</option>", "yıl listesi"),
             (H("kdv-tevkifat"), r"14\.11\.2026", "oran listesi tarihi"),
             (H("vergi-borcu-taksit"), r"y=2027\+", "y=2027")],
    "P-36": [(H("ihracat-belgeleri"), r"6\.000 EUR", "menşe eşiği")],
    "P-37": [(H("issizlik-maasi"), r"TAV=ASG\*0\.8\b", "TAV")],
    "P-38": [(H(a), r"2026", "başlık/not yılı") for a in
             ["arac-al-kirala", "deger-artis", "huzur-hakki", "issizlik-maasi",
              "kdv-tevkifat", "kira-geliri", "mevduat", "sahis-limited"]],
}

# Tahmin yasağı: bu araçlarda 2027 anahtarlı değer tanımı olmamalı (ilan edilene kadar)
TAHMIN_YASAGI = [
    (H("deger-artis"), r"IST=\{[^}]*2027\s*:", "deger-artis IST 2027"),
    (H("deger-artis"), r"TR=\{[^;]*\b2027\s*:\[", "deger-artis TR 2027"),
]


def main():
    hata = []
    ham = open(CSV, encoding="utf-8-sig").read()
    satirlar = list(csv.reader(io.StringIO(ham), delimiter=";"))
    if satirlar[0] != SUTUN:
        hata.append("CSV başlığı beklenenden farklı: %r" % satirlar[0])
    kayit = {}
    for i, r in enumerate(satirlar[1:], start=2):
        if len(r) != 8:
            hata.append("CSV satır %d (%s): %d sütun (8 olmalı)" % (i, r[0] if r else "?", len(r)))
            continue
        kayit[r[0]] = dict(zip(SUTUN, r))
    beklenen = ["P-%02d" % n for n in range(1, 39)]
    if list(kayit) != beklenen:
        hata.append("Kod listesi P-01…P-38 sırasıyla değil: eksik %s, fazla %s" % (
            sorted(set(beklenen) - set(kayit)), sorted(set(kayit) - set(beklenen))))
    resmi = re.compile(r"\bRG\b|Resm[iî] Gazete|Tebli[ğg]|Karar[ıi]?\b|Kanun", re.I)
    for k, r in kayit.items():
        if r["durum"] not in ("Y", "S", "T", "A"):
            hata.append("%s: durum %r (Y/S/T/A olmalı)" % (k, r["durum"]))
        d27 = r["deger_2027"].strip()
        if r["durum"] == "Y" and not d27:
            hata.append("%s: Y (yıllık) parametrede deger_2027 boş" % k)
        if d27 and d27 != "ilan edilmedi" and not resmi.search(d27):
            hata.append("%s: 2027 değeri resmî dayanaksız: %r" % (k, d27))

    # B. MD tablosu eşliği
    md = open(MD, encoding="utf-8").read()
    md_kod = dict(re.findall(r"^\| (P-\d\d) \|.*\| ([YSTA]) \|[^|\n]*\|\s*$", md, re.M))
    for k in beklenen:
        if k not in md_kod:
            hata.append("%s: MEVZUAT-2027-GECIS.md tablosunda yok" % k)
        elif k in kayit and md_kod[k] != kayit[k]["durum"]:
            hata.append("%s: durum MD=%s, CSV=%s" % (k, md_kod[k], kayit[k]["durum"]))

    # C. Site eşliği
    toplam = 0
    for k in beklenen:
        kont = KONTROL.get(k)
        if not kont:
            hata.append("%s: site kontrolü tanımlanmamış" % k)
            continue
        for dosya, desen, ack in kont:
            toplam += 1
            try:
                s = oku(dosya)
            except OSError:
                hata.append("%s: dosya yok %s" % (k, dosya))
                continue
            if not re.search(desen, s, re.S):
                hata.append("%s: %s içinde bulunamadı (%s)" % (k, dosya, ack))

    # Etkilenen araç dosyaları var mı (adı açıkça yazılmış olanlar)
    for k, r in kayit.items():
        for ad in re.split(r"[,;]\s*", r["etkilenen_araclar"]):
            ad = ad.strip()
            if re.fullmatch(r"[a-z0-9-]+", ad) and not os.path.exists(os.path.join(KOK, "kaynak", H(ad))):
                hata.append("%s: etkilenen araç dosyası yok: %s" % (k, ad))

    # D. Tahmin yasağı
    for dosya, desen, ack in TAHMIN_YASAGI:
        if re.search(desen, oku(dosya), re.S):
            hata.append("Tahmin yasağı ihlali: %s" % ack)

    print("Envanter: %d kod · site kontrolü %d · tahmin yasağı %d kural" % (
        len(kayit), toplam, len(TAHMIN_YASAGI)))
    for h in hata:
        print("HATA", h)
    print("HATA SAYISI", len(hata))
    return 1 if hata else 0


if __name__ == "__main__":
    sys.exit(main())
