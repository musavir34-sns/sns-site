"""Kur botu derleme denetimi (SNS-MASTER-R04 madde 2, 11.12.2026).

Kur botu yeni TCMB bülteninden sonra sayfaları yeniden üretir. Bu betik, yeniden üretimin
yalnızca kur bandını (ve günü dolan gündem öğelerini) değiştirdiğini doğrular:

- Değişebilecek dosyalar: kurlar.json ve *.html.
- HTML'de değişebilecek satırlar: kur bandı (<div class="fb fb-hareket" ...>) ve SNS Gündem bandı (<nav class="sg" ...>).
- Başlık, açıklama, canonical, hreflang, JSON-LD (Article dateModified dahil), H1, ana metin ve
  sitemap.xml lastmod değerleri değişmemelidir.
- Kur bandındaki tarih kurlar.json'daki TCMB bülten tarihiyle aynı olmalıdır.

Çıkış kodu 0: denetim geçti, sayfalar kaydedilebilir. 1: denetim geçmedi; iş akışı sayfaları geri alır,
yalnız kurlar.json'ı kaydeder (sitedeki JavaScript güncel kuru yine gösterir).
Kullanım (depo kökünde, sayfala.py çalıştıktan sonra): python3 araclar/kur_derleme_denetimi.py
"""
import json
import re
import subprocess
import sys

IZINLI_SATIR = (re.compile(r'^\s*<div class="fb fb-hareket"'), re.compile(r'^\s*(</header>)?<nav class="sg[ "]'))


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def main():
    hatalar = []
    degisen = [s for s in git("diff", "--name-only").splitlines() if s]
    for f in degisen:
        if f != "kurlar.json" and not f.endswith(".html"):
            hatalar.append("izin dışı dosya değişti: " + f)
    tarih = json.load(open("kurlar.json", encoding="utf-8")).get("tarih", "")
    if not re.fullmatch(r"\d{2}\.\d{2}\.\d{4}", tarih or ""):
        hatalar.append("kurlar.json bülten tarihi geçersiz: %r" % tarih)
    html_sayisi = 0
    for f in degisen:
        if not f.endswith(".html"):
            continue
        html_sayisi += 1
        fark = git("diff", "-U0", "--", f).splitlines()
        for satir in fark:
            if satir.startswith(("+++", "---")) or not satir.startswith(("+", "-")):
                continue
            govde = satir[1:]
            if not any(p.match(govde) for p in IZINLI_SATIR):
                hatalar.append("%s: kur/gündem bandı dışında değişiklik: %s" % (f, govde[:120]))
                break
            if satir.startswith("+") and IZINLI_SATIR[0].match(govde) and 'data-tarih="%s"' % tarih not in govde:
                hatalar.append("%s: kur bandı tarihi bülten tarihiyle (%s) aynı değil" % (f, tarih))
                break
    if hatalar:
        print("KUR DERLEME DENETİMİ GEÇMEDİ (%d sorun):" % len(hatalar))
        for h in hatalar[:20]:
            print(" -", h)
        sys.exit(1)
    print("Kur derleme denetimi geçti: bülten %s, %d sayfada yalnız kur/gündem bandı değişti." % (tarih, html_sayisi))


if __name__ == "__main__":
    main()
