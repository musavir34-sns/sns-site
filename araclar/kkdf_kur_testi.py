"""KKDF kur önerisi — tescil tarihine bağlı TCMB döviz alış kuru (D007-38, R04-4, 12.12.2026).

`kur_onerisi()` İthalat 2.0 için taslak referanstır; canlı motorda kur kullanıcı girdisidir ve değişmedi.
Kurallar: araclar/kkdf_kur_senaryolari.json "aciklama". Her sonuç 'kesin değil' işaretlidir (takip 2 🟡).
Kullanım (depo kökünde): python3 araclar/kkdf_kur_testi.py   · Çıkış kodu: hata varsa 1.
"""
import json
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
V = json.loads((KOK / "araclar" / "kkdf_kur_senaryolari.json").read_text(encoding="utf-8"))


def kur_onerisi(tescil, para, kurlar, kullanici_kur=None):
    if not tescil:
        return {"durum": "tahmini: tescil tarihi bekleniyor", "kesinlik": "kesin değil"}
    aday = [k for k in kurlar if k["gecerli"] == tescil and k["para"] == para
            and k.get("kaynak") == "TCMB" and k.get("doviz_alis") is not None]
    if not aday:
        r = {"durum": "kur bulunamadı", "not": "tescil günü için geçerli TCMB döviz alış kaydı yok; otomatik geçiş yapılmaz (araştırma açık)"}
    else:
        k = aday[0]
        r = {"durum": "öneri", "kur": k["doviz_alis"], "yayim": k["yayim"], "gecerli": k["gecerli"], "kaynak": "TCMB döviz alış (gösterge)"}
    if kullanici_kur is not None:
        r = {"durum": "kullanıcı kuru", "kur": kullanici_kur, "oneri": r.get("kur"), "not": "kullanıcı tescil tarihli öneriden farklı kur girdi"}
    r["kesinlik"] = "kesin değil"
    return r


def calistir(yaz=True):
    dogru = 0
    for s in V["senaryolar"]:
        r = kur_onerisi(s["tescil"], s["para"], V["kurlar"], s.get("kullanici_kur"))
        ok = all(r.get(a) == b for a, b in s["beklenen"].items()) and r["kesinlik"] == "kesin değil"
        dogru += ok
        if yaz:
            print(f"{s['kod']} {'TAMAM' if ok else 'HATA '}  {s['ad']} → {r['durum']}" + (f" {r['kur']}" if r.get("kur") else "")
                  + ("" if ok else f"  beklenen {s['beklenen']}"))
    return dogru, len(V["senaryolar"])


if __name__ == "__main__":
    d, n = calistir()
    print(f"Mevzuata uygun sonuç (2014/6852 md. 1/1, taslak): {d}/{n}")
    sys.exit(0 if d == n else 1)
