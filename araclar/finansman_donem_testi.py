"""Finansman giderlerinde VUK 262/c tarih sınırları; normal, özel ve kıst hesap dönemi; emtiada dört vergi (D007-40, D007-34; R04-3/R04-4).

`siniflandir()` İthalat 2.0 için taslak referanstır; canlı motorda bu sınıflandırma yoktur.
Kurallar: araclar/finansman_donem_senaryolari.json "aciklama".
Kullanım (depo kökünde): python3 araclar/finansman_donem_testi.py   · Çıkış kodu: hata varsa 1.
"""
import datetime as dt
import json
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
V = json.loads((KOK / "araclar" / "finansman_donem_senaryolari.json").read_text(encoding="utf-8"))


def donem_sonu(tarih, baslangic):
    """tarih'i içeren hesap döneminin son günü; baslangic 'AA-GG' (takvim yılı '01-01')."""
    ay, gun = map(int, baslangic.split("-"))
    bas = dt.date(tarih.year, ay, gun)
    if bas > tarih:
        bas = dt.date(tarih.year - 1, ay, gun)
    return dt.date(bas.year + 1, ay, gun) - dt.timedelta(days=1)


VERGILER = {"otv", "indirilemeyen_kdv", "bsmv", "kkdf"}  # D007-34: VUK 262 son fıkra, "(emtia hariç)"


def siniflandir(s, baslangic_ustune=None):
    d = lambda k: dt.date.fromisoformat(s[k]) if s.get(k) else None
    if s["kalem"] == "satici_vade_farki":
        return "sınıflandırılmaz"
    if s["kalem"] in VERGILER:
        return "seçim sunulmaz; nihai sınıflandırma bekliyor" if s["kiymet"] == "emtia" else "seçim (nihai değil)"
    tarih = d("tarih")
    if s["kiymet"] == "emtia":
        sinir = d("stok_giris")
        if sinir is None:
            return "tahmini: zorunlu maliyet" if s["mod"] == "tahmini" else "sınıflandırılmaz"
    else:
        bas = baslangic_ustune or s.get("donem_baslangic")
        if not bas:
            return "hata (hesap dönemi girilmeli)"
        env, basla, birak = d("envanter"), d("ise_baslama"), d("isi_birakma")
        if (basla and env < basla) or (birak and env > birak):
            return "hata (tarih tutarsız)"
        sinir = donem_sonu(env, bas)
        if birak and not baslangic_ustune and birak < sinir:  # kıst dönem: işi bırakma (R04-4)
            sinir = birak
    return "zorunlu maliyet" if tarih <= sinir else "seçim (maliyet veya gider)"


def calistir(yaz=True):
    dogru = 0
    for s in V["senaryolar"]:
        r = siniflandir(s)
        ok = r == s["beklenen"]
        if "sabit_31_aralik_olsaydi" in s:  # dönem sonunu 31 Aralık'a sabitleyen hatalı uygulamanın sonucu
            ok = ok and siniflandir(s, "01-01") == s["sabit_31_aralik_olsaydi"]
        dogru += ok
        if yaz:
            print(f"{s['kod']} {'TAMAM' if ok else 'HATA '}  {s['ad']} → {r}" + ("" if ok else f"  beklenen {s['beklenen']}"))
    return dogru, len(V["senaryolar"])


if __name__ == "__main__":
    d, n = calistir()
    fark = sum(1 for s in V["senaryolar"] if s.get("sabit_31_aralik_olsaydi") and s["sabit_31_aralik_olsaydi"] != s["beklenen"])
    print(f"Mevzuata uygun sonuç (VUK 262/c): {d}/{n} · 31 Aralık sabitlenseydi yanlış çıkacak senaryo: {fark}")
    sys.exit(0 if d == n else 1)
