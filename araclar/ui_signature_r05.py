"""SNS-UI-010-R05 · Türkçe ana sayfa ve Hesaplama Merkezi (dizin) — görsel prototip katmanı

ui_signature.uygula() sonunda YALNIZ iki sayfada çalışır: index.html ve hesaplama-merkezi/index.html.
Tasarım ölçüsü: birleşik masaüstü/mobil referans ve "SNS Finansal Dizin" referansı (oranlar görsellerden ölçüldü).
Değişmeyenler: logo SVG'si, menü, hesap betikleri, duyuru/takvim/mesai betikleri, bağlantı adresleri, başlık etiketi, meta ve JSON-LD.
Uzun metinler silinmez; giriş alanından ilgili alt bölüme taşınır. Stil: kaynak/ui/sns-r05.css
"""
import html, json, math, re
from pathlib import Path

import ui_a1plus
import ui_signature_ikon as IK

e = html.escape
KOK = Path(__file__).resolve().parent.parent
SAYFALAR = ("index.html", "hesaplama-merkezi/index.html")

# ---------------- dokuz ikon (60 birim yükseklik, değişken genişlik; ölçüler Finansal Dizin referansından) ----------------
K, O, Y, Z = "var(--i1,#171B1A)", "var(--i2,#0E4B36)", "var(--i3,#1FA86D)", "var(--i0,#F6F4EF)"


def r(x, y, w, h, f):
    return '<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>' % (x, y, w, h, f)


def p(noktalar, f):
    return '<polygon points="%s" fill="%s"/>' % (noktalar, f)


def _kure():
    """Yatay kuşaklardan oluşan küre: her kuşak, düşey eksenin iki yanında daire yayıyla kesilir."""
    cx, cy, R, bos = 37, 30, 28.5, 6
    s = ""
    for y1, y2, f in ((1.5, 12.2, Y), (15.4, 23.8, O), (36.2, 44.6, O), (47.8, 58.5, Y)):
        a, b = (math.sqrt(max(0, R * R - (y - cy) ** 2)) for y in (y1, y2))
        a, b = max(a, bos), max(b, bos)
        s += '<path fill="%s" d="M%.1f %g H%g V%g H%.1f A%g %g 0 0 1 %.1f %gZ"/>' % (f, cx - a, y1, cx - bos, y2, cx - b, R, R, cx - a, y1)
        s += '<path fill="%s" d="M%.1f %g H%g V%g H%.1f A%g %g 0 0 0 %.1f %gZ"/>' % (f, cx + a, y1, cx + bos, y2, cx + b, R, R, cx + a, y1)
    return s + r(cx - 2.6, 0, 5.2, 60, K) + r(0, cy - 2.4, 74, 4.8, K)


IKON = {  # anahtar: (genişlik, çizim)
    # vinç kirişi + askı + oluklu konteyner, yanında istiflenmiş yük
    "dis": (96, r(3, 0, 48, 6, K) + r(24, 6, 6, 9, K) + p("24,14 30,14 45,22 45,25 41,25 27,18.5 13,25 9,25 9,22", K)
            + r(0, 29, 54, 28, Y) + "".join(r(x, 34.5, 4, 17, Z) for x in (7, 16, 25, 34, 43))
            + r(67, 27, 20, 15, K) + r(57, 45, 19, 15, O) + r(78, 45, 18, 15, Y)),
    # defter sırtı ve kayıt satırları
    "vergi": (96, r(0, 0, 27, 60, O) + r(31, 0, 65, 14, O) + r(31, 18, 65, 14, O) + r(31, 36, 65, 14, K) + r(31, 54, 65, 6, Y)),
    "finans": (92, r(0, 35, 28, 25, K) + r(32, 17, 28, 43, O) + r(64, 0, 28, 60, Y)),
    "personel": (72, r(7, 0, 19, 19, K) + r(46, 0, 18, 18, K) + r(0, 23, 34, 37, O) + r(38, 22, 34, 38, Y)),
    "sirket": (98, r(36, 0, 26, 22, O) + r(47.7, 22, 2.6, 8, K) + r(11, 28, 76, 2.6, K)
               + r(11, 28, 2.6, 9, K) + r(47.7, 28, 2.6, 9, K) + r(84.4, 28, 2.6, 9, K)
               + r(0, 40, 25, 20, K) + r(36.5, 40, 25, 20, K) + r(73, 40, 25, 20, K)),
    "ulus": (74, _kure()),
    # eğimli çatılı yapı kesiti + araç/yük kütlesi, ortak taban
    "gayri": (100, p("8,17 60,0 60,50 8,50", O) + r(17, 27, 7, 23, Z) + r(30, 27, 7, 23, Z) + r(43, 27, 7, 23, Z)
              + r(0, 53, 67, 7, Y) + r(64, 24, 23, 29, K) + r(70, 53, 30, 7, K)),
    "belge": (76, p("0,0 55,0 55,9 18,9 18,51 0,51", Y) + r(22, 13, 54, 47, K)
              + r(31, 22, 36, 5.5, Z) + r(31, 33.5, 36, 5.5, Z) + r(31, 45, 25, 5.5, Z)),
    "pratik": (102, "".join(r(c * 35, s * 21.5, 32, 17, K if s == 0 else Y) for s in range(3) for c in range(3))),
}


