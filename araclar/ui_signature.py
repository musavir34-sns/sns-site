"""SNS-UI-010-R03 · SNS Signature görsel katmanı (C + A + Finansal Dizin) — PROTOTİP

Yalnız `taslak/ui010-signature-r03` dalında etkindir; canlı ana dal A1 Plus ile kalır.
sayfala.py derlemesinin son işleminde, A1 Plus katmanından (ui_a1plus) ve WhatsApp düğmesinden (iletisim_wa) sonra çalışır.

Ne yapar (yalnız görünüm; metin, başlık, URL, canonical, hreflang, yapılandırılmış veri ve hesap kodları değişmez):
- Ortak tasarım sistemi: /tasarim/sns-signature.css (değişkenler + bileşenler), /tasarim/sns-signature.js, /tasarim/ikonlar.svg
- Ana sayfa (4 dil): C / SNS Geometri giriş alanı (logonun çubuk ritminden türeyen dolu kompozisyon, bir kez ≤1 sn yerleşir),
  kimlik satırı (sayfadaki doğrulanmış unvan), TR'de ana sayfadaki "Mesleki deneyim" başlıklarına kısa bağlantılar
- Hedef pazarlar: A / SNS Atlas (Natural Earth 1:50m gerçek sınırlar; numaralı işaretler + iki sütunlu metin dizini)
- Hesaplama Merkezi: Finansal Dizin (sol orman yeşili panel, 3×3 düz dizin, özgün ikonlar; gerçek araç araması menüde)
- Yazılar: içindekiler (h2 ara başlıklarından; kimliği olmayan başlığa kimlik eklenir)
"""
import hashlib, html, json, re
from pathlib import Path

import ui_a1plus
import ui_signature_ikon as IK

e = html.escape
KOK = Path(__file__).resolve().parent.parent
ATLAS_SVG = (KOK / "kaynak/ui/atlas-r03.svg").read_text(encoding="utf-8")
ATLAS = json.loads((KOK / "kaynak/ui/atlas-r03.json").read_text(encoding="utf-8"))
SURUM = ""
CSS = ""

T = {
    "tr": {"ic": "İçindekiler", "deneyim": "Mesleki deneyim", "tr": "TÜRKİYE", "rehber": "rehber"},
    "en": {"ic": "Contents", "deneyim": "Professional experience", "tr": "TÜRKİYE", "rehber": "guide"},
    "ar": {"ic": "المحتويات", "deneyim": "الخبرة المهنية", "tr": "تركيا", "rehber": "دليل"},
    "fa": {"ic": "فهرست مطالب", "deneyim": "تجربه حرفه‌ای", "tr": "ترکیه", "rehber": "راهنما"},
}


# ---------------- ortak varlıklar ----------------
def _araclar():
    """Hesaplama Merkezi kataloğu (kaynak/hesap/index.html): [başlık, adres, kategori]. Uydurma kayıt yok."""
    s = (KOK / "kaynak/hesap/index.html").read_text(encoding="utf-8")
    liste, gor = [], set()
    for b in re.finditer(r'<section class="hk-bolum" id="(k-[a-z-]+)".*?<h2[^>]*>(.*?)</h2>(.*?)</section>', s, re.S):
        kat = re.sub(r"<[^>]+>", "", b.group(2)).strip()
        for a in re.finditer(r'<a class="hm-arac" href="([^"]+)"><h3>(.*?)</h3>', b.group(3), re.S):
            if a.group(1) in gor:
                continue
            gor.add(a.group(1))
            liste.append([html.unescape(re.sub(r"<[^>]+>", "", a.group(2))).strip(), a.group(1), kat])
    return liste


