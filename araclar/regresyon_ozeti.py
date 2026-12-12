"""İthalat 2.0 regresyon taslağı — tek tablo özet (D007-41, 12.12.2026).

İki ölçü ayrı sütunlardadır ve birbirinin yerine kullanılmaz:
  - Eşlik: iki uygulamanın (canlı JavaScript ↔ Python ikizi) aynı sonucu vermesi. Doğruluğu göstermez.
  - Mevzuata / hedefe uygun sonuç: sonucun resmî örnek, kanun kuralı veya onaylı 2.0 hedefiyle aynı olması.
Taslak referans uygulamalar (KKDF, finansman) yalnız Python'dadır; 2.0 JavaScript motoru yazılınca eşlik sütunu dolar.
Tarayıcı regresyonu (R-01…R-07, araclar/ithalat_regresyon.js) yerel sunucu gerektirdiği için ayrı çalıştırılır.
Kullanım (depo kökünde): python3 araclar/regresyon_ozeti.py   · Gerekli: node
"""
import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import finansman_donem_testi, ithalat_ikiz, kkdf_kur_testi, kkdf_ornek_testi, kkdf_transfer_iptal_testi, kkdf_transfer_testi, sayi_parite_testi  # noqa: E402


def _ikiz():
    """R-01…R-05: Python ikizi, canlı motorun bağımsız doğrulanmış sonuçlarıyla (ChatGPT R01) aynı mı."""
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        try:
            ithalat_ikiz.main()
            kod = 0
        except SystemExit as e:
            kod = e.code or 0
    satir = [s for s in tampon.getvalue().splitlines() if s[:2] == "R-"]
    tamam = sum("TAMAM" in s for s in satir)
    return tamam, len(satir), kod


def main():
    esit, dogru, n = sayi_parite_testi.calistir(yaz=False)
    ik, ikn, _ = _ikiz()
    k1, k1n = kkdf_ornek_testi.calistir(yaz=False)
    k2, k2n = kkdf_transfer_testi.calistir(yaz=False)
    f, fn = finansman_donem_testi.calistir(yaz=False)
    k3, k3n = kkdf_kur_testi.calistir(yaz=False)
    k4, k4n = kkdf_transfer_iptal_testi.calistir(yaz=False)
    satirlar = [
        ("Sayı ayrıştırıcı (D007-35, D007-41)", f"{esit}/{n}", f"{dogru}/{n} (bugünkü motor, 2.0 hedefine göre)"),
        ("İthalat motoru R-01…R-05 (Python ikizi)", f"{ik}/{ikn} (ikiz = canlı motorun doğrulanmış çıktısı)", f"{ik}/{ikn} (ChatGPT R01 bağımsız doğrulama)"),
        ("KKDF 2018/4 Ek-1 Örnek 1–2 (D007-37)", "uygulanamaz (yalnız Python taslağı)", f"{k1}/{k1n} (taslak referans)"),
        ("KKDF transfer zamanlaması (D007-39)", "uygulanamaz (yalnız Python taslağı)", f"{k2}/{k2n} (2011/16 ön değerlendirme; kesin karar 0)"),
        ("Finansman tarih sınırları, kıst dönem, emtiada dört vergi (D007-40, D007-34)", "uygulanamaz (yalnız Python taslağı)", f"{f}/{fn} (VUK 262/c taslak referans)"),
        ("KKDF kur önerisi (D007-38)", "uygulanamaz (yalnız Python taslağı)", f"{k3}/{k3n} (2014/6852 md. 1/1; kesin değil)"),
        ("KKDF transfer iptali (D007-42)", "uygulanamaz (yalnız Python taslağı)", f"{k4}/{k4n} (2014/22 md. 4; gecikme/ceza hesaplanmaz)"),
    ]
    print("| Test kümesi | Eşlik (JS = Python) | Mevzuata / hedefe uygun sonuç |\n|---|---|---|")
    for s in satirlar:
        print("| %s | %s | %s |" % s)
    hata = (esit != n) or ik != ikn or k1 != k1n or k2 != k2n or f != fn or k3 != k3n or k4 != k4n
    sys.exit(1 if hata else 0)


if __name__ == "__main__":
    main()