def ikon(k):
    g, ic = IKON[k]
    return '<svg class="r5-ik" viewBox="0 0 %d 60" style="--g:%g" aria-hidden="true" focusable="false">%s</svg>' % (g, g / 60, ic)


# ---------------- giriş geometrisi: logonun beş çubuğundan 45° kesimli kütle ----------------
def _s(krem, kutu, sinif):
    return ('<svg class="%s" viewBox="%s" preserveAspectRatio="xMaxYMax meet" focusable="false">%s'
            '<polygon fill="#1B7B4A" points="502,165 460,213 460,298 593,298 593,349 626,349 626,256 502,256"/>'
            '<polygon fill="#0B0D0C" points="502,165 1400,165 1400,209 544,209 544,243 658,243 686,271 686,349 626,409 366,409 426,349 626,349 626,256 502,256"/></svg>'
            % (sinif, kutu, krem))


def geometri():
    genis = '<polygon fill="#F4F1EA" points="557,101 1400,101 1400,409 610,409 610,250 530,250 530,165 502,165"/>'
    dar = '<polygon fill="#F4F1EA" points="540,205 1400,205 1400,409 610,409 610,250 540,250"/>'
    return ('<div class="r5-geo" aria-hidden="true">' + _s(genis, "366 101 358 308", "r5-geo-g") + _s(dar, "456 165 268 244", "r5-geo-d") + "</div>")


def bant_geometri():
    """Bandın sağındaki açılı düzlemler: aynı 45° kesim, ince yeşil çizgi."""
    return ('<svg class="r5-bg" viewBox="0 0 420 200" preserveAspectRatio="xMaxYMid slice" aria-hidden="true" focusable="false">'
            '<polygon fill="#F4F1EA" points="420,0 360,0 260,100 170,100 70,200 420,200"/>'
            '<polygon fill="#17201D" points="420,62 330,152 218,152 170,200 420,200"/>'
            '<polygon fill="#0E4B36" points="420,0 420,96 330,96 290,136 206,136 142,200 420,200"/>'
            '<polygon fill="#1FA86D" points="420,96 420,200 316,200"/>'
            '<polyline fill="none" stroke="#1FA86D" stroke-width="2" points="0,200 116,84 244,84 328,0"/></svg>')


# ---------------- yardımcılar ----------------
def _sade(s):
    return re.sub(r'\s(?:style|aria-hidden="true" style)="[^"]*"', "", s)


