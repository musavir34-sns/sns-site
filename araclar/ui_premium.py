"""SNS Premium R02/R03 · Mali Mütalaa — ortak başlık ve Türkçe ana sayfa görsel katmanı (YEREL TASLAK; yayın izni yok)

Son katmandır: sayfala.py'de mali_incelemeler.uygula()'dan sonra çalışır. Kaynak metinler, adresler ve veriler değişmez;
yalnız görünür ad, yerleşim ve gezinme Premium R02 talimatına göre düzenlenir.

- Her sayfa (dört dil): html.pr ve <style id="ss-pr"> (kaynak/ui/sns-premium.css) — koyu ince kur bandı, yapışkan başlık
  (94 → 72 px; mobil 72 → 62 px), fareyle açılmayan kompakt paneller, mobil menü. Başlık ve menü kuralları için mobil menü
  eşiği 900 px'ten 1100 px'e taşınır (öncelikli iki giriş 901–1100 px'te tek satıra sığmıyor; talimat 6.4). İçerik kuralları aynı kalır.
- Türkçe sayfalar: ana menüde Hesaplama Merkezi'nin hemen soluna "Mali Mütalaa" (metin /mali-incelemeler/ bağlantısı,
  ayrı ok düğmesi kompakt paneli açar). Panel yalnız yayımlanmış yazılardan (kaynak/mali-incelemeler/yayin.json) üretilir.
- Türkçe ana sayfa: üç fotoğraflı kapak (tasarim/premium/), hizmet kartları, Hesaplama Merkezi dizini, Mali Mütalaa bölümü,
  infografik penceresi (kaynak/ui/sns-premium-ana.css). Diğer bölümler (önemli gelişme, gündem, atlas, yazılar, özgeçmiş,
  iletişim, künye) aynen kalır.
Değişmeyenler: menü hedefleri, hesaplama araçları ve formülleri, kur/duyuru verisi ve botları, iletişim bilgileri, yasal metinler,
adresler, canonical, meta ve yapılandırılmış veri, logo ve özgün ikonlar.
"""
import html, json, re
from pathlib import Path

import ui_a1plus
import ui_signature_r05 as R5
import mali_incelemeler as MI

e = html.escape
KOK = Path(__file__).resolve().parent.parent
DILLER = ("en/", "ar/", "fa/")
FOTO = "/tasarim/premium/"


def _css(ad):
    css = (KOK / "kaynak/ui" / ad).read_text(encoding="utf-8")
    return re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", css, flags=re.S))


def _bul(desen, s, n=1):
    m = re.search(desen, s, re.S)
    if not m:
        raise SystemExit("Premium R02: beklenen içerik bulunamadı: " + desen)
    return m.group(n)


def _bolum(t, kimlik):
    i = t.find('<section id="%s"' % kimlik)
    if i < 0:
        raise SystemExit("Premium R02: bölüm yok: " + kimlik)
    return i, ui_a1plus._kapanis(t, i, "section") + len("</section>")


# ---------------- simgeler (ince çizgi; R01 referansıyla aynı çizgi dili) ----------------
def _s(d, w=19, sw="1.7", sinif=""):
    return ('<svg%s width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linejoin="round" '
            'stroke-linecap="round" aria-hidden="true" focusable="false"><path d="%s"/></svg>' % (' class="%s"' % sinif if sinif else "", w, w, sw, d))


OK_SAG = _s("M3 12h17m-7-7 7 7-7 7")
OK_SOL = _s("M21 12H4m7-7-7 7 7 7")
DUR = _s("M9 5v14M15 5v14")
BASLAT = _s("M6 4l13 8-13 8z")
ARTI = _s("M5 12h14M12 5v14")
# Mali Mütalaa: özgün ince çizgili belge ve büyüteç (yerel; harici kaynak yok)
MUTALAA_IK = ('<svg class="mm-sim" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
              'stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M13.5 3H6.5A1.5 1.5 0 0 0 5 4.5v15A1.5 1.5 0 0 0 6.5 21h5"/>'
              '<path d="M13.5 3 18 7.5V10"/><path d="M13.5 3v4.5H18"/><path d="M8 11h5M8 14.5h3"/><circle cx="16.3" cy="16.3" r="3.3"/><path d="m18.7 18.7 2.3 2.3"/></svg>')
