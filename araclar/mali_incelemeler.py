"""SNS Mali İncelemeler · D Plus (Duet R05, 1240 px) site entegrasyonu

Yayın kararı derleme sırasında izin listesinden okunur: kaynak/mali-incelemeler/yayin.json → {"yayinda": ["<slug>", ...]}.
Liste boşsa (S0) hiçbir şey üretilmez ve hiçbir sayfa değişmez: yeni bölüm, adres, bağlantı, stil, betik veya varlık yoktur.
Listede olmayan yazı kaynağı derlenmez; listedeki her ad için kaynak dosya zorunludur. Tarihe bağlı kendiliğinden açılma yoktur.
Yerel inceleme için başka bir liste SNS_MI_LISTE=<dosya yolu> ile verilebilir (kur ve duyuru botları bu değişkeni vermez).

Üretilenler (liste doluysa): /mali-incelemeler/ arşivi, /mali-incelemeler/<slug>/ yazı sayfaları; ana sayfada Hesaplama Merkezi'nden sonra
bağımsız bölüm ve kapakta bağlantı; Türkçe sayfaların Rehberler satırında dördüncü bağlantı (901–1239 px'te "Rehberler" düğmesi).
Stil: kaynak/ui/sns-mi.css. Yazılar yalnız Türkçe; EN/AR/FA sayfalarına dokunulmaz.
"""
import html, json, os, re

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KAYNAK = os.path.join(KOK, "kaynak", "mali-incelemeler")
ALAN = "https://snsdanismanlik.com.tr"
ARSIV = "/mali-incelemeler/"
# SNS Premium R02: görünür ad "Mali Mütalaa" (adresler ve sayfa içi #mali-incelemeler hedefi aynı kalır); giriş ana menüde,
# Rehberler satırında ve kapakta ikinci giriş yoktur (araclar/ui_premium.py)
AD = "Mali Mütalaa"
ALT = "HMK m. 293 kapsamında mali uzman görüşü"
ANA_MENU = True
ACIKLAMA = ("Ticari uyuşmazlıklarda muhasebe kayıtlarının, finansal verilerin ve hesaplama yöntemlerinin incelenmesine ilişkin "
            "mesleki yazılar ve örnek çalışmalar.")
# Premium R04-04: Türkçe arşiv sayfasının girişi, meta açıklaması ve yapılandırılmış verisi (ana sayfa bölümü ve menü ACIKLAMA ile kalır)
ARSIV_ACIKLAMA = ("Ticari uyuşmazlıklarda kâr kaybı, alacak bakiyesi, bilirkişi raporlarındaki mali hesaplar ve muhasebe kayıtlarının "
                  "incelenmesine ilişkin örnek çalışmalar.")
KAYDIR_NOT = "Tablonun devamı için yana kaydırabilirsiniz."
YAZAR = "Serdar Saraç"
UNVAN = "Serbest Muhasebeci Mali Müşavir"
DILLER = ("en/", "ar/", "fa/")
e = html.escape


def _liste_dosyasi():
    return os.environ.get("SNS_MI_LISTE", "").strip() or os.path.join(KAYNAK, "yayin.json")


def yayinda():
    """İzin listesindeki yazılar (seri sırasıyla): [(meta, govde), ...]. Liste yoksa veya boşsa []."""
    yol = _liste_dosyasi()
    if not os.path.exists(yol):
        return []
    liste = json.load(open(yol, encoding="utf-8")).get("yayinda", [])
    if len(liste) != len(set(liste)):
        raise SystemExit("Mali İncelemeler: izin listesinde yinelenen ad var")
    cikti = []
    for slug in liste:
        if not re.fullmatch(r"[a-z0-9-]+", slug):
            raise SystemExit("Mali İncelemeler: geçersiz ad: %r" % slug)
        dosya = os.path.join(KAYNAK, slug + ".html")
        if not os.path.exists(dosya):
            raise SystemExit("Mali İncelemeler: izin listesindeki yazının kaynağı yok: " + slug)
        metin = open(dosya, encoding="utf-8").read()
        m = re.match(r"<!--META (\{.*?\}) -->\n", metin, re.S)
        meta = json.loads(m.group(1))
        if meta["slug"] != slug:
            raise SystemExit("Mali İncelemeler: kaynak adı ile META uyuşmuyor: " + slug)
        govde = metin[m.end():].strip()
        if "<ins>" in govde or "<del>" in govde or "TASLAK" in govde:
            raise SystemExit("Mali İncelemeler: işaretli taslak yayımlanamaz: " + slug)
        _gorsel_kopyala(meta)
        if not os.path.exists(os.path.join(KOK, meta["gorsel"].lstrip("/"))):
            raise SystemExit("Mali İncelemeler: görsel yok: " + meta["gorsel"])
        cikti.append((meta, govde))
    return sorted(cikti, key=lambda x: x[0]["no"])


