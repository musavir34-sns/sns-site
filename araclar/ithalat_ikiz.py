"""İthalat Maliyeti aracının bugünkü hesap motorunun Python ikizi (SNS-D003/D007, plan 18 §9).

Canlı sayfadaki JavaScript'e (kaynak/hesap/ithalat.html, hes(); kaynak/hesap/_ortak.js, HM.sayi/HM.f)
satır satır karşılık gelir. Sayfayı değiştirmez; yalnız test vektörlerini bağımsız olarak yeniden hesaplar.

Çalıştırma (depo kökünde):  python3 araclar/ithalat_ikiz.py
Beklenen çıktı: her vektör için "TAMAM"; hata varsa çıkış kodu 1.
"""
import json, math, re, sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def sayi(v):
    """HM.sayi ile aynı (bilinen belirsizlikleri dahil, bkz. D007-15/16)."""
    if v is None:
        return math.nan
    v = re.sub(r"\s", "", str(v).strip())
    if not v:
        return math.nan
    if "," in v:
        v = v.replace(".", "").replace(",", ".", 1)
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", v):
        v = v.replace(".", "")
    m = re.match(r"[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?", v)  # parseFloat: baştaki sayıyı alır
    return float(m.group(0)) if m else math.nan


def z(v):
    return v if math.isfinite(v) else 0.0


def f(n, d=2):
    """HM.f: tr-TR, binlik nokta, ondalık virgül, yarım yukarı."""
    if not math.isfinite(n):
        return "–"
    q = Decimal(repr(n)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    tam, _, kes = f"{abs(q):f}".partition(".")
    tam = f"{int(tam):,}".replace(",", ".")
    return ("-" if q < 0 else "") + tam + ("," + kes if d else "")


def hesapla(g):
    S = lambda k: sayi(g.get(k, ""))
    kur, fob, nv, sg = S("i-kur"), z(S("i-fob")), z(S("i-nav")), z(S("i-sig"))
    cifD = fob + nv + sg
    gk = cifD * kur
    gv = gk * z(S("i-gv")) / 100
    igv = gk * z(S("i-igv")) / 100
    harc, once, sonra = z(S("i-harc")), z(S("i-once")), z(S("i-sonra"))
    otvM = gk + gv + igv + harc + once
    otv = otvM * z(S("i-otv")) / 100
    kdvM = otvM + otv
    kdv = kdvM * float(g.get("i-kdv", "20")) / 100
    indir = g.get("i-indir", "1") == "1"
    vergi = gv + igv + otv + harc + kdv
    mal = gk + gv + igv + otv + harc + once + sonra + (0 if indir else kdv)
    mik = S("i-mik")
    ok = cifD > 0 and kur > 0
    tl = lambda v: f(v) + " TL" if ok else "–"
    return {
        "vergi": tl(vergi),
        "mal": tl(mal),
        "birim": f(mal / mik) + " TL" if ok and mik > 0 else "–",
    }


def main():
    v = json.loads((Path(__file__).parent / "ithalat_vektorler.json").read_text(encoding="utf-8"))
    hata = 0
    for t in v["regresyon"]:
        g = dict(v["taban"], **t["degisen"])
        s = hesapla(g)
        ok = s == t["beklenen"]
        hata += not ok
        print(f"{t['kod']} {'TAMAM' if ok else 'FARK'}  {t['ad']}" + ("" if ok else f"\n   beklenen {t['beklenen']}\n   bulunan  {s}"))
    for t in v["bilinen_hatali"]:
        b = sayi(t["girdi"])
        ok = b == t["bugun"]
        hata += not ok
        print(f"{t['kod']} {'TAMAM' if ok else 'FARK'}  '{t['girdi']}' bugün {b} (2.0: {t['2.0']})")
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()
