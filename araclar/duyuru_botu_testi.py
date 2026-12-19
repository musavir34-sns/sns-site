#!/usr/bin/env python3
"""Duyuru botu testi (R09/3): yerel örnek sayfalarla TÜRMOB ve İSMMMO ayrıştırması."""
import json, os, shutil, subprocess, sys, tempfile
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = os.path.join(KOK, "araclar", "test-verileri")
hata = []
def calis(*ek):
    d = tempfile.mkdtemp()
    json.dump({"turmob": [], "ismmmo": []}, open(os.path.join(d, "duyurular.json"), "w"))
    c = subprocess.run([sys.executable, os.path.join(KOK, "araclar", "duyurular.py"), "--yerel",
                        os.path.join(V, "turmob-sirkuler.html"), os.path.join(V, "ismmmo-ana.html"), *ek],
                       cwd=d, capture_output=True, text=True)
    out = json.load(open(os.path.join(d, "duyurular.json"), encoding="utf-8"))
    shutil.rmtree(d)
    return c, out
# 1. Sirküler sayfasıyla
c, o = calis(os.path.join(V, "ismmmo-sirkuler-2026.html"))
t, i = o["turmob"], o["ismmmo"]
if [x["no"] for x in t] != ["137", "136", "135"]: hata.append("TÜRMOB sıra/numara: %r" % [x["no"] for x in t])
if len(i) != 12: hata.append("İSMMMO kayıt sayısı %d (12 beklenir)" % len(i))
if i and (i[0]["tarih"], i[0].get("no")) != ("11.12.2026", "97-1"): hata.append("İSMMMO en yeni: %r" % i[0])
if not any(x["konu"] == "Duyuru" and "E-Defter" in x["baslik"] for x in i): hata.append("Ana sayfa duyurusu listede yok")
if len({x["url"] for x in i}) != len(i): hata.append("İSMMMO mükerrer adres")
if any(not x["baslik"] or not x["url"].startswith("https://www.ismmmo.org.tr/") for x in i): hata.append("Boş başlık / göreli adres")
# 2. Sirküler sayfası yoksa eski davranış (yalnız ana sayfa) korunur
c2, o2 = calis()
if len(o2["ismmmo"]) != 1: hata.append("Yedek davranış: %d kayıt" % len(o2["ismmmo"]))
# 3. Yıl sayfası seçimi
sys.path.insert(0, os.path.join(KOK, "araclar"))
import duyurular as D
html = '<a href="/Yayin/2026-Mevzuat-Sirkulerleri--17144">x</a><a href="/Yayin/2027-Mevzuat-Sirkulerleri--18001">y</a>'
if D.ismmmo_yil_sayfasi(html) != "https://www.ismmmo.org.tr/Yayin/2027-Mevzuat-Sirkulerleri--18001": hata.append("En yeni yıl sayfası seçilmedi")
if D.ismmmo_yil_sayfasi("<a href='/Home'>a</a>") is not None: hata.append("Yıl sayfası yokken None dönmedi")
print(c.stdout.strip().replace("\n", " | "))
for h in hata: print("HATA", h)
print("HATA SAYISI", len(hata))
sys.exit(1 if hata else 0)
