"""TÜRMOB mevzuat sirkülerlerini ve İSMMMO duyurularını duyurular.json dosyasına yazar.

Kaynaklardan biri okunamazsa o kaynağın önceki kayıtları korunur.
İSMMMO (R09/3, 19.12.2026): ana sayfadaki bağlantıların çoğu yazısız görsel olduğu için yalnız
1 kayıt okunuyordu. Artık ana sayfadaki "YYYY Mevzuat Sirkülerleri" sayfası bulunur ve oradaki
sirküler listesi okunur; ana sayfadaki yazılı duyurular da eklenir.
R10/2 (19.12.2026):
  - Sirküler sayfası okunamazsa, boş gelirse ya da hiç geçerli kayıt vermezse daha önce alınmış
    geçerli sirkülerler korunur (kaybolmaz).
  - Takvimde olmayan veya bozuk tarihli kayıtlar atlanır (tüm okumayı düşürmez).
  - Yıl geçişi: en yeni yıl sayfası az kayıt verirse bir önceki yılın sayfası da okunur.
  - Mükerrer kayıt: aynı adres veya aynı (tarih, sirküler no) bir kez.
R11/4 (19.12.2026):
  - Bir yıl sayfası okunamaz ama diğeri okunursa, okunamayan yıla ait önceki sirkülerler korunur.
  - Kaynak adresleri resmî alan adlarıyla sınırlı: turmob.org.tr ve ismmmo.org.tr (https); başka alan
    adına giden bağlantı, yıl sayfası ve önceki kayıt kullanılmaz.
Test için: python3 duyurular.py --yerel turmob.html ismmmo.html [ismmmo-sirkuler.html ...]
"""
import html, json, re, sys, urllib.request
from datetime import datetime, timezone, timedelta
from urllib.parse import urlsplit

TURMOB = "https://www.turmob.org.tr/Sirkuler"
ISMMMO = "https://www.ismmmo.org.tr/"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
ADET = 12
SIRKULER_KONU = "Mevzuat sirküleri"
IZINLI_ALAN = {"turmob": ("turmob.org.tr",), "ismmmo": ("ismmmo.org.tr",)}


def resmi_mi(url, kaynak):
    """Adres https ve ilgili kurumun resmî alan adında (veya alt alan adında) mı?"""
    try:
        p = urlsplit(url)
    except ValueError:
        return False
    host = (p.hostname or "").lower()
    return p.scheme == "https" and any(host == a or host.endswith("." + a) for a in IZINLI_ALAN[kaynak])


