"""SNS-UI-010-R03 · regresyon denetimi: A1 Plus (ana dal) ile Signature prototipi (taslak dal) karşılaştırması.

Kullanım: python3 araclar/ui010_regresyon.py <a1plus_kök> <signature_kök>
Denetlenenler (her üretilen sayfa için):
- adres kümesi aynı (sayfa eklenmedi/silinmedi), sitemap.xml, robots.txt, llms.txt birebir
- <title>, meta description, canonical, hreflang, robots meta, og:* birebir
- JSON-LD blokları birebir; H1 metni birebir; iç bağlantı kümesi (href) eski kümeyi kapsıyor
- Hesap araçları: sayfadaki bütün satır içi betikler (hesap kodu, HM.sayi, ortak.js) birebir
- kaynak/hesap/, kurlar.json, duyuru/kur botu dosyalarında değişiklik yok
"""
import glob, html, os, re, subprocess, sys

A, S = sys.argv[1], sys.argv[2]
hata, kontrol, notlar = [], 0, []


def oku(k, y):
    p = os.path.join(k, y)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None


def ok(kosul, mesaj):
    global kontrol
    kontrol += 1
    if not kosul:
        hata.append(mesaj)


def sayfalar(k):
    # Windows'ta ayırıcı "\\" olur; "/" biçimine çevrilmezse hesap sayfası denetimleri sessizce atlanır
    yollar = (os.path.relpath(p, k).replace(os.sep, "/") for p in glob.glob(os.path.join(k, "**/index.html"), recursive=True))
    return sorted(y for y in yollar if "node_modules/" not in y and not y.startswith(("kaynak/", "araclar/")))


SA, SS = sayfalar(A), sayfalar(S)
ok(SA == SS, "sayfa kümesi farklı: eksik %s fazla %s" % (set(SA) - set(SS), set(SS) - set(SA)))
for f in ("sitemap.xml", "robots.txt", "llms.txt", "kurlar.json"):
    ok(oku(A, f) == oku(S, f), f + " farklı")


def alanlar(t):
    d = {}
    d["title"] = re.findall(r"<title>(.*?)</title>", t, re.S)
    d["meta"] = sorted(re.findall(r'<meta (?:name|property)="(description|robots|og:[a-z:]+|twitter:[a-z:]+)" content="([^"]*)"', t))
    d["canonical"] = re.findall(r'<link rel="canonical" href="([^"]+)"', t)
    d["hreflang"] = sorted(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', t))
    d["ld"] = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    d["h1"] = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x))).strip() for x in re.findall(r"<h1[^>]*>(.*?)</h1>", t, re.S)]
    return d


def betikler(t):
    return [x for x in re.findall(r"<script>(.*?)</script>", t, re.S)]


def hrefler(t):
    return set(h for h in re.findall(r'href="([^"#]+)', t) if h.startswith("/") and not h.startswith(("/tasarim/", "/yazi-tipleri/")))


hm_say = 0
for y in SA:
    if y not in SS:
        continue
    ta, ts = oku(A, y), oku(S, y)
    if "http-equiv=\"refresh\"" in ta:
        ok(ta == ts, y + ": yönlendirme sayfası değişti")
        continue
    a, s = alanlar(ta), alanlar(ts)
    for k in a:
        ok(a[k] == s[k], "%s: %s farklı\n    A1: %s\n    SG: %s" % (y, k, str(a[k])[:240], str(s[k])[:240]))
    eksik = hrefler(ta) - hrefler(ts)
    ok(not eksik, "%s: kaybolan iç bağlantı %s" % (y, sorted(eksik)[:6]))
    if y.startswith("hesaplama-merkezi/"):
        hm_say += 1
        ba, bs = betikler(ta), betikler(ts)
        if y == "hesaplama-merkezi/index.html":  # R05: dizine yalnız "Tüm araçlar" açma betiği eklendi; eski betikler birebir ve aynı sırada
            ek = [x for x in bs if x not in ba]
            ok(len(ek) <= 1 and all("r5-" in x and "HM." not in x for x in ek), y + ": beklenmeyen yeni betik")
            bs = [x for x in bs if x in ba]
        ok(ba == bs, "%s: satır içi betikler (hesap kodu) farklı (%d/%d)" % (y, len(ba), len(bs)))
        ok(ta.count("HM.sayi") == ts.count("HM.sayi"), y + ": HM.sayi sayısı farklı")

# kaynak düzeyinde: hesap motorları ve botlar
d = subprocess.run(["git", "-C", S, "diff", "--stat", "origin/main", "HEAD", "--", "kaynak/hesap", "kurlar.json", "araclar/duyurular.py",
                    "araclar/kurlar.py", "araclar/hesap_testleri.js", ".github"], capture_output=True, text=True).stdout.strip()
ok(d == "", "hesap/bot kaynaklarında fark: " + d)

ok(hm_say > 0, "hiç hesap sayfası denetlenmedi")
print("Sayfa: %d (A1 Plus) / %d (Signature) · hesap sayfası: %d · kontrol: %d · hata: %d" % (len(SA), len(SS), hm_say, kontrol, len(hata)))
for h in hata[:40]:
    print("HATA", h)
sys.exit(1 if hata else 0)
