"""SNS-UI-010-R03 · erişim kontrollü önizleme paketi üreticisi (claude.ai özel artifact için)

Kullanım: python3 araclar/ui010_onizleme.py <a1plus_kök> <signature_kök> <çıktı_klasörü>
Seçili sayfaları iki sürümden kopyalar, kök-göreli adresleri (/...) paket içi göreli adreslere çevirir;
pakette olmayan sayfa bağlantıları canlı siteye (A1 Plus) gider. Ölçüm kodları yalnız snsdanismanlik.com.tr'de
çalıştığı için önizleme ziyaretleri istatistiğe yazılmaz. Service worker önizlemede kayıt olmaz (yalnız görünüm).
"""
import os, re, shutil, sys

A, S, C = sys.argv[1:4]
CANLI = "https://snsdanismanlik.com.tr"
SAYFA = ["index.html", "en/index.html", "ar/index.html", "fa/index.html", "hesaplama-merkezi/index.html",
         "hesaplama-merkezi/ithalat-maliyeti/index.html", "hesaplama-merkezi/kar-marji/index.html", "hizmetler/index.html",
         "uluslararasi-ticaret/index.html", "yazilar/hizmet-ihracati-yuzde-100-kazanc-indirimi/index.html",
         "hakkimizda/index.html", "iletisim/index.html"]
VARLIK = ["favicon.svg", "favicon-32.png", "apple-touch-icon.png", "icon-192.png", "kurlar.json", "duyurular.json",
          "tasarim/sns-signature.js", "tasarim/ikonlar.svg",
          "tasarim/atlas-tr.svg", "tasarim/atlas-en.svg", "tasarim/atlas-ar.svg", "tasarim/atlas-fa.svg"]


def cevir(t, sayfa, kok):
    dizin = os.path.dirname(sayfa)

    def hedef(yol):
        yol, ek = re.match(r"([^?#]*)(.*)", yol).groups()
        dosya = yol.lstrip("/")
        if dosya == "" or dosya.endswith("/"):
            dosya += "index.html"
        if dosya in SAYFA or os.path.exists(os.path.join(kok, dosya)) and (dosya in VARLIK or dosya.startswith("yazi-tipleri/")):
            if dosya in SAYFA:
                ek = ek  # sayfa içi çapa/sorgu korunur
            return os.path.relpath(dosya, dizin or ".") + ek
        return CANLI + yol + ek

    t = re.sub(r'((?:href|src|data-atlas)=")(/(?!/)[^"]*)"', lambda m: m.group(1) + hedef(m.group(2)) + '"', t)
    t = re.sub(r"url\((/(?!/)[^)]*)\)", lambda m: "url(%s)" % hedef(m.group(1)), t)
    t = re.sub(r"fetch\('(/(?:kurlar|duyurular)\.json)", lambda m: "fetch('" + hedef(m.group(1)), t)
    t = t.replace("navigator.serviceWorker.register(", "(function(){return Promise.reject()})(")
    # menü betiklerindeki site içi adres dizgeleri ('/hizmetler/', '/hesaplama-merkezi/#k-vergi' …)
    t = re.sub(r"'(/[a-z][a-z0-9\-/]*/(?:#[a-z0-9\-]+)?)'", lambda m: "'" + hedef(m.group(1)) + "'", t)
    return t


if os.path.exists(C):
    shutil.rmtree(C)
for ad, kok in (("a1plus", A), ("signature", S)):
    for f in SAYFA:
        hedefd = os.path.join(C, ad, f)
        os.makedirs(os.path.dirname(hedefd), exist_ok=True)
        open(hedefd, "w", encoding="utf-8").write(cevir(open(os.path.join(kok, f), encoding="utf-8").read(), f, kok))
    for f in VARLIK + [os.path.relpath(p, kok) for p in __import__("glob").glob(os.path.join(kok, "yazi-tipleri/*.woff2"))]:
        k = os.path.join(kok, f)
        if os.path.exists(k):
            os.makedirs(os.path.dirname(os.path.join(C, ad, f)), exist_ok=True)
            if f.endswith(".css") or f.endswith(".js"):
                open(os.path.join(C, ad, f), "w", encoding="utf-8").write(cevir(open(k, encoding="utf-8").read(), f, kok))
            else:
                shutil.copy(k, os.path.join(C, ad, f))
print("önizleme:", sum(len(x) for _, _, x in os.walk(C)), "dosya")
