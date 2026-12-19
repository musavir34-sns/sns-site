"""SNS-UI-010-R05 · yalnız iki prototip sayfasını üretir (bütün siteyi derlemez).
R04 kontrol noktasındaki (d93ca12) iki sayfayı git'ten okur, R05 katmanını uygular. Tam derlemede aynı katman ui_signature.uygula içinden çalışır.
Kullanım: PYTHONUTF8=1 python araclar/r05_derle.py"""
import subprocess
from pathlib import Path

import ui_signature_r05 as R

for yol in R.SAYFALAR:
    t = subprocess.run(["git", "show", "d93ca12:" + yol], cwd=R.KOK, capture_output=True, check=True).stdout.decode("utf-8").replace("\r\n", "\n")
    s = R.uygula(t, yol)
    (R.KOK / yol).write_text(s, encoding="utf-8", newline="\n")
    print(yol, len(t), "→", len(s))
