"""Sayı ayrıştırıcı eşlik testi: canlı HM.sayi (JavaScript) ↔ Python ikizi (D007-35, 12.12.2026).

Her vektör için iki motorun sonucu birebir aynı olmalıdır (Unicode rakamlar, belirsiz ve hatalı girişler dahil).
Ayrıca bugünkü sonuç iki ölçüte göre raporlanır:
  - kasıt: kullanıcının kastettiği değer (null = belirsiz/hatalı; beklenen sonuç "okunamadı")
  - 2.0 hedefi: beklenen_2_0 alanı (sayı, "hata", "hata (negatif tutar)" veya "belirsiz"). Bugünkü motor hata veya
    onay üretmediği için bu satırlarda "hedefe uygun değil" çıkar; amaç 2.0 ayrıştırıcısının ölçütünü şimdiden kilitlemek.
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


def main():
    js = json.loads(subprocess.run(["node", "-e", JS], cwd=KOK, capture_output=True, text=True, check=True).stdout)
    ayri = 0; kasit_d = 0; hedef_d = 0
    print("| Dil | Alan | Girdi | JS | Python | Eşlik | Kasıt | Bugün kasıta göre | 2.0 beklenen | Bugün 2.0 hedefine göre |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for t, j in zip(V, js):
        p = _py(t["girdi"])
        es = (p == j) or (isinstance(p, float) and isinstance(j, (int, float)) and p == j)
        ayri += not es
        k_ok = (j == "NaN") if t["kasit"] is None else (j == t["kasit"])
        h = t["beklenen_2_0"]
        h_ok = isinstance(h, (int, float)) and j == h
        kasit_d += k_ok; hedef_d += h_ok
        print(f"| {t['dil']} | {t.get('alan', 'tutar')}{' (' + t['birim'] + ')' if t.get('birim') else ''} | `{t['girdi']}` | {j} | {p} | {'✓' if es else '**AYRI**'} | {'belirsiz/hatalı' if t['kasit'] is None else t['kasit']} | "
              f"{'doğru' if k_ok else 'yanlış'} | {h} | {'uygun' if h_ok else 'uygun değil'} |")
    print(f"\nEşlik: {len(V) - ayri}/{len(V)} vektörde JS = Python · Bugün kasıta göre {kasit_d} doğru, {len(V) - kasit_d} yanlış · "
          f"2.0 hedefine göre {hedef_d} uygun, {len(V) - hedef_d} uygun değil")
    sys.exit(1 if ayri else 0)


if __name__ == "__main__":
    main()
