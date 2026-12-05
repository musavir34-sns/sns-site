"""TCMB gösterge niteliğindeki döviz kurlarını kurlar.json dosyasına yazar.

Dosya biçimi (geriye uyumlu; mevcut alanlar değişmedi):
  tarih, kurlar (alış), satis, parite   -> bugünkü TCMB bülteni
  onceki: {tarih, kurlar, satis, parite} -> bir önceki TCMB bülteni (yalnız güvenilir biçimde bulunabildiyse)
Önceki bülten sırası: (1) mevcut kurlar.json daha eski bir bülteni taşıyorsa o; (2) aynı gün yeniden
çalışıyorsa mevcut 'onceki' korunur; (3) yoksa TCMB arşivinden (kurlar/YYYYMM/DDMMYYYY.xml) en fazla 10 gün geriye.
Bulunamazsa 'onceki' yazılmaz; sitede değişim yüzdesi de gösterilmez.
"""
import datetime as dt, json, os, urllib.request, xml.etree.ElementTree as ET

KODLAR = ["USD", "EUR", "GBP", "QAR", "AED", "SAR", "CNY", "CHF", "JPY", "RUB"]
URL = "https://www.tcmb.gov.tr/kurlar/today.xml"
ARSIV = "https://www.tcmb.gov.tr/kurlar/{:%Y%m}/{:%d%m%Y}.xml"
DOSYA = os.environ.get("KUR_DOSYA", "kurlar.json")


def getir(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (snsdanismanlik.com.tr kur bandi)"})
    return urllib.request.urlopen(req, timeout=30).read()


def coz(xml_bayt):
    kok = ET.fromstring(xml_bayt)
    kurlar, satis, capraz = {}, {}, {}
    for c in kok.findall("Currency"):
        kod = c.get("CurrencyCode")
        if kod in KODLAR:
            alis = (c.findtext("ForexBuying") or "").strip()
            birim = float((c.findtext("Unit") or "1").strip() or 1)
            sat = (c.findtext("ForexSelling") or "").strip()
            if alis:
                kurlar[kod] = f"{float(alis) / birim:.4f}"
            if sat:
                satis[kod] = f"{float(sat) / birim:.4f}"
            # TCMB çapraz kurları: EUR ve GBP için 1 birim = x USD, diğerleri için 1 USD = x birim
            cro = (c.findtext("CrossRateOther") or "").strip()
            cru = (c.findtext("CrossRateUSD") or "").strip()
            if kod in ("EUR", "GBP") and cro:
                capraz[kod + "/USD"] = float(cro)
            elif cru:
                capraz["USD/" + kod] = float(cru)
    # çapraz kur yoksa ya da alış kurlarından hesaplanan değerden %3'ten fazla saparsa hesaplanan değer kullanılır
    hesap = {}
    if all(x in kurlar for x in ("USD", "EUR", "GBP", "QAR")):
        u = float(kurlar["USD"])
        hesap = {"EUR/USD": float(kurlar["EUR"]) / u, "GBP/USD": float(kurlar["GBP"]) / u, "USD/QAR": u / float(kurlar["QAR"])}
    parite = {}
    for ad in ("EUR/USD", "GBP/USD", "USD/QAR"):
        v = capraz.get(ad)
        if ad in hesap and (v is None or abs(v / hesap[ad] - 1) > 0.03):
            v = hesap[ad]
        if v:
            parite[ad] = round(v, 4)
    capraz.update({x: parite[x] for x in parite})
    if "EUR/USD" in capraz and "GBP/USD" in capraz:
        parite["EUR/GBP"] = round(capraz["EUR/USD"] / capraz["GBP/USD"], 4)
    return {"tarih": kok.get("Tarih"), "kurlar": kurlar, "satis": satis, "parite": parite}


def gun(tarih):
    try:
        return dt.datetime.strptime(tarih or "", "%d.%m.%Y").date()
    except ValueError:
        return None


def bulten_mi(v):
    return isinstance(v, dict) and gun(v.get("tarih")) and isinstance(v.get("kurlar"), dict) and "USD" in v["kurlar"]


def onceki_bul(yeni, eski, getir_=getir):
    bugun = gun(yeni["tarih"])
    if bugun is None:
        return None
    if bulten_mi(eski) and gun(eski["tarih"]) < bugun:
        return {k: eski.get(k, {}) for k in ("tarih", "kurlar", "satis", "parite")}
    if bulten_mi(eski) and gun(eski["tarih"]) == bugun and bulten_mi(eski.get("onceki")) and gun(eski["onceki"]["tarih"]) < bugun:
        return eski["onceki"]
    for geri in range(1, 11):  # hafta sonu ve resmî tatiller için en fazla 10 gün
        g = bugun - dt.timedelta(days=geri)
        try:
            v = coz(getir_(ARSIV.format(g, g)))
        except Exception:
            continue
        if bulten_mi(v) and gun(v["tarih"]) < bugun:
            return v
    return None


def main():
    yeni = coz(getir(URL))
    if "USD" not in yeni["kurlar"]:
        raise SystemExit("USD kuru bulunamadi, dosya degistirilmedi")
    try:
        eski = json.load(open(DOSYA, encoding="utf-8"))
    except Exception:
        eski = None
    onc = onceki_bul(yeni, eski)
    if onc:
        yeni["onceki"] = onc
    json.dump(yeni, open(DOSYA, "w"), ensure_ascii=False)
    print(yeni["tarih"], yeni["kurlar"], yeni["satis"], yeni["parite"], "onceki:", (onc or {}).get("tarih"))


if __name__ == "__main__":
    main()