def varliklari_yaz():
    global SURUM, CSS
    css = (KOK / "kaynak/ui/sns-signature.css").read_text(encoding="utf-8")
    js = ((KOK / "kaynak/ui/sns-signature.js").read_text(encoding="utf-8")
          .replace("__ARACLAR__", json.dumps(_araclar(), ensure_ascii=False))
          .replace("__IKON__", json.dumps(IK.KATEGORI)))
    sp = IK.sprite()
    d = KOK / "tasarim"
    d.mkdir(exist_ok=True)
    CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", css, flags=re.S))
    # Stil satır içi verilir (ayrı dosya yavaş mobil ağda LCP'yi ~0,5 sn geciktiriyordu); tek kaynak kaynak/ui/sns-signature.css
    for ad, icerik in (("sns-signature.js", js), ("ikonlar.svg", sp)):
        (d / ad).write_text(icerik, encoding="utf-8")
    SURUM = hashlib.sha1((css + js + sp).encode()).hexdigest()[:10]
    return SURUM


# ---------------- C / SNS Geometri ----------------
def geometri():
    """Logonun beş çubuğunun (üst, sol, orta, sağ, alt) ritmi; büyük ölçek, kırpılmış, dolu. Logo değiştirilmez; bu arka plan grafiğidir."""
    u, x0, y0 = 5.4, 250, 92
    cub = [  # (x, y, w, h) logo birimi, renk, yön, gecikme
        ((0, 0, 80, 10), "#1FA86D", "y", 0), ((0, 0, 10, 38), "#1FA86D", "d", .08), ((0, 33, 80, 10), "#F6F4EF", "y", .16),
        ((70, 38, 10, 38), "#1FA86D", "d", .24), ((0, 66, 80, 10), "#1FA86D", "y", .32)]
    def rc(b, renk, sinif="", ofs=0, stil=""):
        x, y, w, h = b
        return '<rect%s x="%.0f" y="%.0f" width="%.0f" height="%.0f" fill="%s"%s/>' % (
            (' class="%s"' % sinif) if sinif else "", x0 + x * u + ofs, y0 + y * u + ofs, w * u, h * u, renk, stil)
    golge = "".join(rc(b, "#0A3626", ofs=26) for b, _, _, _ in cub)
    ana = "".join(rc(b, renk, "ss-c " + yon, stil=' style="--g:%.2fs;--sx:%s;--sy:%s"' % (g, "0" if yon == "y" else "1", "0" if yon == "d" else "1"))
                  for b, renk, yon, g in cub)
    return ('<div class="ss-geo" aria-hidden="true"><svg viewBox="0 0 760 620" preserveAspectRatio="xMaxYMid slice" focusable="false">'
            '<polygon points="330,0 760,0 760,620 150,620" fill="#0E4B36"/>'
            + golge + ana + "</svg></div>")


