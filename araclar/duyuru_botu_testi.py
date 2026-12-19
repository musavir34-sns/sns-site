#!/usr/bin/env python3
"""Duyuru botu testi (R09/3, R10/2): TÜRMOB ve İSMMMO ayrıştırması ve hata senaryoları.

Senaryolar: normal okuma · sirküler sayfasında bağlantı hatası · boş sayfa · bozuk tarih ·
ana sayfa hatası · yıl sayfası bağlantısı yok · yıl geçişi (yeni yıl az kayıt / yeni yıl hatası) ·
mükerrer kayıt (aynı adres, aynı tarih+no) · bozuk önceki kayıt · uçtan uca (önceki sirkülerler kaybolmaz).
Çıkış kodu: hata yoksa 0.
"""
import io, json, os, shutil, subprocess, sys, tempfile, contextlib
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(KOK, "araclar", "test-verileri")
sys.path.insert(0, os.path.join(KOK, "araclar"))
import duyurular as D  # noqa: E402

hata, say = [], [0]


def ok(k, m):
    say[0] += 1
    if not k:
        hata.append(m)


oku = lambda ad: open(os.path.join(V, ad), encoding="utf-8").read()
ANA = oku("ismmmo-ana.html")
S26 = oku("ismmmo-sirkuler-2026.html")
U26 = "https://www.ismmmo.org.tr/Yayin/2026-Mevzuat-Sirkulerleri--17144"
U27 = "https://www.ismmmo.org.tr/Yayin/2027-Mevzuat-Sirkulerleri--18001"
ANA_2YIL = ANA.replace('<a href="/Yayin/2026-Mevzuat-Sirkulerleri--17144">Mevzuat Sirkülerleri</a>',
                       '<a href="/Yayin/2027-Mevzuat-Sirkulerleri--18001">Mevzuat Sirkülerleri</a>'
                       '<a href="/Yayin/2026-Mevzuat-Sirkulerleri--17144">2026</a>', 1)
S27 = ('<a href="/MevzuatSirkulerleri/05012027_mevzuat_sirkuleri_02-1.pdf"><p> 05.01.2027/02-1 -- 2027 YILI ASGARİ ÜCRET </p></a>'
       '<a href="/MevzuatSirkulerleri/02012027_mevzuat_sirkuleri_01-1.pdf"><p> 02.01.2027/01-1 -- 2027 YILI HARÇ TUTARLARI </p></a>'
       '<a href="/MevzuatSirkulerleri/02012027_mevzuat_sirkuleri_01-1.pdf"><p> 02.01.2027/01-1 -- 2027 YILI HARÇ TUTARLARI </p></a>')


def getirici(sayfalar):
    def g(url):
        v = sayfalar.get(url)
        if isinstance(v, Exception):
            raise v
        if v is None:
            raise OSError("bağlantı hatası (test): " + url)
        return v
    return g


def sessiz(f, *a):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        r = f(*a)
    return r, out.getvalue()


ESKI = D.birlestir(D.ismmmo_sirkuler_oku(S26), D.ismmmo_oku(ANA))  # önceki başarılı okuma
ESKI_S = [x for x in ESKI if x["konu"] == D.SIRKULER_KONU]

# 1. Normal
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: S26}), [])
ok(len(r) == 12 and (r[0]["tarih"], r[0].get("no")) == ("11.12.2026", "97-1"), "Normal okuma: %r" % [(x["tarih"], x.get("no")) for x in r[:2]])
ok(any(x["konu"] == "Duyuru" for x in r), "Normal: ana sayfa duyurusu yok")

# 2. Sirküler sayfasında bağlantı hatası → önceki sirkülerler korunur
r, log = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: OSError("zaman aşımı")}), ESKI)
ok([x["url"] for x in r if x["konu"] == D.SIRKULER_KONU] == [x["url"] for x in ESKI_S][:len([x for x in r if x["konu"] == D.SIRKULER_KONU])]
   and sum(x["konu"] == D.SIRKULER_KONU for x in r) == len(ESKI_S), "Bağlantı hatası: önceki sirkülerler kayboldu")
ok("::warning::" in log, "Bağlantı hatası: uyarı yazılmadı")

# 3. Boş sayfa → korunur
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: "<html><body></body></html>"}), ESKI)
ok(sum(x["konu"] == D.SIRKULER_KONU for x in r) == len(ESKI_S), "Boş sayfa: önceki sirkülerler kayboldu")