def indir(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "tr-TR,tr;q=0.9"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")


def temiz(t):
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def baglantilar(s):
    return re.findall(r"<a[^>]+href=[\"']?([^\"' >]+)[^>]*>(.*?)</a>", s, re.S)


def tarih_al(t):
    """'GG.AA.YYYY' -> datetime; takvimde olmayan veya bozuk tarihte None."""
    try:
        d = datetime.strptime(t, "%d.%m.%Y")
    except (TypeError, ValueError):
        return None
    return d if 2000 <= d.year <= 2100 else None


def tam_adres(href, kok):
    if href.startswith("//"):
        return "https:" + href
    return href if href.startswith("http") else kok + ("" if href.startswith("/") else "/") + href


def turmob_oku(s):
    """'Vergi / 10.11.2026/123 Başlık' biçimindeki sirküler satırları."""
    sonuc, gorulen = [], set()
    for href, metin in baglantilar(s):
        if "/sirkuler/detailPdf/" not in href:
            continue
        t = temiz(metin)
        m = re.match(r"(.+?)\s*/\s*(\d{2}\.\d{2}\.\d{4})\s*/\s*(\d+)\s+(.+)", t)
        if not m or href in gorulen or not tarih_al(m.group(2)):
            continue
        url = tam_adres(href, "https://www.turmob.org.tr")
        if not resmi_mi(url, "turmob"):
            continue
        gorulen.add(href)
        kategori, tarih, no, baslik = m.groups()
        sonuc.append({"tarih": tarih, "no": no, "konu": kategori.strip(), "baslik": baslik.strip(), "url": url})
    return sonuc[:ADET]


def ismmmo_oku(s):
    """Ana sayfadaki duyuru ve mevzuat dosyaları; tarih dosya adındaki GGAAYYYY kısmından."""
    sonuc, gorulen = [], set()
    for href, metin in baglantilar(s):
        m = re.search(r"/dosya/\d+/(Mevzuat|Kurumsal)-Dosya/(\d{2})(\d{2})(\d{4})[-_]", href)
        if not m:
            continue
        baslik = temiz(metin)
        tur, g, a, y = m.groups()
        tarih = f"{g}.{a}.{y}"
        if len(baslik) < 15 or href in gorulen or not tarih_al(tarih):
            continue
        url = tam_adres(href, "https://www.ismmmo.org.tr")
        if not resmi_mi(url, "ismmmo"):
            continue
        gorulen.add(href)
        baslik = re.sub(r"^(DUYURU|Duyuru)\s*:\s*", "", baslik)
        sonuc.append({"tarih": tarih, "konu": "Mevzuat" if tur == "Mevzuat" else "Duyuru", "baslik": baslik, "url": url})
    sonuc.sort(key=lambda x: tarih_al(x["tarih"]), reverse=True)
    return sonuc[:ADET]


def ismmmo_yil_sayfalari(ana):
    """Ana sayfadaki /Yayin/YYYY-Mevzuat-Sirkulerleri--NNN bağlantıları, yeni yıldan eskiye [(yıl, adres)]."""
    adaylar = {}
    for href, _ in baglantilar(ana):
        m = re.search(r"/Yayin/(\d{4})-Mevzuat-Sirkulerleri--\d+", href)
        u = tam_adres(href, "https://www.ismmmo.org.tr")
        if m and resmi_mi(u, "ismmmo"):
            adaylar[int(m.group(1))] = u
    return sorted(adaylar.items(), reverse=True)


def ismmmo_yil_sayfasi(ana):
    """Geriye uyum: en yeni yıl sayfası ya da None."""
    s = ismmmo_yil_sayfalari(ana)
    return s[0][1] if s else None


def ismmmo_sirkuler_oku(s):
    """'GG.AA.YYYY/NN-1 -- BAŞLIK' biçimindeki mevzuat sirkülerleri; bozuk tarihliler atlanır."""
    sonuc, gorulen = [], set()
    for href, metin in baglantilar(s):
        if "/MevzuatSirkulerleri/" not in href or href in gorulen:
            continue
        m = re.match(r"(\d{2}\.\d{2}\.\d{4})\s*/\s*([\d-]+)\s*-+\s*(.+)", temiz(metin))
        if not m or not tarih_al(m.group(1)) or not m.group(3).strip():
            continue
        url = tam_adres(href, "https://www.ismmmo.org.tr")
        if not resmi_mi(url, "ismmmo"):
            continue
        gorulen.add(href)
        tarih, no, baslik = m.groups()
        sonuc.append({"tarih": tarih, "no": no, "konu": SIRKULER_KONU, "baslik": baslik.strip(), "url": url})
    return sonuc


def birlestir(*listeler, kaynak="ismmmo"):
    """Tarihe göre (yeniden eskiye) tek liste; aynı adres veya aynı (tarih, no) bir kez; bozuk tarih ve resmî
    alan adı dışındaki adres atlanır."""
    adres, anahtar, out = set(), set(), []
    for liste in listeler:
        for x in liste or []:
            if not isinstance(x, dict) or not tarih_al(x.get("tarih")) or not x.get("url") or not x.get("baslik"):
                continue
            if not resmi_mi(x["url"], kaynak):
                continue
            k = (x["tarih"], x.get("no")) if x.get("no") else None
            if x["url"] in adres or (k and k in anahtar):
                continue
            adres.add(x["url"])
            if k:
                anahtar.add(k)
            out.append(x)
    out.sort(key=lambda x: tarih_al(x["tarih"]), reverse=True)
    return out[:ADET]


def ismmmo_hepsi(getir, eski_ismmmo=None):
    """getir(url) -> html. Ana sayfa okunamazsa hata yükselir (çağıran önceki kayıtları korur)."""
    ana = getir(ISMMMO)
    duyurular = ismmmo_oku(ana)
    onceki = [x for x in (eski_ismmmo or []) if isinstance(x, dict) and x.get("konu") == SIRKULER_KONU]
    sirkuler, sorun, basarisiz = [], None, set()
    try:
        sayfalar = ismmmo_yil_sayfalari(ana)
        if not sayfalar:
            raise ValueError("ana sayfada YYYY Mevzuat Sirkülerleri bağlantısı yok")
        for yil, adres in sayfalar[:2]:
            try:
                okunan = ismmmo_sirkuler_oku(getir(adres))
                if not okunan:
                    raise ValueError("geçerli kayıt yok")
            except Exception as e:  # bir yıl sayfası düşerse diğeri denenir; o yılın önceki kayıtları korunur
                sorun = "%d sayfası okunamadı: %s" % (yil, e)
                basarisiz.add(yil)
                okunan = []
            sirkuler += okunan
            if len(sirkuler) >= ADET and not basarisiz:
                break
        if not sirkuler:
            raise ValueError(sorun or "sirküler sayfasında geçerli kayıt yok")
        if basarisiz:
            korunan = [x for x in onceki if tarih_al(x.get("tarih")) and tarih_al(x["tarih"]).year in basarisiz]
            print("::warning::İSMMMO %s okunamadı; bu yıla ait önceki %d sirküler korunuyor" % (sorun, len(korunan)))
            sirkuler += korunan
        print("ismmmo sirküler", len(sirkuler), "· ana sayfa duyuru", len(duyurular))
    except Exception as e:
        print("::warning::İSMMMO sirküler sayfası kullanılamadı (%s); önceki %d sirküler korunuyor" % (e, len(onceki)))
        sirkuler = onceki
    if not sirkuler and not duyurular:
        raise ValueError("İSMMMO'dan geçerli kayıt yok")
    return birlestir(sirkuler, duyurular)


def tazelik_uyarisi(ad, kayitlar, gun=21):
    tarihler = [tarih_al(x.get("tarih")) for x in kayitlar or []]
    tarihler = [t for t in tarihler if t]
    if not tarihler:
        return
    en_yeni = max(tarihler)
    fark = (datetime.now() - en_yeni).days
    if fark > gun:
        print("::warning::%s en yeni kayıt %d gün önce (%s); kaynak sayfa yapısı değişmiş olabilir" % (ad, fark, en_yeni.strftime("%d.%m.%Y")))


def yerel_getirici(argv):
    """--yerel turmob.html ismmmo.html [sirkuler-1.html sirkuler-2.html]: yıl sayfaları sırayla dosyalardan."""
    dosyalar = argv[argv.index("--yerel") + 1:]
    oku = lambda p: open(p, encoding="utf-8", errors="replace").read()
    sirasi = iter(dosyalar[2:])

    def getir(url):
        if url == TURMOB:
            return oku(dosyalar[0])
        if url == ISMMMO:
            return oku(dosyalar[1])
        try:
            return oku(next(sirasi))
        except StopIteration:
            raise OSError("yerel sirküler dosyası verilmedi")
    return getir


def main():
    try:
        eski = json.load(open("duyurular.json", encoding="utf-8"))
    except Exception:
        eski = {"turmob": [], "ismmmo": []}
    getir = yerel_getirici(sys.argv) if "--yerel" in sys.argv else indir
    yeni = {}
    for anahtar in ("turmob", "ismmmo"):
        try:
            if anahtar == "turmob":
                kayitlar = birlestir(turmob_oku(getir(TURMOB)), kaynak="turmob")
            else:
                kayitlar = ismmmo_hepsi(getir, eski.get("ismmmo", []))
            if not kayitlar:
                raise ValueError("kayıt bulunamadı")
            yeni[anahtar] = kayitlar
            print(anahtar, len(kayitlar), "kayıt")
            tazelik_uyarisi(anahtar, kayitlar)
        except Exception as e:
            print(anahtar, "OKUNAMADI, önceki kayıtlar korunuyor:", e)
            yeni[anahtar] = eski.get(anahtar, [])
    if yeni["turmob"] == eski.get("turmob") and yeni["ismmmo"] == eski.get("ismmmo"):
        print("değişiklik yok")
        return
    yeni["guncelleme"] = datetime.now(timezone(timedelta(hours=3))).strftime("%d.%m.%Y %H:%M")
    json.dump(yeni, open("duyurular.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
