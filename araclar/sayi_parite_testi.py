"""Sayı ayrıştırıcı eşlik testi: canlı HM.sayi (JavaScript) ↔ Python ikizi (D007-35, 12.12.2026).

Her vektör için iki motorun sonucu birebir aynı olmalıdır (Unicode rakamlar, belirsiz ve hatalı girişler dahil).
Rapor iki ayrı bölümdür (D007-41, 12.12.2026):
  1. Teknik eşlik: JS = Python. Yalnız iki uygulamanın aynı davrandığını gösterir, doğruluğu göstermez.
  2. Doğru sonuç: bugünkü motorun çıktısı beklenen_2_0 alanına (sayı, "hata ...", "belirsiz") uyuyor mu. Bugünkü motor
     hata veya onay üretmediği için bu satırlar "uygun değil" çıkar; amaç 2.0 ölçütünü şimdiden kilitlemek.
  Kasıt alanı (kullanıcının kastettiği değer) vektör dosyasında belge olarak durur; 2.0 hedefi onu kapsar.
Kullanım (depo kökünde): python3 araclar/sayi_parite_testi.py   · Gerekli: node
Çıkış kodu: iki motor bir vektörde bile ayrışırsa 1.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / "araclar"))
import ithalat_ikiz  # noqa: E402

V = json.loads((KOK / "araclar" / "sayi_bicim_vektorleri.json").read_text(encoding="utf-8"))["vektorler"]
JS = r"""
const fs=require('fs'),vm=require('vm');const c={window:{},document:{querySelectorAll:()=>[]}};vm.createContext(c);
vm.runInContext(fs.readFileSync('kaynak/hesap/_ortak.js','utf8')+';this.HM=HM;',c);
const V=JSON.parse(fs.readFileSync('araclar/sayi_bicim_vektorleri.json','utf8')).vektorler;
console.log(JSON.stringify(V.map(t=>{const b=c.HM.sayi(t.girdi);return Number.isNaN(b)?'NaN':(Number.isFinite(b)?b:String(b))})));
"""


def _py(x):
    r = ithalat_ikiz.sayi(x)
    return "NaN" if math.isnan(r) else (r if math.isfinite(r) else ("Infinity" if r > 0 else "-Infinity"))


def calistir(yaz=True):
    """İki ayrı ölçü döndürür: (eşlik, doğru sonuç, toplam). Eşlik doğruluğu göstermez (D007-41)."""
    js = json.loads(subprocess.run(["node", "-e", JS], cwd=KOK, capture_output=True, text=True, check=True).stdout)
    satir, esit, dogru, alan = [], 0, 0, {}
    for t, j in zip(V, js):
        p = _py(t["girdi"])
        es = p == j
        h = t["beklenen_2_0"]
        h_ok = isinstance(h, (int, float)) and j == h
        esit += es; dogru += h_ok
        a = t.get("alan", "tutar") + (" (" + t["birim"] + ")" if t.get("birim") else "")
        k = alan.setdefault(t.get("alan", "tutar"), [0, 0]); k[0] += h_ok; k[1] += 1
        satir.append((t, a, j, p, es, h, h_ok))
    if yaz:
        print("## 1. Teknik eşlik: canlı HM.sayi (JavaScript) = Python ikizi")
        print("Eşlik yalnız iki uygulamanın aynı sonucu verdiğini gösterir; sonucun doğru olduğunu göstermez.\n")
        print("| Dil | Alan | Girdi | JS | Python | Eşlik |\n|---|---|---|---|---|---|")
        for t, a, j, p, es, h, h_ok in satir:
            print(f"| {t['dil']} | {a} | `{t['girdi']}` | {j} | {p} | {'✓' if es else '**AYRI**'} |")
        print(f"\n**Eşlik: {esit}/{len(V)}**\n")
        print("## 2. Doğru sonuç: bugünkü motor, 2.0 hedefine (alan kuralı ve dile özgü biçim) göre")
        print("Hedef sayı değilse ('hata', 'belirsiz') bugünkü motor bunu üretemediği için 'uygun değil' sayılır.\n")
        print("| Dil | Alan | Girdi | Bugün | 2.0 beklenen | Sonuç |\n|---|---|---|---|---|---|")
        for t, a, j, p, es, h, h_ok in satir:
            print(f"| {t['dil']} | {a} | `{t['girdi']}` | {j} | {h} | {'uygun' if h_ok else 'uygun değil'} |")
        print("\n| Alan | Uygun / toplam |\n|---|---|")
        for k, (u, n) in alan.items():
            print(f"| {k} | {u}/{n} |")
        print(f"\n**Doğru sonuç (2.0 hedefine göre): {dogru}/{len(V)}**")
    return esit, dogru, len(V)


def main():
    esit, dogru, n = calistir()
    print(f"\nÖZET · Eşlik {esit}/{n} · Doğru sonuç {dogru}/{n}")
    sys.exit(1 if esit != n else 0)


if __name__ == "__main__":
    main()