# 4. Bozuk tarih: yalnız bozuklar → korunur; karışık → bozuklar atlanır, geçerliler okunur
bozuk = ('<a href="/MevzuatSirkulerleri/a.pdf"><p> 31.02.2026/98-1 -- OLMAYAN TARİH </p></a>'
         '<a href="/MevzuatSirkulerleri/b.pdf"><p> 2026-12-14/99-1 -- YANLIŞ BİÇİM </p></a>'
         '<a href="/MevzuatSirkulerleri/c.pdf"><p> 32.13.2026/100-1 -- BOZUK </p></a>')
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: bozuk}), ESKI)
ok(sum(x["konu"] == D.SIRKULER_KONU for x in r) == len(ESKI_S), "Yalnız bozuk tarih: önceki sirkülerler kayboldu")
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: bozuk + S26}), [])
ok(not any(x.get("no") in ("98-1", "99-1", "100-1") for x in r) and r[0].get("no") == "97-1", "Karışık bozuk tarih: bozuk kayıt listede")
ana_bozuk = ANA + '<a href="https://www.ismmmo.org.tr/dosya/1/Kurumsal-Dosya/31022026-x.pdf">DUYURU: Olmayan tarihli duyuru metni</a>'
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ana_bozuk, U26: S26}), [])
ok(len(r) == 12, "Ana sayfada bozuk tarih okumayı düşürdü")
t_bozuk = '<a href="/sirkuler/detailPdf/x/y"> Vergi / 31.02.2026/140 Olmayan </a>' + oku("turmob-sirkuler.html")
ok([x["no"] for x in D.turmob_oku(t_bozuk)] == ["137", "136", "135"], "TÜRMOB bozuk tarihli kaydı aldı")

# 5. Ana sayfa okunamazsa hata yükselir (main önceki ismmmo kayıtlarını korur — uçtan uca test 10)
try:
    sessiz(D.ismmmo_hepsi, getirici({}), ESKI)
    ok(False, "Ana sayfa hatası yükselmedi")
except Exception:
    ok(True, "")

# 6. Ana sayfada yıl bağlantısı yok → önceki sirkülerler korunur
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: "<a href='/Home'>Ana</a>"}), ESKI)
ok(sum(x["konu"] == D.SIRKULER_KONU for x in r) == len(ESKI_S), "Yıl bağlantısı yok: önceki sirkülerler kayboldu")

# 7. Yıl geçişi: 2027 sayfası 2 kayıt (+1 mükerrer) → 2026 da okunur, en üstte 2027
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA_2YIL, U27: S27, U26: S26}), [])
ok([x.get("no") for x in r[:2]] == ["02-1", "01-1"] and len(r) == 12 and r[2].get("no") == "97-1", "Yıl geçişi: %r" % [x.get("no") for x in r[:4]])
ok(D.ismmmo_yil_sayfasi(ANA_2YIL) == U27, "En yeni yıl sayfası seçilmedi")
# 2027 sayfası hata → 2026 kullanılır
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA_2YIL, U27: OSError("404"), U26: S26}), [])
ok(r[0].get("no") == "97-1" and len(r) == 12, "Yeni yıl sayfası hatasında önceki yıl kullanılmadı")

# 8. Mükerrer: aynı adres iki kez; aynı (tarih, no) farklı adreste
muk = S26 + ('<a href="/MevzuatSirkulerleri/11122026_mevzuat_sirkuleri_97-1.pdf"><p> 11.12.2026/97-1 -- TEKRAR </p></a>'
             '<a href="/MevzuatSirkulerleri/yeni-adres-97.pdf"><p> 11.12.2026/97-1 -- AYNI NO FARKLI ADRES </p></a>')
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: muk}), [])
ok(sum(1 for x in r if x.get("no") == "97-1") == 1 and len({x["url"] for x in r}) == len(r), "Mükerrer kayıt listede")

# 9. Önceki kayıtlarda bozuk girdi → korunurken elenir
eski_bozuk = ESKI + [{"tarih": "30.02.2026", "no": "x", "konu": D.SIRKULER_KONU, "baslik": "B", "url": "u1"},
                     {"tarih": "01.12.2026", "konu": D.SIRKULER_KONU, "baslik": "", "url": "u2"}, "metin"]
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: OSError("x")}), [x for x in eski_bozuk if isinstance(x, dict)])
ok(not any(x["url"] in ("u1", "u2") for x in r), "Bozuk önceki kayıt korundu")

# 9b. R11: bir yıl sayfası okunamaz, diğeri okunursa o yılın önceki kayıtları korunur
ESKI27 = D.birlestir(D.ismmmo_sirkuler_oku(S27), D.ismmmo_sirkuler_oku(S26))
for hata_turu in (OSError("zaman aşımı"), "<html></html>"):
    r, log = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA_2YIL, U27: hata_turu, U26: S26}), ESKI27)
    ok(any(x.get("no") == "02-1" for x in r) and any(x.get("no") == "01-1" for x in r) and any(x.get("no") == "97-1" for x in r),
       "Yıl sayfası (%s) okunamadı: 2027'ye ait önceki kayıtlar kayboldu" % type(hata_turu).__name__)
    ok("korunuyor" in log, "Yıl sayfası okunamadı: uyarı yok")
