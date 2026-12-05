"""kurlar.py için ağsız test (önceki bülten mantığı ve geriye uyumluluk). Çalıştırma: python3 araclar/kurlar_testi.py"""
import importlib.util, json, pathlib, sys
sp = importlib.util.spec_from_file_location("kurlar", pathlib.Path(__file__).with_name("kurlar.py")); K = importlib.util.module_from_spec(sp); sp.loader.exec_module(K)


def xml(tarih, usd, eur="54.00", gbp="65.00", qar="13.80"):
    c = lambda k, a, s, u="", o="": f'<Currency CurrencyCode="{k}"><Unit>1</Unit><ForexBuying>{a}</ForexBuying><ForexSelling>{s}</ForexSelling><CrossRateUSD>{u}</CrossRateUSD><CrossRateOther>{o}</CrossRateOther></Currency>'
    return (f'<Tarih_Date Tarih="{tarih}">' + c("USD", usd, usd) + c("EUR", eur, eur, o="1.08") + c("GBP", gbp, gbp, o="1.29") + c("QAR", qar, qar, u="3.64") + '</Tarih_Date>').encode()


hata = 0
def kontrol(ad, kosul):
    global hata; hata += not kosul; print(("TAMAM " if kosul else "HATA  ") + ad)

bugun = K.coz(xml("04.12.2026", "50.8084"))
kontrol("bugünkü alanlar aynı", set(bugun) == {"tarih", "kurlar", "satis", "parite"} and bugun["kurlar"]["USD"] == "50.8084")
eski = K.coz(xml("03.12.2026", "50.7936"))
kontrol("1) eski dosya önceki gün → onceki o", K.onceki_bul(bugun, eski, lambda u: 1 / 0)["tarih"] == "03.12.2026")
ayni = dict(bugun, onceki=eski)
kontrol("2) aynı gün yeniden çalışma → mevcut onceki korunur", K.onceki_bul(bugun, ayni, lambda u: 1 / 0)["tarih"] == "03.12.2026")
kontrol("2b) aynı gün, onceki yok, arşiv yok → None", K.onceki_bul(bugun, bugun, lambda u: 1 / 0) is None)
istenen = []
def arsiv(u):
    istenen.append(u)
    if u.endswith("/202612/03122026.xml"): return xml("03.12.2026", "50.7936")
    raise OSError("404")
kontrol("3) dosya yok → TCMB arşivinden önceki iş günü", K.onceki_bul(bugun, None, arsiv)["tarih"] == "03.12.2026" and istenen[0].endswith("/202612/03122026.xml"))
pzt = K.coz(xml("07.12.2026", "50.9"))
istenen.clear(); kontrol("3b) pazartesi: cumartesi/pazar atlanır, cuma bulunur", K.onceki_bul(pzt, None, lambda u: arsiv(u) if "04122026" not in u else xml("04.12.2026", "50.8084"))["tarih"] == "04.12.2026")
kontrol("geleceğe ait 'eski' kabul edilmez", K.onceki_bul(bugun, K.coz(xml("05.12.2026", "51")), lambda u: 1 / 0) is None)
kontrol("bozuk eski dosya → arşive düşer", K.onceki_bul(bugun, {"tarih": "x"}, arsiv)["tarih"] == "03.12.2026")
kontrol("10 günde bulunamazsa → None", K.onceki_bul(bugun, None, lambda u: (_ for _ in ()).throw(OSError())) is None)
sys.exit(1 if hata else 0)