def _gorsel_kopyala(meta):
    """Mali Mütalaa 02 R01: görseli yayın klasörü dışında (kaynak/, sitede yayınlanmaz) duran yazının görseli yalnız yazı izin
    listesindeyse /tasarim/mi/ altına kopyalanır. Böylece listede olmayan yazının görseli yayın çıktısında bulunmaz."""
    k = meta.get("gorsel_kaynak")
    if not k:
        return
    import shutil
    kaynak, hedef = os.path.join(KOK, k), os.path.join(KOK, meta["gorsel"].lstrip("/"))
    if not os.path.exists(kaynak):
        raise SystemExit("Mali İncelemeler: görsel kaynağı yok: " + k)
    if not os.path.exists(hedef) or open(hedef, "rb").read() != open(kaynak, "rb").read():
        os.makedirs(os.path.dirname(hedef), exist_ok=True)
        shutil.copyfile(kaynak, hedef)


def yol(meta):
    return "%s%s/" % (ARSIV, meta["slug"])


# ---------------- kart ----------------
RENK = {"k": "#2B2F33", "g": "#A9AFAC", "y": "#1FA86D"}


def _ozet_svg(meta):
    """Kart için sayıları ve oranları koruyan sade özet (tam bilgi grafiği yazı sayfasında)."""
    satirlar, n = meta["ozet_gorsel"], len(meta["ozet_gorsel"])
    adim = 82 if n >= 4 else 123
    yuk = 330 if n <= 4 else 40 + (n - 1) * adim + 44
    s = ""
    for i, (ad, tutar, dilim) in enumerate(satirlar):
        y = 40 + i * adim
        son = i == n - 1
        s += ('<text x="24" y="%d" font-size="29" font-weight="600" fill="#121614">%s</text>'
              '<text x="576" y="%d" text-anchor="end" font-size="29" font-weight="700" fill="%s">%s</text>'
              % (y, e(ad), y, "#0E6B43" if son else "#121614", e(tutar)))
        for d in dilim:
            a, b, r = d[0], d[1], d[2]
            bosluk = d[3] if len(d) > 3 else 0
            s += '<rect x="%.1f" y="%d" width="%.1f" height="26" fill="%s"/>' % (24 + 552 * a, y + 13, 552 * (b - a) - bosluk, RENK[r])
    return '<svg viewBox="0 0 600 %d" role="img" aria-label="%s">%s</svg>' % (yuk, e(meta["ozet_gorsel_alt"]), s)


def _bolunmez(t):
    """Sayı ile birimi satır sonunda ayırmaz ("1 milyon", "250.000 TL"): yalnız boşluk türü değişir, metin aynı kalır."""
    return re.sub(r"(\d) (milyon|milyar|bin|TL)\b", "\\1\u00a0\\2", t)


