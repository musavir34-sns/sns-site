"""KKDF transfer zamanlaması — 2011/16 ön değerlendirme senaryoları (D007-39, 12.12.2026).

`on_degerlendir()` İthalat 2.0 için taslak referanstır; canlı motorda bu kural yoktur. Kurallar ve kaynaklar:
araclar/kkdf_transfer_senaryolari.json "aciklama". Yürürlük zinciri tamamlanmadığı için (takip 1) her sonuç
'kesin değil' işaretlidir; test bunu da denetler.
Kullanım (depo kökünde): python3 araclar/kkdf_transfer_testi.py   · Çıkış kodu: hata varsa 1.
"""
import datetime as dt
import json
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
V = json.loads((KOK / "araclar" / "kkdf_transfer_senaryolari.json").read_text(encoding="utf-8"))
TATIL = {dt.date.fromisoformat(t) for t in V["resmi_tatiller"]}
VADELI = {"Mal Mukabili", "Kabul Kredili", "Vadeli Akreditif"}
TABI_DEGIL = {"Vesaik Mukabili", "Akreditif"}
YURURLUK_ZINCIRI_TAMAM = False  # takip 1 kapanmadan True yapılmaz


def _son_gun(odeme, cumartesi):
    """İşlem günü sayılmaz; 2. iş günü. İş günü: pazar ve resmî tatil değil; cumartesi parametreye bağlı."""
    g, n = odeme, 0
    while n < 2:
        g += dt.timedelta(days=1)
        if g.weekday() == 6 or g in TATIL or (g.weekday() == 5 and not cumartesi):
            continue
        n += 1
    return g


def on_degerlendir(s):
    d = lambda k: dt.date.fromisoformat(s[k]) if s.get(k) else None
    sekil, tescil, odeme, transfer = s["odeme_sekli"], d("tescil"), d("odeme"), d("transfer")
    if sekil in VADELI:
        sonuc, gerekce = "KKDF var", "vadeli ödeme şekli"
    elif sekil in TABI_DEGIL:
        sonuc, gerekce = "KKDF yok", "ödeme şekli KKDF'ye tabi değil"
    elif odeme is None:
        sonuc, gerekce = "belirsiz", "bankaya yatırma tarihi yok"
    elif odeme > tescil:
        sonuc, gerekce = "KKDF var", "bedel tescilden sonra yatırıldı"
    elif transfer is None:
        sonuc, gerekce = "belirsiz", "transfer tarihi yok (tevsik bekleniyor)"
    elif transfer <= tescil:
        sonuc, gerekce = "KKDF yok", "transfer tescilden önce veya tescil günü (valör istisnası)"
    else:
        c = s.get("cumartesi_is_gunu")
        sinirlar = {_son_gun(odeme, x) for x in ([c] if c is not None else [False, True])}
        if all(transfer <= g for g in sinirlar):
            sonuc, gerekce = "KKDF yok", "iki iş günü içinde transfer"
        elif all(transfer > g for g in sinirlar):
            sonuc, gerekce = "KKDF var", "iki iş günü aşıldı ve transfer tescilden sonra"
        else:
            sonuc, gerekce = "belirsiz", "sonuç cumartesinin iş günü sayılmasına bağlı"
    return {"on_degerlendirme_2011_16": sonuc, "gerekce": gerekce,
            "kesinlik": "kesin" if YURURLUK_ZINCIRI_TAMAM else "kesin değil",
            "not": "" if YURURLUK_ZINCIRI_TAMAM else "mevzuat doğrulaması bekliyor"}


def calistir(yaz=True):
    dogru = 0
    for s in V["senaryolar"]:
        r = on_degerlendir(s)
        ok = r["on_degerlendirme_2011_16"] == s["beklenen"] and r["kesinlik"] == "kesin değil"
        dogru += ok
        if yaz:
            print(f"{s['kod']} {'TAMAM' if ok else 'HATA '}  {s['ad']} → {r['on_degerlendirme_2011_16']} ({r['gerekce']}; {r['kesinlik']})"
                  + ("" if ok else f"  beklenen {s['beklenen']}"))
    return dogru, len(V["senaryolar"])


if __name__ == "__main__":
    d, n = calistir()
    print(f"Mevzuata uygun sonuç (2011/16 ön değerlendirme): {d}/{n} · kesin karar verilen senaryo: 0")
    sys.exit(0 if d == n else 1)
