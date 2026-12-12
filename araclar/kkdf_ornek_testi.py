"""2018/4 Genelgesi Ek-1 Örnek 1 ve 2 — KKDF kalem dağıtımı resmî regresyon testi (D007-37, 12.12.2026).

Bu dosyadaki `dagit()` İthalat 2.0 için **taslak referans uygulamadır**; canlı hesap motorunda karma ödeme ve kalem
bazlı KKDF yoktur. 2.0 motoru yazıldığında aynı vektörler o motora da uygulanır (N-33).
Kurallar: araclar/kkdf_2018_4_ornekleri.json "aciklama". Transfer süresi kuralı dahil değildir (takip 1, D007-36).
Kullanım (depo kökünde): python3 araclar/kkdf_ornek_testi.py   · Çıkış kodu: hata varsa 1.
"""
import json
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
V = json.loads((KOK / "araclar" / "kkdf_2018_4_ornekleri.json").read_text(encoding="utf-8"))
PESIN = set(V["pesin_grubu"]); AYRI = set(V["ayri_degerlendirilen"])


def dagit(odemeler, kalemler, oran):
    """Ödeme şekillerini (Bedelsiz ve Özel Takas hariç) kalemlere toplam içindeki oranlarıyla dağıtır; KKDF vadeli paylardan."""
    genel = {k: v for k, v in odemeler.items() if k not in AYRI}
    taban = sum(k["tutar"] for k in kalemler if not k.get("ozel"))
    if abs(sum(genel.values()) - taban) > 0.005:
        raise ValueError("ödeme toplamı (bedelsiz ve özel takas hariç) kalem toplamına eşit değil: %s ≠ %s" % (sum(genel.values()), taban))
    sonuc = []
    for k in kalemler:
        if k.get("ozel"):
            r = {k["ozel"]: k["tutar"]}
            matrah = k["tutar"] if k["ozel"] == "Özel Takas" else None   # özel takas: müstakil beyan; bedelsiz: beyan yok
        else:
            r = {s: tutar * k["tutar"] / taban for s, tutar in genel.items()}
            vadeli = sum(v for s, v in r.items() if s not in PESIN)
            matrah = None if k["istisna"] else vadeli
        r["kkdf_matrah"] = matrah
        r["kkdf"] = None if matrah is None else round(matrah * oran, 2)
        sonuc.append(r)
    return sonuc


def calistir(yaz=True):
    """(doğru örnek, toplam örnek). Bir örnek, bütün kalem alanları tutarsa doğru sayılır."""
    dogru = 0
    for o in V["ornekler"]:
        s = dagit(o["odemeler"], o["kalemler"], o["oran"])
        hata = 0
        for k, r in zip(o["kalemler"], s):
            for alan, b in k["beklenen"].items():
                if alan == "musstakil_beyan":
                    continue
                g = r.get(alan)
                tol = 0.1 if alan in ("Peşin", "Vesaik Mukabili") else 0.01
                ok = (b is None and g is None) or (b is not None and g is not None and abs(g - b) <= tol)
                hata += not ok
                if not ok and yaz:
                    print("HATA  %s · kalem %s · %s: beklenen %s, bulunan %s" % (o["ad"], k["no"], alan, b, g))
        dogru += not hata
        if yaz:
            print("%s %s · toplam KKDF %.2f TL" % ("TAMAM" if not hata else "HATA ", o["ad"], sum(r["kkdf"] or 0 for r in s)))
    return dogru, len(V["ornekler"])


def main():
    d, n = calistir()
    print("Mevzuata uygun sonuç (2018/4 Ek-1): %d/%d" % (d, n))
    sys.exit(0 if d == n else 1)


if __name__ == "__main__":
    main()