HIZMET_IK = {  # R01 referansındaki çizgisel hizmet simgeleri
    "muhasebe": "M5 3h15v18H5Q3 21 3 19V5Q3 3 5 3M3 17Q3 16 5 16H20M8 7h8M8 11h5",
    "vergi": "M5 22V2h14v20l-3-2-4 2-4-2zM9 15l6-8M9 8a1 1 0 1 0 .01 0M15 14a1 1 0 1 0 .01 0",
    "finans": "M3 21h18M5 17v-4h3v4M11 17V9h3v8M17 17V5h3v12M3 9l5-4 3 1 5-4",
    "dis": "M12 2a10 10 0 1 0 .01 0M12 2Q3 12 12 22Q21 12 12 2M2 12h20M4 6Q12 10 20 6M4 18Q12 14 20 18",
}


# ---------------- 1) mobil menü eşiği: yalnız başlık/menü kuralları 900 → 1100 px ----------------
MENU = re.compile(r"(?<![\w-])header(?!\.r5-bas)|\.mm-|menu-btn|\.rh-|rh-bant|mi-rh|\.dl-(?:ust|menu|mbtn|logo|dil|ilet|tr)\b|sns-wa|r5-ust|\.wa\b|\.atla\b")


def _kosul(k):
    k2 = re.sub(r"max-width:\s*900px", "max-width:1100px", k)
    k2 = re.sub(r"min-width:\s*901px", "min-width:1101px", k2)
    return k2


def _bloklar(css):
    i = 0
    while i < len(css):
        a = css.find("{", i)
        if a < 0:
            yield None, css[i:], None
            return
        d, k = 1, a + 1
        while k < len(css) and d:
            d += (css[k] == "{") - (css[k] == "}")
            k += 1
        yield css[i:a], css[a + 1:k - 1], css[i:k]
        i = k


def _esik(css):
    """@media (max-width:900px) / (min-width:901px …) bloklarını ikiye ayırır: başlık ve menü kuralları 1100/1101 px koşuluna geçer."""
    cikti = []
    for sec, govde, tum in _bloklar(css):
        if sec is None:
            cikti.append(govde)
            continue
        s = sec.strip()
        if s.startswith("@media") and re.search(r"max-width:\s*900px|min-width:\s*901px", s):
            menu, diger = [], []
            for s2, g2, t2 in _bloklar(govde):
                if s2 is None:
                    diger.append(g2)
                elif MENU.search(s2) and not s2.strip().startswith("@"):
                    menu.append(t2)
                else:
                    diger.append(t2)
            if "".join(diger).strip():
                cikti.append(sec + "{" + "".join(diger) + "}")
            if menu:
                cikti.append(_kosul(sec) + "{" + "".join(menu) + "}")
        elif s.startswith(("@media", "@supports")) and "{" in govde:
            cikti.append(sec + "{" + _esik(govde) + "}")
        else:
            cikti.append(tum)
    return "".join(cikti)


