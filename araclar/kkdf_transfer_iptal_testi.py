"""KKDF transfer iptali / gerçekleştirilememe — ilk ve sonraki ödeme durumu ayrı (D007-42, R04-4, 12.12.2026).

`yeniden_degerlendir()` İthalat 2.0 için taslak referanstır; canlı motorda yoktur. Gecikme, faiz ve ceza hesaplanmaz.
Kurallar: araclar/kkdf_transfer_iptal_senaryolari.json "aciklama". İlk durum kkdf_transfer_testi.on_degerlendir() ile.
Kullanım (depo kökünde): python3 araclar/kkdf_transfer_iptal_testi.py   · Çıkış kodu: hata varsa 1.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kkdf_transfer_testi  # noqa: E402

KOK = Path(__file__).resolve().parent.parent
V = json.loads((KOK / "araclar" / "kkdf_transfer_iptal_senaryolari.json").read_text(encoding="utf-8"))


def yeniden_degerlendir(ilk_girdi, transfer_tutari, olay):
    ilk = kkdf_transfer_testi.on_degerlendir(ilk_girdi)  # beyan anındaki durum; sonradan değiştirilmez
    r = {"ilk": ilk["on_degerlendirme_2011_16"], "gecikme_ceza": "hesaplanmadı (kapsam dışı)", "kesinlik": "kesin değil"}
    if not olay:
        r.update(sonraki="değişiklik yok", etkilenen_tutar=0)
        return r
    tutar = transfer_tutari if olay["tur"] in ("tam iptal", "gerçekleştirilemedi") else olay.get("tutar", 0)
    if tutar > transfer_tutari or tutar <= 0:
        r.update(sonraki="hata (iptal tutarı transferi aşıyor)" if tutar > transfer_tutari else "hata (iptal tutarı geçersiz)", etkilenen_tutar=None)
        return r
    sonraki = "bilgi: ilk durumda KKDF var" if r["ilk"] == "KKDF var" else "KKDF yeniden değerlendirme gerekli"
    r.update(sonraki=sonraki, etkilenen_tutar=tutar, olay=olay["tur"], olay_tarihi=olay["tarih"])
    if olay.get("yeniden_transfer"):
        r["not"] = "iptal edilen kısım %s tarihinde yeniden transfer edildi; değerlendirme bu tarihle yapılmalı" % olay["yeniden_transfer"]
    return r


def calistir(yaz=True):
    dogru = 0
    for s in V["senaryolar"]:
        r = yeniden_degerlendir(s["ilk"], s["transfer_tutari"], s["olay"])
        ok = all(r.get(a) == b for a, b in s["beklenen"].items()) and r["kesinlik"] == "kesin değil" and "hesaplanmadı" in r["gecikme_ceza"]
        dogru += ok
        if yaz:
            print(f"{s['kod']} {'TAMAM' if ok else 'HATA '}  {s['ad']} → ilk: {r['ilk']} · sonraki: {r['sonraki']} · etkilenen {r['etkilenen_tutar']}"
                  + ("" if ok else f"  beklenen {s['beklenen']}"))
    return dogru, len(V["senaryolar"])


if __name__ == "__main__":
    d, n = calistir()
    print(f"Mevzuata uygun sonuç (2014/22 md. 4, taslak): {d}/{n} · gecikme/ceza hesaplanan senaryo: 0")
    sys.exit(0 if d == n else 1)
