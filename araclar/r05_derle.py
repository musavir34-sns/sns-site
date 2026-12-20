"""SNS-UI-010-R05 · hızlı derleme: R04 kontrol noktasındaki (d93ca12) sayfalara yalnız R05 katmanını uygular.
Tasarım denemesi içindir; yayına esas tam derleme sayfala.py'dir (aynı katman ui_signature.uygula içinden çalışır).
Kullanım: PYTHONUTF8=1 python araclar/r05_derle.py [yol ...]   (yol verilmezse bütün sayfalar)"""
import io, re, subprocess, sys, tarfile

import ui_signature
import ui_signature_r05 as R

surum = ui_signature.varliklari_yaz()
arsiv = tarfile.open(fileobj=io.BytesIO(subprocess.run(["git", "archive", "d93ca12"], cwd=R.KOK, capture_output=True, check=True).stdout))
n = 0
for yol in sorted(m.name for m in arsiv if m.name.endswith("index.html") and not m.name.startswith(("kaynak/", "araclar/"))):
    if len(sys.argv) > 1 and yol not in sys.argv[1:]:
        continue
    t = arsiv.extractfile(yol).read().decode("utf-8").replace("\r\n", "\n")
    if '<html class="sig"' not in t:
        continue
    t = re.sub(r"(sns-signature\.js|atlas-[a-z]{2}\.svg)\?v=[0-9a-f]+", lambda m: m.group(1) + "?v=" + surum, t)
    (R.KOK / yol).write_text(R.uygula(t, yol), encoding="utf-8", newline="\n")
    n += 1
print("R05 katmanı:", n, "sayfa")