def _esik_sayfa(t):
    t = re.sub(r"(<style[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + _esik(m.group(2)) + m.group(3), t, flags=re.S)
    # mega menü betiği (perde ve kaydırmada kapanma) ve D Plus "Rehberler" düğmesi aynı eşiği kullanır
    t = t.replace("var masaustu=window.matchMedia('(min-width:901px)');", "var masaustu=window.matchMedia('(min-width:1101px)');")
    t = t.replace("if(window.innerWidth>900)document.body.classList.add('mm-acik');", "if(window.innerWidth>1100)document.body.classList.add('mm-acik');")
    t = t.replace("window.matchMedia('(min-width:901px) and (max-width:1239.98px)')", "window.matchMedia('(min-width:1101px) and (max-width:1239.98px)')")
    return t


# ---------------- 2) Mali Mütalaa: ana menüde öncelikli giriş ----------------
def _mm_menu(t, yazilar):
    hm = '<a class="mm-on" href="/pratik-bilgiler/"'
    if t.count(hm) != 1 or "var M={" not in t or " var IK={dis:" not in t:
        raise SystemExit("Premium R02: ana menü beklenen biçimde değil")
    t = t.replace(hm, '<a class="mm-on" href="%s">%s</a>\n' % (MI.ARSIV, MI.AD) + hm, 1)
    l = [[m.get("menu_baslik") or (m["baslik"].split("?")[0] + ("?" if "?" in m["baslik"] else "")), MI.yol(m)] for m, _ in yazilar] + [["Tüm mali mütalaalar →", MI.ARSIV]]
    veri = {"t": MI.AD, "y": 1, "c2": "mm-mut", "i": MUTALAA_IK, "alt": "HMK m. 293 · Mali uzman görüşü", "g": MI.AD, "a": MI.ALT,
            "h": MI.ARSIV, "tg": 0, "k": [{"b": "", "l": l}]}
    return t.replace(" var IK={dis:", " M[%s]=%s;\n var IK={dis:" % (json.dumps(MI.ARSIV), json.dumps(veri, ensure_ascii=False)), 1)


# ---------------- 3) Türkçe ana sayfa ----------------
KAPAK = [  # (üst etiket, başlık, açıklama, [(metin, adres, sınıf)], fotoğraf, odak)
    ("Serdar Saraç · SMMM", "Mali müşavirlik ve <br>finansal yönetim",
     "Muhasebe, vergi ve finansal raporlama süreçlerinde işletmelere mali danışmanlık.",
     [("Hizmetlerimiz", "/hizmetler/", "pr-cta"), ("Hesaplama Merkezi", "/hesaplama-merkezi/", "pr-ince pr-mob-yok")], "01-bogaz.webp"),
    ("Dış ticaret", "Uluslararası ticaret <br>ve mali danışmanlık",
     "İthalat, ihracat ve yurt dışı projelerinde maliyet, vergi ve nakit akışı planlaması.",
     [("Dış ticaret", "/hizmetler/#hz-dis-ticaret", "pr-cta"), ("İlgili araçlar", "/hesaplama-merkezi/#k-dis-ticaret", "pr-ince")], "02-liman.webp"),
    ("Mali Mütalaa · HMK 293", "Ticari uyuşmazlıkların <br>mali boyutu",
     "Muhasebe kayıtları, finansal veriler ve hesaplama yöntemleri üzerinden örnek mali incelemeler.",
     [("İncelemeleri keşfet", MI.ARSIV, "pr-cta"), ("Makaleyi oku", None, "pr-ince")], "03-mali-inceleme.webp"),
]


def _kapak(yazilar):
    makale = MI.yol(yazilar[0][0])
    fotolar, slaytlar, barlar = "", "", ""
    for n, (ust, bas, ack, eylem, foto) in enumerate(KAPAK):
        if n == 0:
            fotolar += '<img class="pr-shot on" src="%s%s" width="1254" height="414" alt="" fetchpriority="high" decoding="async">' % (FOTO, foto)
        else:
            fotolar += '<img class="pr-shot" data-src="%s%s" width="1254" height="414" alt="" decoding="async">' % (FOTO, foto)
        dug = "".join('<a class="%s" href="%s">%s %s</a>' % (sinif, u or makale, metin, OK_SAG) for metin, u, sinif in eylem)
        duz = re.sub(r"\s*<br>", " ", bas)
        slaytlar += ('<div class="pr-slayt%s" id="pr-s%d" role="group" aria-roledescription="slayt" aria-label="%d / 3: %s">'
                     '<p class="pr-ust">%s</p><h2 class="pr-baslik">%s</h2><p class="pr-ack">%s</p><p class="pr-eylem">%s</p></div>'
                     % (" on" if n == 0 else "", n + 1, n + 1, e(duz), ust, bas, ack, dug))
        barlar += ('<button type="button" class="pr-bar%s" aria-controls="pr-s%d" aria-label="%d. kapak: %s"%s></button>'
                   % (" on" if n == 0 else "", n + 1, n + 1, e(duz), ' aria-current="true"' if n == 0 else ""))
    return ('<section id="ust" class="pr-hero" data-s="1" aria-roledescription="slayt gösterisi" aria-label="Öne çıkanlar">'
            '<div class="pr-foto" aria-hidden="true">%s</div><div class="pr-perde" aria-hidden="true"></div>'
            '<div class="pr-hero-w"><div class="pr-ic"><h1 class="pr-h1">Serbest Muhasebeci Mali Müşavirlik Bürosu</h1>'
            '<div class="pr-slaytlar">%s</div></div>'
            '<div class="pr-kontrol" hidden><div class="pr-sira"><span class="pr-no" aria-hidden="true">01</span>%s<span class="pr-top" aria-hidden="true">03</span>'
            '<button type="button" class="pr-dur" aria-label="Kapak geçişlerini durdur" data-dur="Kapak geçişlerini durdur" data-bas="Kapak geçişlerini başlat">%s</button></div>'
            '<div class="pr-oklar"><button type="button" class="pr-onceki" aria-label="Önceki kapak">%s</button><button type="button" class="pr-sonraki" aria-label="Sonraki kapak">%s</button></div></div></div>'
            '<nav class="pr-cift" aria-label="Öne çıkan bağlantılar"><a class="pr-cift-mm" href="%s" aria-label="Mali Mütalaa · HMK 293 · Mali uzman görüşü">%s<span class="pr-cift-m"><b>Mali Mütalaa</b>'
            '<em class="pr-et">HMK 293</em><span class="pr-ayr" aria-hidden="true">·</span><small>Mali uzman görüşü</small></span>%s</a>'
            '<a class="pr-cift-hm" href="/hesaplama-merkezi/">%s<span class="pr-cift-m"><b>Hesaplama Merkezi</b><small>Vergi, finans ve dış ticaret araçları</small></span>%s</a></nav></section>'
            % (fotolar, slaytlar, barlar, DUR, OK_SOL, OK_SAG, MI.ARSIV, MUTALAA_IK.replace('class="mm-sim"', 'class="pr-cift-ik"'), OK_SAG,
               '<svg class="pr-cift-ik" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 20v-7h3.5v7M10.25 20V5h3.5v15M15.5 20v-10H19v10"/><path d="M3 20.5h18"/></svg>', OK_SAG))


HIZMET = [  # (kart başlığı, kısa açıklama, simge, [mevcut bölüm başlıkları], [(bağlantı, adres)])
    ("Muhasebe", "Defter, kayıt ve raporlama süreçleri.", "muhasebe", ["Müşavirlik", "Sektörler"],
     [("Muhasebe ve defter tutma", "/hizmetler/#hz-muhasebe"), ("Sektörler", "/medya-film-dizi/")]),
    ("Vergi", "Beyanname ve vergi uygulamaları.", "vergi", ["Vergi &amp; Denetim"],
     [("Vergi incelemesi ve uzlaşma", "/hizmetler/#hz-inceleme"), ("Denetim ve iç kontrol", "/hizmetler/#hz-denetim")]),
    ("Finansal yönetim", "Bütçe, nakit akışı ve maliyet analizi.", "finans", ["Finans Yönetimi"],
     [("Finansal raporlama, bütçe ve mali uzman görüşü", "/hizmetler/#hz-raporlama")]),
    ("Dış ticaret", "İthalat, ihracat ve yurt dışı projeleri.", "dis", ["Dış Ticaret", "Uluslararası"],
     [("Dış ticaret", "/hizmetler/#hz-dis-ticaret"), ("Uluslararası ticaret", "/uluslararasi-ticaret/")]),
]


def _hizmetler(t):
    i, j = _bolum(t, "hizmetler")
    s = t[i:j]
    ack = _bul(r'<h2 id="r5-hiz">Hizmetlerimiz</h2><p>(.*?)</p>', s)
    grup = dict(re.findall(r"<div><h3>(.*?)</h3>(<ul>.*?</ul>)</div>", s, re.S))
    git = _bul(r'(<p class="r5-git r5-git-y">.*?</p>)', s)
    kullanilan = [g for _, _, _, gs, _ in HIZMET for g in gs]
    if sorted(kullanilan) != sorted(grup):
        raise SystemExit("Premium R02: hizmet grupları değişmiş: %s" % sorted(grup))
    kart = detay = ""
    for n, (bas, kisa, ik, gs, bag) in enumerate(HIZMET):
        kart += ('<a class="pr-kart" href="%s" data-pr-d="pr-d%d">%s<span class="pr-arti">%s</span><strong>%s</strong><span class="pr-kisa">%s</span></a>'
                 % (bag[0][1], n + 1, _s(HIZMET_IK[ik], 43, "1.25", "pr-sanat"), ARTI, bas, kisa))
        detay += ('<div class="pr-detay" id="pr-d%d" hidden><h3>%s</h3><div class="pr-detay-g">%s</div><p class="pr-detay-git">%s</p></div>'
                  % (n + 1, bas, "".join('<div><h4>%s</h4>%s</div>' % (g, grup[g]) for g in gs),
                     "".join('<a href="%s">%s →</a>' % (u, a) for a, u in bag)))
    yeni = ('<section id="hizmetler" class="r5-b pr-hiz" aria-labelledby="r5-hiz"><header class="r5-bas"><h2 id="r5-hiz">Hizmetlerimiz</h2><p>%s</p></header>'
            '<div class="pr-kartlar">%s</div><div class="pr-detaylar">%s</div>%s</section>' % (ack, kart, detay, git))
    return t[:i] + yeni + t[j:]


def _hm(t):
    import ui_signature
    i, j = _bolum(t, "ss-hm")
    s = t[i:j]
    kat = ""
    for k, b, sp, em in ui_signature._kategoriler():
        kat += ('<a class="pr-kat-k" href="/hesaplama-merkezi/#%s" data-k="%s"><span class="pr-kat-ik">%s</span><span class="pr-kat-m"><b>%s</b><small>%s</small><em>%s</em></span>%s</a>'
                % (k, k, R5.ikon(R5.IK.KATEGORI.get(k, "pratik")), b, sp, em, OK_SAG))
    sik = _bul(r"(<details><summary>Sık kullanılanlar</summary>.*?</details>)", s)
    tum = _bul(r'(<a href="/hesaplama-merkezi/#tum-araclar" data-r5-tum>)Tüm araçlar</a>', s)
    yeni = ('<section id="ss-hm" class="pr-hm" aria-labelledby="ss-hm-b"><div class="pr-hm-w"><div class="pr-hm-bas"><div><h2 id="ss-hm-b">Hesaplama Merkezi</h2>'
            '<p class="pr-hm-alt">Vergi, finans ve dış ticaret araçları</p></div><div class="pr-hm-ara"><div data-ss-ara></div></div></div>'
            '<nav class="pr-kat" aria-label="Hesaplama kategorileri">%s</nav><div class="pr-hm-son"><p>%sTüm araçlar <span aria-hidden="true">→</span></a></p>%s</div></div></section>'
            % (kat, tum, sik))
    return t[:i] + yeni + t[j:]


def _mm_iki(yazilar):
    """Mali Mütalaa 02 R01: iki veya daha çok yayımlanmış yazıda bölüm aynı yerde kalır; başlık alanının altında yazı başına bir kart
    (01 ardından 02). 01'in görseli ve büyütme penceresi korunur; diğer yazıların küçük görseli yazıya gider (yinelenen sekme durağı yok)."""
    kart = ""
    for n, (m, _) in enumerate(yazilar[:4]):
        u = MI.yol(m)
        gw, gh = m["gorsel_boyut"]
        img = '<img src="%s" width="%d" height="%d" alt="" loading="lazy" decoding="async">' % (m["gorsel"], gw, gh)
        if n == 0:
            kucuk = ('<a class="pr-mm-kucuk" href="%s" data-pr-buyut aria-haspopup="dialog" aria-label="Görseli büyüt: Mali inceleme %s">%s'
                     '<span class="pr-mm-buyut">Görseli büyüt <span aria-hidden="true">⤢</span></span></a>' % (m["gorsel"], m["no"], img))
        else:
            kucuk = '<a class="pr-mm-kucuk" href="%s" tabindex="-1" aria-hidden="true">%s</a>' % (u, img)
        kart += ('<article class="pr-mm-kart">%s<div class="pr-mm-kart-m"><p class="pr-mm-et">Mali inceleme %s <span>Kurgusal örnek</span></p>'
                 '<h3><a href="%s">%s</a></h3><p>%s</p><p class="pr-mm-git"><a href="%s" tabindex="-1" aria-hidden="true">Makaleyi oku %s</a></p></div></article>'
                 % (kucuk, m["no"], u, MI._bolunmez(e(m["kart_baslik"])), MI._bolunmez(e(m["ozet"])), u, OK_SAG))
    return ('<section id="mali-incelemeler" class="r5-b pr-mm pr-mm-iki" aria-labelledby="mi-b"><div class="pr-mm-kutu"><div class="pr-mm-sol">'
            '<p class="pr-ust">HMK 293</p><h2 id="mi-b">%s</h2><p class="pr-mm-alt">%s</p><p class="pr-mm-ack">%s</p></div>'
            '<div class="pr-mm-kartlar">%s</div><p class="pr-eylem pr-mm-tum"><a class="pr-ince" href="%s">Tüm mali mütalaalar %s</a></p></div></section>\n'
            % (MI.AD, MI.ALT, MI.ACIKLAMA, kart, MI.ARSIV, OK_SAG))


def _mutalaa(t, yazilar):
    i, j = _bolum(t, "mali-incelemeler")
    m = yazilar[0][0]
    u = MI.yol(m)
    gw, gh = m["gorsel_boyut"]
    yeni = ('<section id="mali-incelemeler" class="r5-b pr-mm" aria-labelledby="mi-b"><div class="pr-mm-kutu"><div class="pr-mm-sol">'
            '<p class="pr-ust">HMK 293</p><h2 id="mi-b">%s</h2><p class="pr-mm-alt">%s</p><p class="pr-mm-ack">%s</p>'
            '<article class="pr-mm-yazi"><p class="pr-mm-et">Mali inceleme %s <span>Kurgusal örnek</span></p><h3><a href="%s">%s</a></h3><p>%s</p></article>'
            '<p class="pr-eylem"><a class="pr-cta" href="%s">Makaleyi oku %s</a><a class="pr-ince" href="%s">Tüm mali mütalaalar %s</a></p></div>'
            '<figure class="pr-mm-sag"><a class="pr-mm-gorsel" href="%s" data-pr-buyut aria-haspopup="dialog"><img src="%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">'
            '<span class="pr-mm-buyut">Görseli büyüt <span aria-hidden="true">⤢</span></span></a><figcaption>Kurgusal örnek · tek dönem, KDV hariç</figcaption></figure></div></section>\n'
            % (MI.AD, MI.ALT, MI.ACIKLAMA, m["no"], u, MI._bolunmez(e(m["kart_baslik"])), e(m["ozet"]), u, OK_SAG, MI.ARSIV, OK_SAG,
               m["gorsel"], m["gorsel"], gw, gh, e(m["alt"])))
    pencere = ('<dialog class="pr-pencere" id="pr-pencere" aria-labelledby="pr-pencere-b"><div class="pr-pencere-ust"><p id="pr-pencere-b">%s · kurgusal örnek hesap</p>'
               '<button type="button" class="pr-kapat" aria-label="Görseli kapat">%s</button></div><div class="pr-pencere-ic" tabindex="0">'
               '<img data-src="%s" width="%d" height="%d" alt="%s"></div></dialog>\n'
               % (e(m["kart_baslik"]), _s("M6 6l12 12M18 6 6 18"), m["gorsel"], gw, gh, e(m["alt"])))
    if len(yazilar) > 1:
        yeni = _mm_iki(yazilar)
    return t[:i] + yeni + t[j:], pencere


def _ana(t, yazilar):
    t = t[:_bolum(t, "ust")[0]] + _kapak(yazilar) + t[_bolum(t, "ust")[1]:]
    t = _hizmetler(t)
    t = _hm(t)
    t, pencere = _mutalaa(t, yazilar)
    betik = (KOK / "kaynak/ui/sns-premium.js").read_text(encoding="utf-8")
    t = t.replace("</body>", pencere + "<script>%s</script>\n</body>" % betik, 1)
    ilk = '<link rel="preload" as="image" href="%s01-bogaz.webp" type="image/webp" fetchpriority="high">\n' % FOTO
    ek = '<style id="ss-pr-mm2">%s</style>\n' % _css("sns-premium-mm2.css") if len(yazilar) > 1 else ""
    t = t.replace("</head>", ilk + '<style id="ss-pr-ana">%s</style>\n' % _css("sns-premium-ana.css") + ek + "</head>", 1)
    return re.sub(r'<html([^>]*?)class="([^"]*)"', lambda x: '<html%sclass="%s pr-ana"' % (x.group(1), x.group(2)), t, count=1)


# ---------------- her sayfa ----------------
def uygula(t, h, yazilar):
    if 'id="ss-pr"' in t or "</header>" not in t or 'class="r5-ust' not in t:
        return t
    tr = not h.startswith(DILLER)
    # dar ekranda unvan "SMMM" kısaltmasıyla tek satırda kalır (ekran okuyucu tam unvanı okur; metin ve logo küçülmez)
    t = re.sub(r"(<header[^>]*>\s*<a [^>]*>.*?<span[^>]*>)Serdar Saraç · Serbest Muhasebeci Mali Müşavir</span>",
               lambda m: m.group(1) + 'Serdar Saraç · <span class="pr-unvan">Serbest Muhasebeci Mali Müşavir</span><span class="pr-unvan-k" aria-hidden="true">SMMM</span></span>', t, count=1, flags=re.S)
    if tr and yazilar and "var M={" in t:
        t = _mm_menu(t, yazilar)
    if h == "index.html" and yazilar:
        t = _ana(t, yazilar)
    t = _esik_sayfa(t)
    t = re.sub(r'<html([^>]*?)class="([^"]*)"', lambda x: '<html%sclass="%s pr"' % (x.group(1), x.group(2)), t, count=1)
    return t.replace("</head>", '<style id="ss-pr">%s</style>\n</head>' % _css("sns-premium.css"), 1)