def _metin(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def _bolum(t, kimlik):
    i = t.find('<section id="%s"' % kimlik)
    return i, ui_a1plus._kapanis(t, i, "section") + len("</section>")


def _degistir(t, kimlik, yeni):
    i, j = _bolum(t, kimlik)
    return t[:i] + yeni + t[j:]


def _bul(desen, s, n=1):
    m = re.search(desen, s, re.S)
    if not m:
        raise ValueError("R05: beklenen içerik bulunamadı: " + desen)
    return m.group(n)


def _css_suz(css, desen):
    """Aynı bölümü biçimlendiren eski kuralları (satır içi A1/R04) bu iki sayfadan çıkarır; @font-face ve diğer kurallar aynen kalır."""
    cikti, i = [], 0
    while i < len(css):
        a = css.find("{", i)
        if a < 0:
            cikti.append(css[i:]); break
        d, k = 1, a + 1
        while k < len(css) and d:
            d += (css[k] == "{") - (css[k] == "}"); k += 1
        sec, govde = css[i:a], css[a + 1:k - 1]
        if sec.strip().startswith(("@media", "@supports")):
            ic = _css_suz(govde, desen)
            if ic.strip():
                cikti.append(sec + "{" + ic + "}")
        elif sec.strip().startswith("@") or not re.search(desen, sec):
            cikti.append(css[i:k])
        i = k
    return "".join(cikti)


def _stil(t, desen):
    css = (KOK / "kaynak/ui/sns-r05.css").read_text(encoding="utf-8")
    css = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", css, flags=re.S))
    t = re.sub(r"(<style[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + _css_suz(m.group(2), desen) + m.group(3), t, flags=re.S)
    return t.replace("</head>", '<style id="ss-r05">%s</style>\n</head>' % css, 1)


def _bas(kimlik, baslik, aciklama):
    return '<header class="r5-bas"><h2%s>%s</h2><p>%s</p></header>' % ((' id="%s"' % kimlik) if kimlik else "", baslik, aciklama)


# ---------------- Finansal Dizin ----------------
def _sik():
    import ui_signature
    return ui_signature._hm_menu_bilgi()[1]


def _panel(bas, ara):
    sik = "".join('<li><a href="%s">%s</a></li>' % (u, e(a)) for a, u in _sik())
    tum = "#tum-araclar" if bas == "h1" else "/hesaplama-merkezi/#tum-araclar"
    return ('<div class="r5-panel"><%s%s>Hesaplama <br>Merkezi</%s><p class="r5-alt">Vergi, finans ve dış ticaret araçları</p>%s'
            '<div class="r5-panel-son"><p><a href="%s" data-r5-tum>Tüm araçlar</a></p>'
            '<details><summary>Sık kullanılanlar</summary><ul>%s</ul></details></div></div>'
            % (bas, "" if bas == "h1" else ' id="ss-hm-b"', bas, ara, tum, sik))


def _hucreler(kok, sinif):
    import ui_signature
    s = ""
    for k, b, sp, em in ui_signature._kategoriler():
        s += ('<a class="%s" href="%s#%s" data-k="%s">%s<b>%s</b><span>%s</span><em>%s</em></a>\n'
              % (sinif, kok, k, k, ikon(IK.KATEGORI.get(k, "pratik")), b, sp, em))
    return s


def _ana_dizin():
    return ('<section id="ss-hm" class="r5-dizin" aria-labelledby="ss-hm-b">%s<nav class="r5-kat" aria-label="Hesaplama kategorileri">%s</nav></section>'
            % (_panel("h2", '<div data-ss-ara></div>'), _hucreler("/hesaplama-merkezi/", "r5-h")))


def _hm(t):
    i = t.find('<div class="ss-dizin">')
    j = ui_a1plus._kapanis(t, i, "div") + len("</div>")
    s = t[i:j]
    giris = _bul(r'<p class="hm-giris">(.*?)</p>', s)
    ara = re.sub(r"<svg.*?</svg>", "", _bul(r'(<div class="hk-ara">.*?</div>)', s), flags=re.S).replace('placeholder="Hesaplama aracı ara…"', 'placeholder="Araç ara"')
    stil = _bul(r"(<style>.*?</style>)", s)
    sonuc = _bul(r'(<div class="hk-sonuc".*?</p></div>)', t[j:])
    t = t[:j] + t[j:].replace(sonuc, "", 1)
    t = (t[:i] + stil + '<div class="r5-dizin r5-dizin-hm">' + _panel("h1", ara) + '<div class="r5-sag"><nav class="hk-kat r5-kat" aria-label="Hesaplama kategorileri">'
         + _hucreler("", "hk-kart r5-h") + "</nav>" + sonuc + '</div></div><p class="r5-hm-giris">' + giris + "</p>" + t[j:])
    # Nefes molası: aynı içerik ve betik, varsayılan kapalı ve kompakt açılır alan
    a = t.find('<h2 id="mola">Mola</h2>')
    n = t.find('<div class="nf" id="nefes">', a)
    b = ui_a1plus._kapanis(t, n, "div") + len("</div>")
    blok = t[a + len('<h2 id="mola">Mola</h2>'):b]
    t = t[:a] + ('<details class="r5-ac r5-mola" id="mola"><summary>Mola<small>Üç dakikalık nefes molası</small></summary>' + blok + "</details>") + t[b:]
    # "Tüm araçlar": bütün kategori listelerini birlikte açar (arama ve kategori betiği değişmez)
    t = t.replace("</body>", """<script>
(function(){var a=document.querySelector('[data-r5-tum]');if(!a)return;
 function ac(){var g=document.getElementById('hk-ara');if(g&&g.value){g.value='';g.dispatchEvent(new Event('input'))}
  var b=document.querySelectorAll('.hk-bolum');b.forEach(function(x){x.classList.add('acik')});document.querySelectorAll('a.hk-kart').forEach(function(x){x.classList.remove('secili');x.removeAttribute('aria-current')});if(b[0])b[0].scrollIntoView()}
 a.addEventListener('click',function(e){e.preventDefault();ac()});if(location.hash==='#tum-araclar')ac();
 window.addEventListener('hashchange',function(){if(location.hash==='#tum-araclar')ac()})})();
</script>
</body>""", 1)
    # Döner duyuru şeridi dizinin altına iner; panel başlıkla birleşir
    a = t.find('<nav class="sg"')
    serit = t[a:t.find("</nav>", a) + 6]
    t = t[:a] + t[a + len(serit):]
    t = t.replace('<p class="r5-hm-giris">', serit + '<p class="r5-hm-giris">', 1)
    t = _kunye(t)
    return _stil(t, r"hk-kart|hk-kat\b|hk-ara|ss-dizin|ss-hm-bol|ss-kart|ss-kat|\.nf\{")


# ---------------- ana sayfa bölümleri ----------------
def _hero(t):
    """H1 ve adres bağlantıları aynı; uzun tanıtım cümlesi 'Dış ticaret' bölümüne, oda/sicil satırı mesleki bölüme taşınır."""
    return ('<section id="ust" class="r5-hero"><div class="r5-hero-ic"><h1>Serbest Muhasebeci <br>Mali Müşavirlik Bürosu</h1>'
            '<p class="r5-kim">Serdar Saraç, SMMM</p>'
            '<p class="r5-alan"><span>Muhasebe</span> <span>Vergi</span> <span>Finans Yönetimi</span> <span>Dış Ticaret</span></p>'
            '<p class="r5-bag"><a href="/hizmetler/">Hizmetler</a><a href="/hesaplama-merkezi/">Hesaplama Merkezi</a></p></div>' + geometri() + "</section>")


def _yazi(t, yol):
    """Sayfada zaten yayımlanan yazı listesinden başlık; yazının kendi açıklamasından ilk cümle."""
    baslik = None
    for m in re.finditer(r'"baslik": "((?:[^"\\]|\\.)*)", "url": "%s"' % re.escape(yol), t):
        baslik = json.loads('"%s"' % m.group(1))
    s = (KOK / yol.strip("/") / "index.html").read_text(encoding="utf-8")
    a = html.unescape(_bul(r'<meta name="description" content="([^"]*)"', s))
    ilk = re.split(r"(?<=[^\d])[.;:]\s+|(?<=%100)\.\s+", a)[0].rstrip(".")
    return baslik, ilk + ("?" if ilk.endswith("ne değişti") else ".")


DIS_TICARET = ("/yazilar/libyaya-ihracatta-akreditif-ve-tahsilat/", "/yazilar/ihracatta-vergisel-avantajlar/", "/yazilar/gecici-ihracat-4-kritik-husus/")


def _gundem(t):
    i, j = _bolum(t, "canli")
    s = _sade(t[i:j])
    bas = _bul(r"<h2>(.*?)</h2>", s)
    ack = _bul(r"</h2>\s*<p>(.*?)</p>", s)
    tur, ism = (_bul(r'(<div data-duyuru="%s">.*?</div>)' % k, s) for k in ("turmob", "ismmmo"))
    takvim = _bul(r"(<p data-takvim-alt>.*?)</section>", s)
    dis = "".join('<li><a href="%s">%s</a></li>' % (u, e(_yazi(t, u)[0])) for u in DIS_TICARET)
    mesai = _bul(r"<h3>Şu an mesai saatinde mi\?</h3>(.*?)</section>", s)
    # Döner başlık şeridi (duyuru botu) kaldırılmaz; bölümün kapanış satırı olur
    a = t.find('<nav class="sg"')
    serit = t[a:t.find("</nav>", a) + 6]
    t = t[:a] + t[a + len(serit):]
    yeni = ('<section id="canli" class="r5-b" aria-labelledby="r5-gundem">' + _bas("r5-gundem", "SNS Gündem", bas + ". " + ack)
            + '<div class="r5-sut r5-uc"><section aria-labelledby="r5-mev"><h3 id="r5-mev">Mevzuat</h3><p class="r5-kay">TÜRMOB sirkülerleri</p>' + tur
            + '<p class="r5-kay">İSMMMO duyuruları</p>' + ism
            + '<p class="r5-git"><a href="/gundem/#gundem-turmob">Tüm TÜRMOB sirkülerleri →</a><a href="/gundem/#gundem-ismmmo">Tüm İSMMMO duyuruları →</a></p></section>'
            + '<section aria-labelledby="takvim-kart"><h3 id="takvim-kart">Vergi Takvimi</h3>' + takvim + "</section>"
            + '<section aria-labelledby="r5-dis"><h3 id="r5-dis">Dış Ticaret</h3><p class="r5-kay">Büro yazıları</p><ul class="r5-liste">' + dis
            + '</ul><p class="r5-git"><a href="/uluslararasi-ticaret/">Dış ticaret hizmetleri →</a><a href="/gundem/">Gündemin tamamı →</a></p></section></div>'
            + serit + "</section>")
    return _degistir(t, "canli", yeni), mesai


def _hizmetler(t):
    i, j = _bolum(t, "hizmetler")
    s = _sade(t[i:j])
    ack = _bul(r"</h2>\s*</div>\s*<p>(.*?)</p>", s)
    oge = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", s, re.S)
    rehber = re.findall(r'<a href="([^"]+)">([^<]+→)</a>', s)
    hucre = "".join("<div><h3>%s</h3><ul>%s</ul></div>" % (b, "".join("<li>%s</li>" % x for x in re.split(r"<br\s*/?>", m))) for b, m in oge)
    return _degistir(t, "hizmetler", '<section id="hizmetler" class="r5-b" aria-labelledby="r5-hiz">' + _bas("r5-hiz", "Hizmetlerimiz", ack)
                     + '<div class="r5-hiz">' + hucre + '</div><p class="r5-git r5-git-y"><a href="/hizmetler/">Hizmetlerin tamamı →</a>'
                     + "".join('<a href="%s">%s</a>' % x for x in rehber) + "</p></section>\n" + _ana_dizin())


SIRA = ("LBY", "QAT", "IRQ", "ARE", "SAU", "EGY", "LBN", "IRN", "GBR")


def _atlas(t, tanitim, mesai):
    i, j = _bolum(t, "ulus-bolum")
    s = t[i:j]
    li = dict(re.findall(r'(?:<li data-k="([A-Z]{3})"><span aria-hidden="true">\d+</span>)(.*?)</li>', s, re.S))
    if set(li) != set(SIRA):
        raise ValueError("R05: hedef ülke listesi değişmiş")
    kutu = _bul(r'(<div class="ss-atlas-h"[^>]*></div>)', s)
    baslik, notu = _bul(r'<p class="ss-atlas-b">(.*?)</p>', s), _bul(r"<small>(.*?)</small></figcaption>", s)
    sade = _sade(s)
    h2, ar, met = _bul(r"<h2>(.*?)</h2>", sade), _bul(r'(<p dir="rtl" lang="ar">.*?</p>)', sade), _bul(r"</p>\s*<p>(Yurt dışında.*?)</p>", sade)
    dort = "".join("<div><h4>%s</h4><p>%s</p></div>" % x for x in re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", sade, re.S))
    liste = "".join('<li data-k="%s">%s</li>' % (k, li[k]) for k in SIRA)
    return _degistir(t, "ulus-bolum", '<section id="ulus-bolum" class="r5-b r5-ulus" aria-labelledby="r5-at"><figure class="ss-atlas r5-atlas">' + kutu
                     + '<figcaption><h2 id="r5-at">%s</h2><ol>%s</ol><small>%s</small></figcaption></figure>' % (baslik, liste, notu)
                     + '<div class="r5-ikili"><div><h3>%s</h3><p>%s</p><p>%s</p>%s</div><div class="r5-dort">%s</div></div>' % (h2, tanitim, met, ar, dort)
                     + '<details class="r5-ac"><summary>Şu an mesai saatinde mi?<small>Seçili şehirlerde yerel saat</small></summary>' + mesai + "</details></section>")


FOTO = {  # yazı adresi: (dosya, odak) — lisans kayıtları: _belgeler/GORSEL-LISANSLARI.md
    "/yazilar/e-ticaret-yeni-gumruk-kurallari/": "liman",
    "/yazilar/hizmet-ihracati-yuzde-100-kazanc-indirimi/": "cephe",
    "/yazilar/kurgan-vergi-denetimi/": "masa",
}


def _foto(ad, boy):
    k = "/tasarim/foto/" + ad
    return ('<picture><source type="image/webp" srcset="%s-640.webp 640w, %s-1200.webp 1200w" sizes="%s"><img src="%s-960.jpg" width="1200" height="600" alt="" loading="lazy" decoding="async"></picture>'
            % (k, k, boy, k))


def _yazilar(t):
    i, j = _bolum(t, "yazilar")
    s = _sade(t[i:j])
    mev = dict((u, (kat, b)) for kat, u, b in re.findall(r'<p>([^<]+)</p><h3><a href="([^"]+)">(.*?)</a></h3>', s, re.S))
    bag = re.findall(r'<a href="([^"]+)">([^<]+→)</a>', s)
    kart = ""
    for n, (u, f) in enumerate(FOTO.items()):
        kat, b = mev.pop(u)
        kart += ('<article%s>%s<div><h3><a href="%s">%s</a></h3><p>%s</p><p class="r5-git"><a href="%s" tabindex="-1" aria-hidden="true">İncele →</a></p></div></article>'
                 % (' class="r5-genis"' if n == 2 else "", _foto(f, "(max-width:700px) 42vw, 600px"), u, b, e(_yazi(t, u)[1]), u))
    if mev:
        raise ValueError("R05: fotoğrafsız yazı kaldı: %s" % list(mev))
    return _degistir(t, "yazilar", '<section id="yazilar" class="r5-b" aria-labelledby="r5-yz">'
                     + _bas("r5-yz", "Analizler ve görüşler", "İş dünyası, dış ticaret ve finans yönetimi alanlarında değerlendirme ve bilgilendirici içerikler.")
                     + '<div class="r5-yz">' + kart + '</div><p class="r5-git r5-git-y">' + "".join('<a href="%s">%s</a>' % x for x in reversed(bag)) + "</p></section>")


def _hakkimizda(t):
    i = t.find('<section class="ss-bant"')
    t = t[:i] + t[ui_a1plus._kapanis(t, i, "section") + len("</section>"):]
    i, j = _bolum(t, "hakkimizda")
    s = _sade(t[i:j])
    img = _bul(r'(<img alt="Serdar Saraç"[^>]*>)', s).replace("<img ", '<img width="360" height="360" loading="lazy" ', 1)
    cumle = _bul(r"<p>(2000 yılından bu yana.*?)</p>", s)
    sicil = _bul(r"<p>(İstanbul SMMM Odası · Sicil No \d+)</p>", s)
    oge = "".join("<article><h4>%s</h4><p>%s</p></article>" % x for x in re.findall(r"<h4>(.*?)</h4>\s*<p>(.*?)</p>", s, re.S))
    ol = "".join("<li><b>%s</b>%s</li>" % x for x in re.findall(r"<li><span>(.*?)</span>\s*<br\s*/?>\s*<span>(.*?)</span></li>", s, re.S))
    return _degistir(t, "hakkimizda", '<section id="hakkimizda" aria-labelledby="r5-hak"><div class="r5-bant"><div class="r5-bant-ic"><h2 id="r5-hak">Serdar Saraç, SMMM</h2>'
                     '<p>Serbest Muhasebeci Mali Müşavir · %s</p><p><a href="/hakkimizda/#hak-deneyim">Mesleki deneyim →</a></p></div>%s</div>'
                     '<div class="r5-b r5-hak"><div class="r5-hak-s">%s<p>%s</p><p class="r5-git"><a href="/hakkimizda/">Özgeçmişin tamamı →</a></p></div>'
                     '<div><h3>Mesleki deneyim</h3><div class="r5-den">%s</div><ol class="r5-yil">%s</ol></div></div></section>' % (sicil, bant_geometri(), img, cumle, oge, ol))


def _iletisim(t):
    i, j = _bolum(t, "iletisim")
    s = _sade(t[i:j])
    wa = _bul(r'(<a href="https://wa\.me/[^"]*"[^>]*>)', s)
    tel, m1, m2 = _bul(r'(<a href="tel:.*?</a>)', s), _bul(r'(<a href="mailto:serdar.*?</a>)', s), _bul(r'(<a href="mailto:info.*?</a>)', s)
    adres, yol = _bul(r"<span>(Hamidiye.*?)</span>", s), _bul(r'(<a href="https://maps\.app[^>]*>)Yol', s)
    ifr = _bul(r"(<iframe.*?</iframe>)", s)
    return _degistir(t, "iletisim", '<section id="iletisim" class="r5-b r5-ilet" aria-labelledby="r5-il"><div><h2 id="r5-il">İletişim bilgileri</h2><dl>'
                     '<div><dt>Telefon</dt><dd class="r5-tel">%s</dd></div><div><dt>E-posta</dt><dd>%s<br>%s</dd></div><div><dt>Adres</dt><dd>%s</dd></div></dl>'
                     '<p class="r5-dugme">%sWhatsApp ile iletişim</a><a href="/iletisim/">İletişim sayfası →</a></p></div>'
                     '<div class="r5-harita"><div class="r5-harita-k"><p class="r5-harita-y">%s</p>%s</div><p>Çelik Özer İş Merkezi, Kağıthane / İstanbul %sGoogle Haritalar’da aç →</a></p></div></section>'
                     % (tel, m1, m2, adres, wa.replace("<a ", '<a class="r5-wa" ', 1), adres, ifr, yol))


def _son(t):
    """Erişilebilirlik satırı ve büro künyesi: aynı içerik, ince çizgili kompakt düzen."""
    i, j = _bolum(t, "erisim-bolum")
    s = _sade(t[i:j])
    h2, met = _bul(r'(<h2 id="erisim-baslik">.*?</h2>)', s), _bul(r"</h2>\s*(<p>.*?</p>)", s)
    er = '<section id="erisim-bolum" class="r5-b r5-er" aria-labelledby="erisim-baslik"><div>%s</div><div>%s<p class="r5-git"><a href="/erisilebilirlik/">Erişilebilirlik beyanı →</a></p></div></section>' % (h2, met)
    return _kunye(t[:i] + er + t[j:])


def _kunye(t):
    k = t.rfind("<section", 0, t.find(">Büro sahibi<"))
    k2 = ui_a1plus._kapanis(t, k, "section") + len("</section>")
    ku = _sade(t[k:k2]).replace("<section>", '<section class="r5-b r5-kun" aria-label="Büro künyesi">', 1)
    f = t.find("<footer", k2)
    f2 = t.find("</footer>", f)
    wa = '<a class="r5-wa" href="%s" target="_blank" rel="noopener">' % _bul(r'<a class="sns-wa" href="([^"]+)"', t)
    fo = _sade(t[f:f2]).replace("<footer>", '<footer class="r5-alt-b"><div>', 1) + wa + "WhatsApp</a></div>"
    return t[:k] + ku + t[k2:f] + fo + t[f2:]


def _ana(t):
    i, j = _bolum(t, "ust")
    tanitim = re.sub(r"\s+", " ", _bul(r"<p>(Kağıthane / İstanbul'da faaliyet.*?)</p>", _sade(t[i:j])))
    t, mesai = _gundem(t)
    i, j = _bolum(t, "ss-hm")
    t = t[:i] + t[j:]
    t = _hizmetler(t)
    t = _atlas(t, tanitim, mesai)
    t = _yazilar(t)
    t = _hakkimizda(t)
    t = _iletisim(t)
    t = _son(t)
    t = _degistir(t, "ust", _hero(t))
    return _stil(t, r"#ust|#canli|#hizmetler|#yazilar|#ulus-bolum|#iletisim|#hakkimizda|ss-hero|dl-hero|ss-geo|ss-kim|ss-hz|ss-deneyim|ss-atlas|\.at-|ss-bant|ss-yz|ss-dizin|ss-hm-bol|ss-kart|ss-kat|ss-sik|ss-tum|dy-oge|\.hb\b")


def uygula(t, yol):
    if yol not in SAYFALAR or 'id="ss-r05"' in t:
        return t
    t = _ana(t) if yol == "index.html" else _hm(t)
    return t.replace('<html class="sig"', '<html class="sig r05"', 1)
