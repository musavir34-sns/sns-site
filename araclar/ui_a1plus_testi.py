"""ui_a1plus için ağsız birim testleri (gündem güncelliği, kur değişimi). Çalıştırma (depo kökünde, site derlenmişken): python3 araclar/ui_a1plus_testi.py"""
import datetime as dt, importlib.util, json, pathlib, sys
sp = importlib.util.spec_from_file_location("u", pathlib.Path(__file__).with_name("ui_a1plus.py")); U = importlib.util.module_from_spec(sp); sp.loader.exec_module(U)
hata = 0
def k(ad, kosul, ek=""):
    global hata; hata += not kosul; print(("TAMAM " if kosul else "HATA  ") + ad + (" · " + str(ek) if ek else ""))

bugun = dt.date.today()
og = U.gundem_ogeleri("tr", bugun)
k("TR gündem: başlık var ve en çok 8", 0 < len(og) <= 8, len(og))
k("TR gündem: hepsinin tarihi var, süresi geçmemiş", all(x[3] and x[4] >= bugun for x in og))
k("TR gündem: yeniden eskiye sıralı", [x[3] for x in og] == sorted([x[3] for x in og], reverse=True))
ileri = bugun + dt.timedelta(days=400)
k("400 gün sonra: hiçbir başlık kalmaz", U.gundem_ogeleri("tr", ileri) == [])
mevzuat = [x for x in og if x[0] in U.MEVZUAT_KONU]
k("mevzuat başlıklarında pencere 120 gün", all((x[4] - x[3]).days <= 120 for x in mevzuat), len(mevzuat))
duyuru = [x for x in og if x[0] in ("TÜRMOB", "İSMMMO")]
k("duyurularda pencere 30 gün", all((x[4] - x[3]).days == 30 for x in duyuru), len(duyuru))
for d in ("en", "ar", "fa"):
    k(d + " gündem: başlık var", len(U.gundem_ogeleri(d, bugun)) > 0)
K = {"tarih": "04.12.2026", "kurlar": {"USD": "50.8084", "EUR": "54.8849"}, "parite": {"EUR/USD": 1.0802}}
k("önceki bülten yok → değişim yok", all(x[2] is None for x in U.kur_ogeleri(K)[0]))
K2 = dict(K, onceki={"tarih": "03.12.2026", "kurlar": {"USD": "50.7936"}, "parite": {}})
r = {x[0]: x[2] for x in U.kur_ogeleri(K2)[0]}
k("önceki bültende EUR yok → yalnız USD'de değişim", r["USD"] is not None and r["EUR"] is None and r["EUR/USD"] is None)
K3 = dict(K, onceki={"tarih": "05.12.2026", "kurlar": {"USD": "50"}})
k("önceki bülten tarihi bugünden sonra → yok sayılır", all(x[2] is None for x in U.kur_ogeleri(K3)[0]))
k("TR sayı biçimi", U.sayi(50.8084, 4, "tr") == "50,8084" and U.yuzde(-0.2, "tr") == "%0,20")
k("EN/AR/FA sayı biçimi", U.sayi(1234.5, 2, "en") == "1,234.50" and U.yuzde(0.03, "ar") == "0.03%")
sys.exit(1 if hata else 0)