def _kart(meta, baslik_etiketi="h3"):
    u = yol(meta)
    return ('<article class="mi-kart" data-mi="%s"><div class="mi-gorsel">%s</div><div class="mi-ic">'
            '<p class="mi-ust">Mali inceleme %s <span class="mi-kurgu-et">Kurgusal örnek</span></p>'
            '<%s class="mi-kb"><a href="%s">%s</a></%s><p>%s</p><p class="mi-ust"><span class="mi-etiket">%s</span></p>'
            '<p class="mi-git"><a href="%s" tabindex="-1" aria-hidden="true">İncele →</a></p></div></article>'
            % (meta["no"], _ozet_svg(meta), meta["no"], baslik_etiketi, u, _bolunmez(e(meta["kart_baslik"])), baslik_etiketi, e(meta["ozet"]), e(meta["konu"]), u))


def _kartlar(yazilar, baslik_etiketi="h3"):
    return '<div class="mi-kartlar mi-n%d">%s</div>' % (min(len(yazilar), 2), "".join(_kart(m, baslik_etiketi) for m, _ in yazilar))


def ana_bolum(yazilar):
    """Ana sayfa: Hesaplama Merkezi'nin hemen ardından, genel yazılardan önce; en fazla dört kart."""
    return ('<section id="mali-incelemeler" class="r5-b mi-bolum" aria-labelledby="mi-b"><header class="r5-bas"><h2 id="mi-b">%s</h2>'
            '<p>%s</p></header>%s<p class="r5-git r5-git-y"><a href="%s">Tüm mali mütalaalar →</a></p></section>\n'
            % (AD, ACIKLAMA, _kartlar(yazilar[:4]), ARSIV))


# ---------------- sayfalar ----------------
def _ld(veri):
    return '<script type="application/ld+json">%s</script>\n' % json.dumps(veri, ensure_ascii=False)


def _iz(ogeler):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a, "item": ALAN + u} for i, (a, u) in enumerate(ogeler)]}


def _icindekiler(govde):
    h2 = re.findall(r'<h2 class="yz-ara" id="([^"]+)">(.*?)</h2>', govde, re.S)
    if len(h2) < 3:
        return ""
    return ('<nav class="ss-icindekiler" aria-label="İçindekiler"><h2>İçindekiler</h2><ol>%s</ol></nav>'
            % "".join('<li><a href="#%s">%s</a></li>' % (i, b) for i, b in h2))


_TABLO = re.compile(r'<div class="yz-tablo" tabindex="0" role="region" aria-label="([^"]+)">')
# Premium R04-01 (bütün Mali Mütalaa yazıları; Mali Mütalaa 02'nin "tablo_duzeni" bayrağı birleşik adayda gereksiz): tablo yalnız gerçekten taşıyorsa açıklama görünür ve bölgeye aria-describedby ile bağlanır
# (ilk yükleme, yazı tipleri, yeniden boyutlanma ve ekran yönü değişiminde yeniden ölçülür; yazdırmada açıklama çıkmaz)
_TABLO_BETIK = """<script>(function(){var t=[].slice.call(document.querySelectorAll('.mi-yazi .yz-tablo[id]'));if(!t.length)return;
function d(){t.forEach(function(x){var n=document.getElementById(x.id+'-not');if(!n)return;var k=x.scrollWidth-x.clientWidth>1;if(n.hidden===k){n.hidden=!k}
 if(k)x.setAttribute('aria-describedby',n.id);else x.removeAttribute('aria-describedby')})}
d();if(document.fonts&&document.fonts.ready)document.fonts.ready.then(d);window.addEventListener('load',d);window.addEventListener('resize',d);window.addEventListener('orientationchange',d);
if(window.ResizeObserver){var r=new ResizeObserver(d);t.forEach(function(x){r.observe(x)})}})();</script>
"""


def _tablolar(govde):
    """Yazıdaki her .yz-tablo bölgesine kimlik ve (başlangıçta gizli) kaydırma açıklaması ekler; tablo içeriği değişmez."""
    n = [0]

    def f(m):
        n[0] += 1
        k = "yz-t%d" % n[0]
        return ('<p class="yz-kaydir-not" id="%s-not" hidden>%s</p><div class="yz-tablo" id="%s" tabindex="0" role="region" aria-label="%s">'
                % (k, KAYDIR_NOT, k, m.group(1)))
    return _TABLO.sub(f, govde), n[0]


