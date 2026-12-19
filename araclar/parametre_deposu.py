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
R10: tarih gerçek takvimde olmalı (30.02 reddedilir); Arapça (٠-٩) ve Farsça (۰-۹) rakamlar
önce ASCII'ye çevrilir. Sonuçta "teyit" alanı (resmi / teyit_bekliyor) döner.
tarife_vergi negatif, sayı olmayan veya sonsuz matrahı reddeder (sessizce 0 üretmez).
"""
import datetime, json, math, os, re

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YOL = os.path.join(KOK, "kaynak", "parametreler", "vergi-parametreleri.json")


def yukle(yol=YOL):
    return json.load(open(yol, encoding="utf-8"))


RAKAM = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def _tarih(t):
    if isinstance(t, bool) or not isinstance(t, (int, str)):
        raise ValueError("tarih metin veya yıl olmalı: %r" % (t,))
    t = str(t).strip().translate(RAKAM)
    if re.fullmatch(r"[0-9]{4}", t):
        t = t + "-01-01"
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", t):
        raise ValueError("tarih YYYY veya YYYY-AA-GG olmalı: %r" % t)
    y, a, g = map(int, t.split("-"))
    try:
        datetime.date(y, a, g)
    except ValueError:
        raise ValueError("takvimde olmayan tarih: %r" % t)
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
            return {"durum": "yururlukte", "deger": k["deger"], "dayanak": k["dayanak"],
                    "teyit": k.get("kaynak_teyidi"), "kayit": k}
    return {"durum": "kayit_yok", "deger": None}


def tarife_vergi(dilimler, matrah):
    """Artan oranlı tarife: [[üst sınır|None, oran], ...] -> vergi (kuruş yuvarlaması yok).
    Matrah sayı, sonlu ve 0 veya pozitif olmalı; aksi hâlde ValueError (sessiz 0 yok)."""
    if isinstance(matrah, bool) or not isinstance(matrah, (int, float)) or not math.isfinite(matrah) or matrah < 0:
        raise ValueError("geçersiz matrah: %r" % (matrah,))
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