# 2026 okunamaz, 2027 okunur (yeni yıl az kayıtlı): 2026'nın önceki kayıtları korunur
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA_2YIL, U27: S27, U26: OSError("x")}), ESKI27)
ok(r[0].get("no") == "02-1" and any(x.get("no") == "97-1" for x in r) and len(r) == 12, "2026 okunamadı: önceki 2026 kayıtları kayboldu")

# 9c. R11: resmî alan adı sınırı
yabanci = ('<a href="https://evil.example/MevzuatSirkulerleri/x.pdf"><p> 18.12.2026/99-1 -- YABANCI ALAN ADI </p></a>'
           '<a href="http://www.ismmmo.org.tr/MevzuatSirkulerleri/h.pdf"><p> 18.12.2026/98-1 -- HTTP </p></a>'
           '<a href="https://ismmmo.org.tr.evil.com/MevzuatSirkulerleri/y.pdf"><p> 18.12.2026/100-1 -- SAHTE ALT ALAN </p></a>'
           '<a href="//www.ismmmo.org.tr/MevzuatSirkulerleri/z.pdf"><p> 17.12.2026/101-1 -- PROTOKOLSÜZ RESMİ </p></a>')
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: yabanci + S26}), [])
ok(not any(x.get("no") in ("99-1", "98-1", "100-1") for x in r), "Resmî olmayan adres listede: %r" % [x["url"] for x in r if x.get("no") in ("99-1", "98-1", "100-1")])
ok(any(x.get("no") == "101-1" and x["url"].startswith("https://www.ismmmo.org.tr/") for x in r), "Protokolsüz resmî adres https'e çevrilmedi")
ana_yab = ANA.replace('href="/Yayin/2026-Mevzuat-Sirkulerleri--17144"', 'href="https://evil.example/Yayin/2027-Mevzuat-Sirkulerleri--1"', 1)
ok(D.ismmmo_yil_sayfasi(ana_yab) == U26, "Yabancı alan adındaki yıl sayfası seçildi")
r, _ = sessiz(D.ismmmo_hepsi, getirici({D.ISMMMO: ANA, U26: OSError("x")}), ESKI + [{"tarih": "18.12.2026", "no": "z", "konu": D.SIRKULER_KONU, "baslik": "Yabancı", "url": "https://evil.example/a.pdf"}])
ok(not any("evil" in x["url"] for x in r), "Önceki kayıtlardaki yabancı adres korundu")
t_yab = '<a href="https://turmob.org.tr.evil.com/sirkuler/detailPdf/x/y"> Vergi / 18.12.2026/140 Sahte </a>' + oku("turmob-sirkuler.html")
ok([x["no"] for x in D.turmob_oku(t_yab)] == ["137", "136", "135"], "TÜRMOB sahte alan adı alındı")

# 10. Uçtan uca: önceki duyurular.json'daki sirkülerler, sirküler dosyası verilmediğinde kaybolmaz;
#     ana sayfa dosyası yoksa ismmmo tamamen korunur
def calis(eski, *dosyalar):
    d = tempfile.mkdtemp()
    json.dump(eski, open(os.path.join(d, "duyurular.json"), "w", encoding="utf-8"), ensure_ascii=False)
    c = subprocess.run([sys.executable, os.path.join(KOK, "araclar", "duyurular.py"), "--yerel", *dosyalar], cwd=d, capture_output=True, text=True)
    o = json.load(open(os.path.join(d, "duyurular.json"), encoding="utf-8"))
    shutil.rmtree(d)
    return c, o
c, o = calis({"turmob": [], "ismmmo": ESKI}, os.path.join(V, "turmob-sirkuler.html"), os.path.join(V, "ismmmo-ana.html"))
ok(sum(x["konu"] == D.SIRKULER_KONU for x in o["ismmmo"]) == len(ESKI_S), "Uçtan uca: sirküler dosyası yokken önceki sirkülerler kayboldu")
c, o = calis({"turmob": [], "ismmmo": ESKI}, os.path.join(V, "turmob-sirkuler.html"), "/yok/ismmmo.html")
ok(o["ismmmo"] == ESKI, "Uçtan uca: ana sayfa okunamazken İSMMMO kayıtları değişti")
c, o = calis({"turmob": [], "ismmmo": []}, os.path.join(V, "turmob-sirkuler.html"), os.path.join(V, "ismmmo-ana.html"),
             os.path.join(V, "ismmmo-sirkuler-2026.html"))
ok(len(o["ismmmo"]) == 12 and o["ismmmo"][0]["no"] == "97-1" and [x["no"] for x in o["turmob"]] == ["137", "136", "135"], "Uçtan uca normal okuma")

print("Duyuru botu testi: %d kontrol" % say[0])
for h in hata:
    print("HATA", h)
print("HATA SAYISI", len(hata))
sys.exit(1 if hata else 0)