def sayfalar(ortak):
    """Arşiv ve yazı sayfalarını yazar; [(hedef, yol, bayt), ...] döndürür. ortak: sayfala.py'deki şablon parçaları."""
    yazilar = yayinda()
    if not yazilar:
        return []
    bas_yap, govde_on, yz_ust, yz_alt, css, js = (ortak[k] for k in ("bas_yap", "govde_on", "yz_ust", "yz_alt", "css", "js"))
    betikler = "".join("<script>%s</script>\n" % x for x in js)
    uretilen = []

    def yaz(u, sayfa):
        hedef = u.strip("/") + "/index.html"
        os.makedirs(os.path.dirname(hedef), exist_ok=True)
        open(hedef, "w", encoding="utf-8").write(sayfa)
        uretilen.append((hedef, u, len(sayfa)))

    # arşiv
    ld = (_ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": AD, "description": ARSIV_ACIKLAMA, "url": ALAN + ARSIV,
               "inLanguage": "tr", "hasPart": [{"@type": "Article", "headline": m["baslik"], "url": ALAN + yol(m)} for m, _ in yazilar]})
          + _ld(_iz([("Ana sayfa", "/"), (AD, ARSIV)])))
    govde = (re.sub(r'<div class="sayfa"[^>]*>', '<div class="sayfa" id="mali-incelemeler-arsiv">', yz_ust, count=1)
             + '\n<article class="yz mi-arsiv"><p class="yz-yol"><a href="/">Ana sayfa</a> › %s</p><h1>%s</h1><p class="mi-alt-b">%s</p>' % (AD, AD, ALT)
             + '<p class="mi-giris">%s</p>%s' % (ARSIV_ACIKLAMA, _kartlar(yazilar, "h2"))
             + '<p class="mi-not">Yazılar genel bilgilendirme ve mesleki eğitim amacı taşır. Örnek hesaplar kurgusaldır.</p></article>\n' + yz_alt)
    yaz(ARSIV, bas_yap(ARSIV, AD + " · SNS Danışmanlık", ARSIV_ACIKLAMA, ld) + govde_on + "<style>%s</style>\n" % css + govde + "\n" + betikler + "</body>\n</html>\n")

    # yazılar
    for n, (m, govde_y) in enumerate(yazilar):
        u = yol(m)
        govde_y, tablo_sayisi = _tablolar(govde_y)
        gw, gh = m["gorsel_boyut"]
        ac = ('<p class="mi-sekil-ac"><a href="%s">Görseli tam boyutta aç <span>(WebP, %d × %d)</span></a></p>' % (m["gorsel"], gw, gh)
              if m.get("gorsel_ac") else "")
        sekil = '<figure class="mi-sekil"><img src="%s" width="%d" height="%d" alt="%s" decoding="async">%s</figure>' % (m["gorsel"], gw, gh, e(m["alt"]), ac)
        if "<!--GORSEL-->" in govde_y:
            # görsel metindeki yerinde (ör. 02: dört düzeltmenin toplamı paragrafının ardında)
            govde_y = govde_y.replace("<!--GORSEL-->", sekil, 1)
            sekil = ""
        ilk = govde_y.find('<h2 class="yz-ara"')
        giris, kalan = govde_y[:ilk], govde_y[ilk:]
        # önceki yazıya metin içinde zaten bağlantı varsa seri gezinmesi aynı bağlantıyı yinelemez
        onceki = ('<a href="%s">← Önceki: Mali inceleme %s</a>' % (yol(yazilar[n - 1][0]), yazilar[n - 1][0]["no"])
                  if n > 0 and 'href="%s"' % yol(yazilar[n - 1][0]) not in govde_y else "")
        sonraki = '<a href="%s">Sonraki: Mali inceleme %s →</a>' % (yol(yazilar[n + 1][0]), yazilar[n + 1][0]["no"]) if n + 1 < len(yazilar) else ""
        seri = '<nav class="mi-seri" aria-label="Seri gezinmesi">%s<a href="%s">%s%s arşivi</a>%s</nav>' % (onceki, ARSIV, "" if onceki else "← ", AD, sonraki)
        aciklama = m.get("aciklama", m["ozet"])
        ld = (_ld({"@context": "https://schema.org", "@type": "Article", "headline": m["baslik"], "description": aciklama, "inLanguage": "tr",
                   "mainEntityOfPage": ALAN + u, "image": ALAN + m["gorsel"], "isPartOf": {"@type": "CollectionPage", "name": AD, "url": ALAN + ARSIV},
                   "author": {"@type": "Person", "name": YAZAR, "jobTitle": UNVAN}})
              + _ld(_iz([("Ana sayfa", "/"), (AD, ARSIV), (m["baslik"], u)])))
        govde = (re.sub(r'<div class="sayfa"[^>]*>', '<div class="sayfa" id="mi-%s">' % m["slug"], yz_ust, count=1)
                 + '\n<article class="yz ss-ic-var mi-yazi"><p class="yz-yol"><a href="/">Ana sayfa</a> › <a href="%s">%s</a> › Mali inceleme %s</p>' % (ARSIV, AD, m["no"])
                 + '<p class="yz-ust">Mali inceleme %s · %s</p><h1>%s</h1><p class="yz-meta">%s, %s</p>\n' % (m["no"], e(m["konu"]), e(m["baslik"]), YAZAR, UNVAN)
                 + giris + sekil + _icindekiler(kalan) + kalan
                 + ('<p class="yz-dayanak"><b>Dayanak:</b> %s</p>' % e(m["dayanak"]) if m.get("dayanak") else "")
                 + '<aside class="mi-yazar" aria-label="Yazar"><b>%s</b><span>%s</span></aside>%s</article>\n' % (YAZAR, UNVAN, seri) + yz_alt)
        yaz(u, bas_yap(u, m["baslik"] + " · SNS Danışmanlık", aciklama, ld, (m["gorsel"], m["baslik"], tuple(m["gorsel_boyut"])), "article")
            + govde_on + "<style>%s</style>\n" % css + ('<style id="ss-mi-yazi">%s</style>\n' % _css("sns-mi-yazi.css") if tablo_sayisi else "")
            + govde + "\n" + betikler + (_TABLO_BETIK if tablo_sayisi else "") + "</body>\n</html>\n")
    return uretilen


