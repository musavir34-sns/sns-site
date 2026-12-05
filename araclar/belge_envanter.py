#!/usr/bin/env python3
"""Site envanteri ve SEO/GEO durumu: üretilmiş sayfalardan → _belgeler/SITE-ENVANTERI.md
Her sayfa için adres, dil, başlık, açıklama uzunluğu, canonical, hreflang karşılıkları, yapılandırılmış veri türleri.
sayfala.py sonunda otomatik çalışır; elle düzenlenmez."""
import glob, html, json, os, re, collections
ALAN = "https://snsdanismanlik.com.tr"
sayfalar = []
for f in sorted(glob.glob("**/index.html", recursive=True)):
    if f.split("/")[0] in ("vendor", "araclar", "_belgeler", "node_modules", "kaynak"):
        continue
    s = open(f, encoding="utf-8").read()
    if 'http-equiv="refresh"' in s[:3000]:
        continue  # yönlendirme sayfası
    yol = "/" + f[:-len("index.html")]
    g = lambda r: (re.search(r, s, re.S | re.I) or [None, ""])[1]
    baslik = html.unescape(g(r"<title>(.*?)</title>")).strip()
    acik = html.unescape(g(r'<meta name="description" content="(.*?)"')).strip()
    canon = g(r'<link rel="canonical" href="(.*?)"')
    dil = g(r'<html[^>]*lang="([a-z-]+)"') or "?"
    hl = sorted(set(re.findall(r'hreflang="([a-z-]+)"', s)) - {"x-default"})
    turler = collections.Counter()
    for blok in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        for t in re.findall(r'"@type":\s*"([A-Za-z]+)"', blok):
            turler[t] += 1
    ana = [t for t in ("AccountingService", "Person", "ProfilePage", "Article", "FAQPage", "WebApplication", "BreadcrumbList", "WebPage", "CollectionPage") if t in turler]
    h1 = len(re.findall(r"<h1[\s>]", s))
    sayfalar.append(dict(yol=yol, dil=dil, baslik=baslik, acik=len(acik), canon=canon == ALAN + yol, hl=hl, tur=ana, h1=h1))

def bolum(y):
    p = y.strip("/").split("/")
    if p[0] in ("en", "ar", "fa"):
        return p[0].upper()
    return {"": "Ana sayfa", "hesaplama-merkezi": "Hesaplama Merkezi", "yazilar": "Yazılar", "bulten": "Bülten"}.get(p[0], "Bölüm sayfaları")

c = ["# Site envanteri ve SEO / GEO durumu", "",
     "> `araclar/belge_envanter.py` tarafından üretilmiş sayfalardan **otomatik** çıkarılır; elle düzenlemeyin. Yönlendirme sayfaları hariçtir.", ""]
say = collections.Counter(bolum(x["yol"]) for x in sayfalar)
c += ["## Özet", "", "| Bölüm | Sayfa |", "| --- | ---: |"] + ["| %s | %d |" % (k, v) for k, v in say.most_common()] + ["| **Toplam** | **%d** |" % len(sayfalar), ""]
sorun = []
for x in sayfalar:
    if not x["baslik"]: sorun.append((x["yol"], "başlık yok"))
    if x["acik"] == 0: sorun.append((x["yol"], "açıklama (meta description) yok"))
    elif x["acik"] > 165: sorun.append((x["yol"], "açıklama uzun (%d karakter; arama sonucunda kesilebilir)" % x["acik"]))
    elif x["acik"] < 70: sorun.append((x["yol"], "açıklama kısa (%d karakter)" % x["acik"]))
    if not x["canon"]: sorun.append((x["yol"], "canonical eksik veya farklı"))
    if x["h1"] != 1: sorun.append((x["yol"], "H1 sayısı %d (1 olmalı)" % x["h1"]))
cift = collections.defaultdict(list)
for x in sayfalar: cift[x["baslik"]].append(x["yol"])
for b, ys in cift.items():
    if b and len(ys) > 1: sorun.append((", ".join(ys), "aynı başlık: " + b[:60]))
c += ["## Kontrol bulguları", ""] + (["| Sayfa | Bulgu |", "| --- | --- |"] + ["| `%s` | %s |" % s for s in sorun] if sorun else ["Bulgu yok."]) + [""]
c += ["## Sayfalar", "", "| Adres | Dil | Başlık | Açıklama | Dil karşılıkları | Yapılandırılmış veri |", "| --- | --- | --- | ---: | --- | --- |"]
for x in sorted(sayfalar, key=lambda x: (bolum(x["yol"]), x["yol"])):
    c.append("| `%s` | %s | %s | %d | %s | %s |" % (x["yol"], x["dil"], x["baslik"].replace("|", "/")[:90], x["acik"], " ".join(x["hl"]) or "–", ", ".join(x["tur"]) or "–"))
os.makedirs("_belgeler", exist_ok=True)
open("_belgeler/SITE-ENVANTERI.md", "w", encoding="utf-8").write("\n".join(c) + "\n")
print("_belgeler/SITE-ENVANTERI.md:", len(sayfalar), "sayfa,", len(sorun), "bulgu")
