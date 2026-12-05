#!/usr/bin/env python3
"""Hesaplama araçlarının formül ve kaynak dökümü: kaynak/hesap/*.html → _belgeler/HESAPLAMA-KAYNAKLARI.md
Her aracın META başlığı, adresi, "Nasıl hesaplanır" (hm-formul) metni, uyarısı (hm-uyari), mevzuat kaynakları (hm-kaynak)
ve kaynak dosyanın son Git değişiklik tarihi yazılır. sayfala.py her çalıştığında bu dosyayı da günceller; elle düzenlenmez."""
import glob, html, json, os, re, subprocess

def metin(h):
    h = re.sub(r"<br\s*/?>", "\n", h)
    h = re.sub(r"<li[^>]*>", "\n- ", h)
    h = re.sub(r"<code[^>]*>(.*?)</code>", r"`\1`", h, flags=re.S)
    h = re.sub(r"<b>(.*?)</b>", r"**\1**", h, flags=re.S)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    return "\n".join(s.strip() for s in h.splitlines() if s.strip())

def git_tarih(yol):
    try:
        t = subprocess.run(["git", "log", "-1", "--format=%ad", "--date=short", "--", yol], capture_output=True, text=True).stdout.strip()
        return t or "kayıt yok"
    except Exception:
        return "kayıt yok"

araclar = []
for dosya in sorted(glob.glob("kaynak/hesap/*.html")):
    if os.path.basename(dosya) == "index.html":
        continue
    s = open(dosya, encoding="utf-8").read()
    m = re.search(r"<!--META (\{.*?\}) -->", s, re.S)
    if not m:
        continue
    meta = json.loads(m.group(1))
    baslik = meta["baslik"].split(" · ")[0]
    formul = [metin(x) for x in re.findall(r'<div class="hm-formul"[^>]*>(.*?)</div>', s, re.S)]
    uyari = [metin(x) for x in re.findall(r'<div class="hm-uyari"[^>]*>(.*?)</div>', s, re.S)]
    kaynak = re.findall(r'<ul class="hm-kaynak"[^>]*>(.*?)</ul>', s, re.S)
    kaynak = [metin(x) for x in kaynak]
    araclar.append((baslik, meta["yol"], dosya, git_tarih(dosya), formul, uyari, kaynak))

c = ["# Hesaplama araçları: formüller ve mevzuat kaynakları", "",
     "> Bu dosya `araclar/belge_hesap.py` tarafından araç sayfalarından **otomatik** üretilir; elle düzenlemeyin.",
     "> Bir formül veya kaynak değişecekse ilgili `kaynak/hesap/*.html` dosyası düzeltilir, sonra `python3 araclar/sayfala.py` çalıştırılır.", "",
     "Toplam araç: %d" % len(araclar), "", "## İçindekiler", ""]
for a in araclar:
    c.append("- [%s](#%s) · `%s`" % (a[0], re.sub(r"[^a-z0-9ğüşöçı-]", "", a[0].lower().replace(" ", "-")), a[1]))
for baslik, yol, dosya, tarih, formul, uyari, kaynak in araclar:
    c += ["", "---", "", "## " + baslik, "",
          "- Adres: `https://snsdanismanlik.com.tr%s`" % yol, "- Kaynak dosya: `%s`" % dosya, "- Son değişiklik (Git): %s" % tarih, ""]
    c += ["### Nasıl hesaplanır", ""] + ([f + "\n" for f in formul] if formul else ["_Sayfada formül bölümü yok (belge/rehber türü araç)._", ""])
    if uyari:
        c += ["### Uyarılar ve sınırlar", ""] + [u + "\n" for u in uyari]
    c += ["### Kaynaklar", ""] + ([k + "\n" for k in kaynak] if kaynak else ["_Sayfada kaynak listesi yok — eklenmeli._", ""])
os.makedirs("_belgeler", exist_ok=True)
open("_belgeler/HESAPLAMA-KAYNAKLARI.md", "w", encoding="utf-8").write("\n".join(c) + "\n")
print("_belgeler/HESAPLAMA-KAYNAKLARI.md:", len(araclar), "araç")