# ---------------- her Türkçe sayfa (son katman) ----------------
_RH_BETIK = """<script>(function(){var rh=document.querySelector('header .rh-bant');if(!rh||!document.documentElement.classList.contains('mi-plus'))return;
/* "Rehberler" düğmesi yalnız 901–1239 px'te vardır; bu aralığın dışında bağlantılar düz durur (gizli düğme veya gizli odak kalmaz) */
var m=window.matchMedia('(min-width:901px) and (max-width:1239.98px)'),e=rh.querySelector('.rh-e'),b=null,l=null;
function kapat(odak){if(!b||!rh.classList.contains('mi-rh-acik'))return;rh.classList.remove('mi-rh-acik');b.setAttribute('aria-expanded','false');if(odak)b.focus()}
function kur(){if(b)return;l=document.createElement('span');l.className='mi-rh-liste';l.id='mi-rh-liste';
 Array.prototype.slice.call(rh.childNodes).forEach(function(n){if(n!==e)l.appendChild(n)});
 b=document.createElement('button');b.type='button';b.className='mi-rh-btn';b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','mi-rh-liste');
 b.innerHTML='Rehberler<svg viewBox="0 0 10 10" aria-hidden="true" focusable="false"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>';
 b.addEventListener('click',function(ev){ev.stopPropagation();var o=rh.classList.toggle('mi-rh-acik');b.setAttribute('aria-expanded',o?'true':'false')});
 l.addEventListener('focusout',function(ev){if(!rh.contains(ev.relatedTarget))kapat(false)});
 rh.appendChild(b);rh.appendChild(l)}
function boz(){if(!b)return;var f=l.contains(document.activeElement);rh.classList.remove('mi-rh-acik');while(l.firstChild)rh.insertBefore(l.firstChild,b);b.remove();l.remove();b=l=null;if(f&&document.activeElement)document.activeElement.blur()}
function uy(){m.matches?kur():boz()}
document.addEventListener('click',function(ev){if(!rh.contains(ev.target))kapat(false)});
document.addEventListener('keydown',function(ev){if(ev.key==='Escape')kapat(rh.contains(document.activeElement))});
window.addEventListener('scroll',function(){kapat(false)},{passive:true});
uy();m.addEventListener?m.addEventListener('change',uy):m.addListener(uy);
})();
(function(){var h=document.querySelector('header.r5-ust'),b=h&&h.querySelector('.menu-btn');if(!b)return;document.addEventListener('keydown',function(e){if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'&&!h.querySelector('.mm-item.acik')){b.click();b.focus()}},true)})();</script>
"""


