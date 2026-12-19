#!/usr/bin/env python3
"""SNS-D011 merkezî parametre deposu, prototip (SNS-MASTER-R09 madde 2).

Canlı araçlara bağlı DEĞİLDİR. Sorgu kuralı:
  al(depo, kod, tarih) ->
    {"durum": "yururlukte", "deger": ..., "dayanak": ..., "kayit": {...}}
    {"durum": "ilan_edilmedi", "deger": None, "dayanak": ...}
    {"durum": "kayit_yok", "deger": None}
  Önceki yıla ya da en yakın kayda DÜŞÜLMEZ: tarihi kapsayan kayıt yoksa
  "kayit_yok", ilan edilmemişse "ilan_edilmedi" döner.
`tarih` "YYYY-AA-GG" ya da yıl (int / "YYYY"); yıl verilirse o yılın 1 Ocak'ı esas alınır.
"""
import json, os, re

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YOL = os.path.join(KOK, "kaynak", "parametreler", "vergi-parametreleri.json")


def yukle(yol=YOL):
    return json.load(open(yol, encoding="utf-8"))


def _tarih(t):
    t = str(t)
    if re.fullmatch(r"\d{4}", t):
        return t + "-01-01"
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", t):
        raise ValueError("tarih YYYY veya YYYY-AA-GG olmalı: %r" % t)
    return t


def al(depo, kod, tarih):
    p = depo["parametreler"].get(kod)
    if p is None:
        return {"durum": "kayit_yok", "deger": None}
    t = _tarih(tarih)
    for k in p["kayitlar"]:
        bas, bit = k["gecerlilik_baslangic"], k["gecerlilik_bitis"]
        if bas <= t and (bit is None or t <= bit):
            if k["durum"] == "ilan_edilmedi":
                return {"durum": "ilan_edilmedi", "deger": None, "dayanak": k.get("dayanak")}
            return {"durum": "yururlukte", "deger": k["deger"], "dayanak": k["dayanak"], "kayit": k}
    return {"durum": "kayit_yok", "deger": None}


def tarife_vergi(dilimler, matrah):
    """Artan oranlı tarife: [[üst sınır|None, oran], ...] -> vergi (kuruş yuvarlaması yok)."""
    v, alt = 0.0, 0.0
    for ust, oran in dilimler:
        ust = float("inf") if ust is None else ust
        if matrah > alt:
            v += (min(matrah, ust) - alt) * oran
        alt = ust
    return v


if __name__ == "__main__":
    import sys
    d = yukle()
    print(json.dumps(al(d, sys.argv[1], sys.argv[2]), ensure_ascii=False))