def _deneyim_bas(t):
    """TR ana sayfadaki 'Mesleki deneyim' kartlarının başlıkları (sayfada zaten yayımlanmış; yeniden yazılmaz)."""
    i = t.find(">Mesleki deneyim<")
    if i < 0:
        return []
    return [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<h4[^>]*>(.*?)</h4>", t[i:i + 12000], re.S)][:4]


def _hero_tr(t):
    i = t.find('<section id="ust"')
    if i < 0:
        return t
    j = ui_a1plus._kapanis(t, i, "section")
    s = t[i:j]
    s = s.replace('<section id="ust"', '<section id="ust" class="ss-hero"', 1)
    s = re.sub(r'<svg class="hg".*?</svg>', geometri(), s, count=1, flags=re.S)
    s = re.sub(r"(</h1>)", r'\1\n<p class="ss-kim">Serdar Saraç<span>Serbest Muhasebeci Mali Müşavir</span></p>', s, count=1)
    bas = _deneyim_bas(t)
    if bas:
        ic = '<i aria-hidden="true">/</i>'.join('<a href="/hakkimizda/#hak-deneyim">%s</a>' % e(b) for b in bas)
        k = s.find('<div class="ui-cta"')
        k2 = (ui_a1plus._kapanis(s, k, "div") + len("</div>")) if k > 0 else -1
        if k2 > 0:
            s = s[:k2] + '\n<p class="ss-deneyim"><b>%s</b>%s</p>' % (T["tr"]["deneyim"], ic) + s[k2:]
    return t[:i] + s + t[j:]


def _hero_dl(t, dil):
    i = t.find('<div class="dl-hero">')
    if i < 0:
        return t
    j = ui_a1plus._kapanis(t, i, "div")
    s = t[i:j]
    ic = re.sub(r'<svg class="hg".*?</svg>', "", s[len('<div class="dl-hero">'):], count=1, flags=re.S)
    m = re.search(r'<small>Serdar Saraç · ([^<]+)</small>', t)
    kim = ('\n<p class="ss-kim">Serdar Saraç<span>%s</span></p>' % m.group(1)) if m else ""
    ic = re.sub(r"(</h1>)", lambda x: x.group(1) + kim, ic, count=1)
    yeni = '<div class="dl-hero ss-hero"><div class="ss-ic">%s</div>%s</div>' % (ic, geometri())
    return t[:i] + yeni + t[j + len("</div>"):]


# ---------------- A / SNS Atlas ----------------
def _adlar(dil):
    svg = ui_a1plus.HARITA_SVG
    ad = {}
    for k in ui_a1plus.PAZAR_SIRA:
        m = re.search(r'data-k="%s".*?<text[^>]*data-tr="([^"]*)" data-ar="([^"]*)" data-en="([^"]*)" data-fa="([^"]*)"' % k, svg, re.S)
        ad[k] = html.unescape({"tr": m.group(1), "ar": m.group(2), "en": m.group(3), "fa": m.group(4)}[dil])
    return ad


def atlas_blogu(dil):
    m = ui_a1plus.M[dil]
    ad = _adlar(dil)
    P = ATLAS["noktalar"]
    def bag(k):
        url = (ui_a1plus.REHBER.get(k) or {}).get(dil)
        return url if url and (KOK / url.strip("/") / "index.html").exists() else None
    isaret = "".join('<g class="at-n" data-k="%s"><circle cx="%s" cy="%s" r="10"/><text x="%s" y="%.1f">%d</text></g>'
                     % (k, P[k][0], P[k][1], P[k][0], P[k][1] + 4, n + 1) for n, k in enumerate(ui_a1plus.PAZAR_SIRA))
    tx, ty = P["TUR"]
    tr_e = '<text class="at-tr-e" x="%s" y="%s" text-anchor="middle" fill="#F6F4EF" style="fill:#F6F4EF">%s</text>' % (tx, ty + 4, e(T[dil]["tr"]))
    svg = ATLAS_SVG.replace('<svg class="atlas" viewBox', '<svg class="atlas" role="img" aria-labelledby="ss-at-b ss-at-a" focusable="false" viewBox', 1)
    svg = svg.replace("<defs>", '<title id="ss-at-b">%s</title><desc id="ss-at-a">%s</desc><defs>' % (e(m["harita_b"]), e(m["hb_not"])), 1)
    svg = svg.replace("</g></svg>", "</g>" + isaret + tr_e + "</svg>")
    li = []
    for n, k in enumerate(ui_a1plus.PAZAR_SIRA):
        u = bag(k)
        icerik = ('<a href="%s" data-k="%s">%s</a><em>%s</em>' % (u, k, e(ad[k]), e(T[dil]["rehber"]))) if u else e(ad[k])
        li.append('<li data-k="%s"><span aria-hidden="true">%02d</span>%s</li>' % (k, n + 1, icerik))
    # Harita SVG'si (~60 KB) sayfaya gömülmez: /tasarim/atlas-<dil>.svg dosyasına yazılır, bölüm görünür olunca betikle
    # satır içine alınır (biçim ve vurgu etkileşimi için). Yer tutucu oranı sabit olduğu için sayfa kaymaz; liste her zaman HTML'de.
    (KOK / "tasarim" / ("atlas-%s.svg" % dil)).write_text(svg, encoding="utf-8")
    return ('<figure class="ss-atlas"><div class="ss-atlas-h" data-atlas="/tasarim/atlas-%s.svg?v=%s"></div><figcaption><p class="ss-ust-e">%s</p><p class="ss-atlas-b">%s</p>'
            '<ol>%s</ol><small>%s</small></figcaption></figure>' % (dil, SURUM, e(m["hb"]), e(m["hb_alt"]), "".join(li), e(m["hb_not"])))


# ---------------- Hesaplama Merkezi dizini ----------------
def _hm_dizin(t):
    i = t.find('<p class="hm-ust">SNS İş Dünyası</p>')
    k = t.find('<nav class="hk-kat"')
    if i < 0 or k < 0:
        return t
    kson = t.find("</nav>", k) + 6
    nav = t[k:kson]
    nav = re.sub(r'(<a class="hk-kart" href="#(k-[a-z-]+)" data-k="k-[a-z-]+">)<svg.*?</svg>',
                 lambda x: x.group(1) + IK.kullan(IK.KATEGORI.get(x.group(2), "pratik")), nav, flags=re.S)
    return t[:i] + '<div class="ss-dizin"><div class="ss-dizin-p">' + t[i:k] + "</div>" + nav + "</div>" + t[kson:]


# ---------------- yazılar: içindekiler ----------------
def _kimlik(s, kul):
    b = html.unescape(re.sub(r"<[^>]+>", "", s)).lower()
    b = b.translate(str.maketrans("çğıöşüâîû", "cgiosuaiu"))
    b = re.sub(r"[^a-z0-9]+", "-", b).strip("-")[:48] or "bolum"
    x, n = b, 2
    while x in kul:
        x, n = "%s-%d" % (b, n), n + 1
    kul.add(x)
    return x


def _icindekiler(t, dil):
    a = t.find('<article class="yz"')
    if a < 0:
        return t
    b = t.find("</article>", a)
    s = t[a:b]
    bas = re.findall(r'<h2 class="yz-ara"(?:\s+id="([^"]*)")?>(.*?)</h2>', s, re.S)
    if len(bas) < 3:
        return t
    kul = set(re.findall(r'\sid="([^"]+)"', t))
    liste = []
    def kim(m):
        idv = m.group(1) or _kimlik(m.group(2), kul)
        liste.append((idv, re.sub(r"^\d+[.)]\s*", "", re.sub(r"<[^>]+>", "", m.group(2)).strip())))
        return '<h2 class="yz-ara" id="%s">%s</h2>' % (idv, m.group(2))
    s = re.sub(r'<h2 class="yz-ara"(?:\s+id="([^"]*)")?>(.*?)</h2>', kim, s, flags=re.S)
    nav = ('<nav class="ss-icindekiler" aria-label="%s"><h2>%s</h2><ol>%s</ol></nav>'
           % (T[dil]["ic"], T[dil]["ic"], "".join('<li><a href="#%s">%s</a></li>' % (i, x) for i, x in liste)))
    s = s.replace('<article class="yz"', '<article class="yz ss-ic-var"', 1)
    m = re.search(r'<p class="yz-meta">.*?</p>', s, re.S)
    s = (s[:m.end()] + nav + s[m.end():]) if m else s.replace(">", ">" + nav, 1)
    return t[:a] + s + t[b:]


# ---------------- ana giriş ----------------
def uygula(t, yol):
    if 'class="sig"' in t or "</head>" not in t or "</header>" not in t:
        return t
    dil = ui_a1plus._dil(t)
    t = re.sub(r"<html([^>]*)>", lambda m: '<html class="sig"%s>' % m.group(1), t, count=1)
    t = t.replace("</head>", '<style id="ss-sig">%s</style>\n</head>' % CSS, 1)
    t = t.replace("</body>", '<script src="/tasarim/sns-signature.js?v=%s" defer></script>\n</body>' % SURUM, 1)
    ana = ui_a1plus.ANA_SAYFA.get(yol) == dil
    if ana:
        t = _hero_tr(t) if dil == "tr" else _hero_dl(t, dil)
        t = re.sub(r'<figure class="hb hb-hareket">.*?</figure>', lambda _: atlas_blogu(dil), t, count=1, flags=re.S)
    if yol == "hesaplama-merkezi/index.html":
        t = _hm_dizin(t)
    if '<article class="yz"' in t:
        t = _icindekiler(t, dil)
    return t