def _css(ad="sns-mi.css"):
    css = open(os.path.join(KOK, "kaynak", "ui", ad), encoding="utf-8").read()
    return re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", css, flags=re.S))


def _gundem_bandi_yok(t):
    """Premium R04-02: Mali Mütalaa arşivi ve yazılarında üst menünün altındaki hareketli SNS Gündem bandı (nav.sg) yer almaz.
    Öğe bütünüyle çıkarılır (boşluk, odak noktası yok); bant betiği öğe yoksa zamanlayıcı kurmaz (if(sg)). Kur bandı, menüdeki
    Gündem bağlantısı, ana sayfadaki SNS Gündem bölümü ve diğer sayfalardaki duyuru bandı aynı kalır."""
    i = t.find('<nav class="sg"')
    if i < 0:
        return t
    j = t.find("</nav>", i) + len("</nav>")
    if "<nav" in t[i + 4:j]:
        raise SystemExit("Mali Mütalaa: SNS Gündem bandı beklenen biçimde değil")
    return t[:i] + t[j:]


def uygula(t, h, yazilar):
    """Liste doluysa Türkçe sayfalara Rehberler bağlantısı, stil ve düğme betiği; ana sayfaya kapak bağlantısı ve bölüm."""
    if not yazilar or h.startswith(DILLER) or 'class="rh-bant"' not in t or 'id="ss-mi"' in t:
        return t
    cur = ' aria-current="page"' if h.startswith("mali-incelemeler/") else ""
    if h.startswith("mali-incelemeler/"):
        t = _gundem_bandi_yok(t)
    r = '<a class="rh-3" href="/bulten/">Aylık bülten</a>'
    if r not in t:
        raise SystemExit("Mali İncelemeler: Rehberler satırı beklenen biçimde değil: " + h)
    if not ANA_MENU:
        t = t.replace(r, r + '<span class="rh-n" aria-hidden="true">·</span><a class="rh-4" href="%s"%s>Mali İncelemeler</a>' % (ARSIV, cur), 1)
    if h == "index.html":
        k = '<a href="/hesaplama-merkezi/">Hesaplama Merkezi</a></p>'
        if k not in t or '<section id="ulus-bolum"' not in t:
            raise SystemExit("Mali İncelemeler: ana sayfa kapak veya bölüm yeri bulunamadı")
        if not ANA_MENU:
            t = t.replace(k, '<a href="/hesaplama-merkezi/">Hesaplama Merkezi</a><a class="mi-kapak-b" href="%s">Mali İncelemeler</a></p>' % ARSIV, 1)
        t = t.replace('<section id="ulus-bolum"', ana_bolum(yazilar) + '<section id="ulus-bolum"', 1)
    t = re.sub(r'<html([^>]*?)class="([^"]*)"', lambda x: '<html%sclass="%s mi-plus"' % (x.group(1), x.group(2)), t, count=1)
    t = t.replace("</head>", '<style id="ss-mi">%s</style>\n</head>' % _css(), 1)
    return t.replace("</body>", _RH_BETIK + "</body>", 1)
