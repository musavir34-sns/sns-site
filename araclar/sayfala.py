"""kaynak/tek-sayfa.html dosyasından her bölüm için ayrı adresli sayfalar üretir.

Çalıştırma (depo kök klasöründe):  python3 araclar/sayfala.py
Üretilenler: index.html, <bolum>/index.html, sitemap.xml, robots.txt
Siteyi düzenlerken yalnızca kaynak/tek-sayfa.html değiştirilir, sonra bu betik çalıştırılır.
"""
import html, json, os, re
import iletisim_wa  # SNS-ILETISIM-001: kurumsal WhatsApp bağlantıları ve sabit düğme

ALAN = "https://snsdanismanlik.com.tr"
# SNS-3568-R02 B015: makalelerde yazar ve yayıncı gerçek kişidir; büro adı yayıncı olarak kullanılmaz (Haksız Rekabet ve Reklam Yasağı Yön. m. 19)
YAZAR_KISI = {"@type": "Person", "name": "Serdar Saraç", "jobTitle": "Serbest Muhasebeci Mali Müşavir", "url": ALAN + "/hakkimizda/"}
KAYNAK = "kaynak/tek-sayfa.html"

SAYFALAR = {  # bölüm kimliği: (adres, başlık, açıklama)
    "ana": ("/", "SNS Danışmanlık · Serdar Saraç, SMMM · Serbest Muhasebeci Mali Müşavirlik Bürosu",
            "Serdar Saraç, Serbest Muhasebeci Mali Müşavir (İSMMMO sicil no 60446). Kağıthane / İstanbul. Muhasebe, vergi, bordro ve mali danışmanlık hizmetleri."),
    "hizmet-sayfa": ("/hizmetler/", "Hizmetler · SNS Danışmanlık",
            "Muhasebe ve defter tutma, vergi beyannameleri, bordro ve SGK, şirket işlemleri, vergi incelemesi ve uzlaşma, dış ticaret, finansal raporlama ve denetim."),
    "diger-sektorler": ("/diger-sektorler/", "Diğer faaliyet alanları · SNS Danışmanlık",
            "İnşaat ve taahhüt, e-ticaret, etkinlik ve organizasyon, yazılım, ses-ışık-LED ve holding yapılarında muhasebe ve vergi."),
    "sektorler": ("/medya-film-dizi/", "Medya, film ve dizi sektörü · SNS Danışmanlık",
            "Yapım şirketleri, stüdyolar ve sinema salonları için maliyet, proje bütçesi, Madde 18 istisnası ve vergi konuları."),
    "yat-tekne": ("/yat-tekne/", "Yat ve tekne işletmeleri · SNS Danışmanlık",
            "Tekne satın alma süreci, charter işletmesi, fizibilite çalışması ve vergi planlaması."),
    "uluslararasi": ("/uluslararasi-ticaret/", "Uluslararası ticaret ve yabancı sermayeli şirketler · SNS Danışmanlık",
            "İthalat-ihracat ve navlun planlaması, kârlılık analizi, yabancı sermayeli şirketlerin kuruluşu, muhasebesi ve ortaklara raporlama."),
    "gundem": ("/gundem/", "Gündem: TÜRMOB ve İSMMMO güncel mevzuat · SNS Danışmanlık",
            "TÜRMOB mevzuat sirkülerleri, İSMMMO duyuruları ve büro yazıları tek listede, günde üç kez güncellenir."),
    "yazilar-sayfa": ("/yazilar/", "Yazılar · SNS Danışmanlık",
            "Vergi, SGK, medya sektörü ve dış ticaret üzerine analizler: Madde 18 istisnası, prim günü, e-ticaret gümrük kuralları ve daha fazlası."),
    "pratik-sayfa": ("/pratik-bilgiler/", "Hesaplama araçları ve 2026 oranları · SNS Danışmanlık",
            "KDV, net-brüt maaş, kıdem ve ihbar tazminatı, gelir vergisi, gecikme zammı ve damga vergisi hesaplama; 2026 oranları, vergi takvimi ve dilekçe örnekleri."),
    "hakkimizda-sayfa": ("/hakkimizda/", "Serdar Saraç, SMMM · Hakkımızda · SNS Danışmanlık",
            "Serdar Saraç'ın özgeçmişi, görev aldığı kurumlar, eğitim ve deneyim alanları. İstanbul SMMM Odası sicil no 60446."),
    "iletisim-sayfa": ("/iletisim/", "İletişim · SNS Danışmanlık",
            "Adres, telefon, e-posta ve WhatsApp bilgileri. Hamidiye Mah., Girne Cad. Çelik Özer İş Merkezi No: 49/1 İç Kapı No: 2, 34408 Kağıthane / İstanbul."),
    "yasal-sayfa": ("/kvkk-ve-cerezler/", "KVKK Aydınlatma Metni ve Çerez Politikası · SNS Danışmanlık",
            "Kişisel verilerin işlenmesine ilişkin aydınlatma metni ve çerez politikası."),
}

s = open(KAYNAK, encoding="utf-8").read()


def div_sonu(bas):
    d = 0
    for m in re.finditer(r"<(/?)div\b", s[bas:]):
        d += -1 if m.group(1) else 1
        if d == 0:
            return s.find(">", bas + m.end()) + 1
    raise ValueError("div kapanmadı")


baslar = [m.start() for m in re.finditer(r'<div class="sayfa"', s)]
bolumler = {}
for b in baslar:
    pid = re.search(r'id="([^"]+)"', s[b:b + 120]).group(1)
    bolumler[pid] = (b, div_sonu(b))
assert set(bolumler) == set(SAYFALAR), set(bolumler) ^ set(SAYFALAR)

ilk = min(v[0] for v in bolumler.values()); son = max(v[1] for v in bolumler.values())
govde_on = s[s.find("<body>") + len("<body>"):ilk]          # yazı tipi bağlantıları + stil
_k = govde_on.find("<style>")
FONT_BAS = govde_on[:_k].strip() + "\n"                       # yazı tipi bağlantıları <head> içine taşınır
govde_on = govde_on[_k:]
arka = s[son:s.rfind("</body>")]                            # ortak betikler
betikler = re.findall(r"<script>(.*?)</script>", arka, re.S)
assert len(betikler) == 5, len(betikler)
hesap_js, yonlendirme_js, canli_js, menu_js, gundem_js = betikler

# hangi kimlik hangi sayfada
kimlik_sayfa = {}
for pid, (a, b) in bolumler.items():
    for m in re.finditer(r'\sid="([^"]+)"', s[a:b]):
        kimlik_sayfa.setdefault(m.group(1), pid)


def adres(hedef):
    """'#x' biçimindeki eski bağlantının yeni adresi."""
    if hedef in SAYFALAR:
        return SAYFALAR[hedef][0]
    pid = kimlik_sayfa.get(hedef)
    if pid is None:
        return None
    return SAYFALAR[pid][0] + "#" + hedef


def baglanti_cevir(html, bu_sayfa):
    def f(m):
        hedef = m.group(1)
        yeni = adres(hedef)
        if yeni is None:
            return m.group(0)
        if bu_sayfa is not None and yeni.startswith(SAYFALAR[bu_sayfa][0] + "#") and kimlik_sayfa.get(hedef) == bu_sayfa:
            yeni = "#" + hedef  # aynı sayfadaki bölüme kaydırma
        return 'href="%s"' % yeni
    return re.sub(r'href="#([A-Za-z0-9_-]+)"', f, html)


# menü betiğindeki '#...' adreslerini çevir
menu_js = re.sub(r"'#([A-Za-z0-9_-]+)'", lambda m: "'%s'" % (adres(m.group(1)) or "#" + m.group(1)), menu_js)

# gündem betiği: yazı listesini sabit veriye çevir
a, b = bolumler["yazilar-sayfa"]
ol = re.search(r"<ol\b.*?</ol>", s[a:b], re.S).group(0)
yazilar = []
for href, ic in re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', ol, re.S):
    sp = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<span[^>]*>(.*?)</span>", ic, re.S)]
    yazilar.append({"tur": "yazi", "konu": sp[0] if sp else "", "baslik": sp[1] if len(sp) > 1 else "",
                    "url": adres(href[1:]) if href.startswith("#") else href})
# SNS-UI-011 · Önemli Gelişmeler: META'sında "onemli" olan yazılar gündemde ayrı türle (büro haberi) listelenir
import glob, datetime as _dt
ONEMLI = {}
for _d in glob.glob("kaynak/yazilar/*.html"):
    _m = json.loads(re.match(r"<!--META (\{.*?\}) -->\n", open(_d, encoding="utf-8").read(), re.S).group(1))
    if _m.get("onemli"):
        ONEMLI[_m["slug"]] = _m
for _y in yazilar:
    _sl = _y["url"].strip("/").split("/")[-1]
    if _sl in ONEMLI:
        _y.update(tur="onemli", konu=ONEMLI[_sl]["onemli"]["kategori"], tarih=ONEMLI[_sl]["onemli"]["yayin"])
eski = re.search(r"var ol=document\.querySelector\('#yazilar-sayfa ol'\);\n if\(ol\).*?\n", gundem_js).group(0)
gundem_js = gundem_js.replace(eski, "yazilar=" + json.dumps(yazilar, ensure_ascii=False) + ";\n")
gundem_js = gundem_js.replace("fetch('duyurular.json'", "fetch('/duyurular.json'")
canli_js = canli_js.replace("fetch('kurlar.json'", "fetch('/kurlar.json'")

# sayfa değiştirme yerine yalnız menü düğmesi
yeni_yonlendirme = yonlendirme_js[:yonlendirme_js.find("  function show(){")] + "})();\n"
yeni_yonlendirme = re.sub(r"  var pages=\[[^\]]*\];\n", "", yeni_yonlendirme)
assert "function show" not in yeni_yonlendirme and "insertBefore(b,nav)" in yeni_yonlendirme

# eski #bölüm bağlantılarıyla gelenleri yeni adrese gönder (yalnız ana sayfada)
eski_harita = {pid: v[0] for pid, v in SAYFALAR.items() if pid != "ana"}
for k, pid in kimlik_sayfa.items():
    if pid != "ana" and k not in eski_harita:
        eski_harita[k] = SAYFALAR[pid][0] + "#" + k
ESKI_YAZI = {"madde-18": "madde-18-mi-sirket-mi-2026", "prim-gunu": "emeklilik-prim-gunu-mu-kazanc-mi",
             "sinema-salon": "sinema-salon-isletmeciligi", "e-ticaret-gumruk": "e-ticaret-yeni-gumruk-kurallari",
             "kamera-arkasi": "kamera-arkasindaki-gizli-kahraman", "kooperatif-denetim": "kooperatif-dis-denetci-zorunlulugu",
             "dizi-ihracat": "turk-dizi-sektorunun-finansal-analizi"}
for k, v in ESKI_YAZI.items():
    eski_harita[k] = "/yazilar/%s/" % v
yazi_yonlendir_js = "(function(){var m=%s;var h=location.hash.slice(1);if(h&&m[h])location.replace('/yazilar/'+m[h]+'/');})();" % json.dumps(ESKI_YAZI, separators=(",", ":"))
eski_js = "(function(){var m=%s;var h=location.hash.slice(1);if(h&&m[h])location.replace(m[h]);})();" % json.dumps(eski_harita, ensure_ascii=False, separators=(",", ":"))

ikonlar = ('<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">\n'
           '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<meta name="theme-color" content="#2B2F33">\n')


def esc(t):
    return t.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def bas_yap(yol, baslik, aciklama, ek="", gorsel_ozel=None, tur="website"):
    gw, gh = 1200, 630
    if gorsel_ozel:
        # isteğe bağlı üçüncü öğe: görselin gerçek ölçüsü (genişlik, yükseklik) — Mali Mütalaa yazıları 1080 × 1350 kullanır
        gorsel, galt = gorsel_ozel[:2]
        if len(gorsel_ozel) > 2:
            gw, gh = gorsel_ozel[2]
    elif yol.startswith("/hesaplama-merkezi/"):
        gorsel, galt = "/og-hesaplama.png", "SNS İş Dünyası Hesaplama Merkezi"
    else:
        gorsel, galt = "/og-sns.png", "SNS Danışmanlık · Serdar Saraç, SMMM"
    ek = ('<meta property="og:site_name" content="SNS Danışmanlık">\n<meta property="og:image" content="%s%s">\n'
          '<meta property="og:image:width" content="%d">\n<meta property="og:image:height" content="%d">\n'
          '<meta property="og:image:alt" content="%s">\n<meta name="twitter:card" content="summary_large_image">\n' % (ALAN, gorsel, gw, gh, esc(galt))) + ek
    ek = FONT_BAS + ek
    return ('<!doctype html>\n<html lang="tr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n%s<link rel="canonical" href="%s%s">\n'
            '<meta property="og:type" content="%s">\n<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
            '<meta property="og:url" content="%s%s">\n<meta property="og:locale" content="tr_TR">\n%s</head>\n<body>\n'
            % (esc(baslik), esc(aciklama), ikonlar, ALAN, yol, tur, esc(baslik), esc(aciklama), ALAN, yol, ek))


# Yapılandırılmış veri (schema.org): arama motorları ve yapay zekâ aramaları büroyu doğru tanısın.
# Bilgiler vergi levhası, faaliyet belgesi ve Google İşletme Profili ile aynı tutulmalı.
ISLETME_LD = {
    "@context": "https://schema.org", "@type": "AccountingService", "@id": ALAN + "/#buro",
    "name": "Serdar Saraç Serbest Muhasebeci Mali Müşavir Bürosu", "alternateName": "SNS Danışmanlık",
    "url": ALAN + "/", "logo": ALAN + "/og-sns.png", "image": ALAN + "/og-sns.png",
    "email": "info@snsdanismanlik.com.tr",
    # SNS-ILETISIM-002 (19.12.2026): tek kurumsal hat 0538 515 44 54 (telefon + WhatsApp); 0212 444 88 87 kaldırıldı
    "telephone": "+90 538 515 44 54",
    "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": "+90 538 515 44 54", "url": iletisim_wa.TEMEL, "availableLanguage": ["tr", "en", "ar", "fa"]},
    "address": {"@type": "PostalAddress", "streetAddress": "Hamidiye Mah. Girne Cad. Çelik Özer İş Merkezi No: 49/1 İç Kapı No: 2",
                "addressLocality": "Kağıthane", "addressRegion": "İstanbul", "postalCode": "34408", "addressCountry": "TR"},
    "geo": {"@type": "GeoCoordinates", "latitude": 41.092933, "longitude": 28.975068},
    "areaServed": "TR", "knowsLanguage": ["tr", "en"],
    "sameAs": ["https://share.google/wuSox0PQlExN3fpbv", "https://www.instagram.com/serdar.sarac2026/", "https://www.facebook.com/serdarsaracsmmm"],  # Google İşletme Profili
    "knowsAbout": ["Muhasebe ve defter tutma", "Vergi danışmanlığı", "Dış ticaret ve ihracat vergilendirmesi", "Akreditif ve ihracat bedelinin tahsili",
                   "KDV iadesi", "Libya, Katar, Irak, Mısır ve İran ile ticaret", "Yabancı sermayeli şirketler", "Şirket işlemleri ve genel kurul (TTK)"],
    # Büro sahibinin kimliği ve uzmanlık alanları (yapay zekâ aramalarının kişiyi uzmanlıkla eşleştirmesi için)
    "founder": {"@type": "Person", "@id": ALAN + "/#serdar-sarac", "name": "Serdar Saraç", "jobTitle": "Serbest Muhasebeci Mali Müşavir",
                "url": ALAN + "/hakkimizda/", "sameAs": ["https://www.linkedin.com/in/serdar-sara%C3%A7-3660466a/", "https://x.com/SerdarSaracSMMM"],
                "alumniOf": {"@type": "CollegeOrUniversity", "name": "Anadolu Üniversitesi"},
                "memberOf": {"@type": "Organization", "name": "İstanbul Serbest Muhasebeci Mali Müşavirler Odası", "alternateName": "İSMMMO"},
                "hasCredential": [
                    {"@type": "EducationalOccupationalCredential", "credentialCategory": "Meslek ruhsatı", "name": "Serbest Muhasebeci Mali Müşavir",
                     "recognizedBy": {"@type": "Organization", "name": "TÜRMOB"}},
                    {"@type": "EducationalOccupationalCredential", "credentialCategory": "Sertifika", "name": "Kooperatif Dış Denetçisi",
                     "recognizedBy": {"@type": "Organization", "name": "TÜRMOB"}}],
                "knowsLanguage": ["tr", "en"],
                "knowsAbout": ["Dış ticaret", "İhracat ve ithalat vergilendirmesi", "Akreditif", "Libya'ya ihracat", "Yabancı sermayeli şirketler",
                               "Türk Ticaret Kanunu şirket işlemleri", "Kooperatif dış denetimi", "Medya ve film sektöründe finansal yönetim",
                               "Finansal raporlama ve bütçe", "Enflasyon muhasebesi"]},
}
ISLETME_LD_HTML = '<script type="application/ld+json">%s</script>\n' % json.dumps(ISLETME_LD, ensure_ascii=False)

uretilen = []
for pid, (yol, baslik, aciklama) in SAYFALAR.items():
    a, b = bolumler[pid]
    govde = s[a:b]
    govde = re.sub(r'<div class="sayfa"[^>]*>', '<div class="sayfa" id="%s">' % pid, govde, count=1)
    govde = baglanti_cevir(govde, pid)
    govde = govde.replace('href="#ana"', 'href="/"')
    bas = bas_yap(yol, baslik, aciklama, ("<script>%s</script>\n" % eski_js) if pid == "ana" else ("<script>%s</script>\n" % yazi_yonlendir_js) if pid == "yazilar-sayfa" else "")
    if pid in ("ana", "iletisim-sayfa", "hakkimizda-sayfa"):
        bas = bas.replace("</head>", ISLETME_LD_HTML + "</head>", 1)
    if pid == "ana":  # Bing Webmaster Tools site doğrulaması (kaldırılmamalı)
        bas = bas.replace("</head>", '<meta name="msvalidate.01" content="5EC5BDE2B80F13EED4DE461AB37B3F4F">\n</head>', 1)
    js = [yeni_yonlendirme, canli_js, menu_js, gundem_js]
    if pid == "pratik-sayfa":
        js.insert(0, hesap_js)
    sayfa = bas + govde_on + govde + "\n" + "".join("<script>%s</script>\n" % x for x in js) + "</body>\n</html>\n"
    hedef = "index.html" if yol == "/" else yol.strip("/") + "/index.html"
    os.makedirs(os.path.dirname(hedef) or ".", exist_ok=True)
    open(hedef, "w", encoding="utf-8").write(sayfa)
    uretilen.append((hedef, yol, len(sayfa)))

# --- Hesaplama Merkezi sayfaları (kaynak/hesap/*.html) ---
import glob
a, b = bolumler["hizmet-sayfa"]
iskelet = baglanti_cevir(s[a:b], None).replace('href="#ana"', 'href="/"')
iskelet = iskelet.replace(" border-bottom: 1px solid #1FA86D; padding-bottom: 3px", "")
ust = iskelet[:iskelet.find("</header>") + len("</header>")]
k = iskelet.find("Büro sahibi"); alt = iskelet[iskelet.rfind("<section", 0, k):]
ortak_css = open("kaynak/hesap/_ortak.css", encoding="utf-8").read()
ortak_js = open("kaynak/hesap/_ortak.js", encoding="utf-8").read()
ek_adresler = []
PDF_BASLIK = ('<div class="pdf-baslik"><svg aria-hidden="true" height="34" viewBox="8 10 80 76" width="36"><rect fill="#1FA86D" height="10" width="80" x="8" y="10"></rect>'
              '<rect fill="#1FA86D" height="38" width="10" x="8" y="10"></rect><rect fill="#2B2F33" height="10" width="80" x="8" y="43"></rect>'
              '<rect fill="#1FA86D" height="38" width="10" x="78" y="48"></rect><rect fill="#1FA86D" height="10" width="80" x="8" y="76"></rect></svg>'
              '<div><b>SNS Danışmanlık</b> · Serdar Saraç, SMMM<br>snsdanismanlik.com.tr · Hesaplama tarihi: <span class="pdf-tarih"></span></div></div>')
PDF_ALT = ('<div class="pdf-alt">Bu belge snsdanismanlik.com.tr Hesaplama Merkezi ile oluşturulmuştur. Tahmini hesaptır; resmî kayıt ve beyanlarda ilgili belgeler esastır. '
           'SNS Danışmanlık · Serdar Saraç, Serbest Muhasebeci Mali Müşavir · İSMMMO sicil no 60446</div>')
# PWA: Hesaplama Merkezi telefona uygulama olarak kurulabilir (kapsam yalnızca /hesaplama-merkezi/)
HM_PWA_HEAD = ('<link rel="manifest" href="/hesaplama-merkezi/manifest.webmanifest">\n'
               '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n'
               '<meta name="apple-mobile-web-app-title" content="SNS Hesap">\n<meta name="apple-mobile-web-app-status-bar-style" content="black">\n')
HM_KUR = r"""<style>
.kur-bant{position:fixed;left:12px;right:12px;bottom:12px;z-index:60;display:flex;align-items:center;gap:12px;padding:12px 12px 12px 14px;background:#fff;border:1px solid #E1E4DE;border-radius:16px;box-shadow:0 10px 30px rgba(43,47,51,.18);font-family:Manrope,sans-serif;max-width:560px;margin:0 auto}
.kur-bant[hidden],.kur-pen[hidden]{display:none}
.kur-bant img{width:40px;height:40px;border-radius:10px;flex:none}
.kur-bant p{margin:0;flex:1;font-size:14px;line-height:1.35;color:#2B2F33}.kur-bant p small{display:block;color:#666C72;font-size:12.5px}
.kur-bant .kur-ac{flex:none;border:0;background:#3DDC97;color:#14281E;font:600 14px Manrope,sans-serif;padding:10px 16px;border-radius:999px;cursor:pointer}
.kur-bant .kur-x{flex:none;border:0;background:none;color:#8A9096;font-size:22px;line-height:1;padding:4px 6px;cursor:pointer}
.kur-pen{position:fixed;inset:0;z-index:70;background:rgba(20,24,28,.55);display:flex;align-items:flex-end;justify-content:center}
.kur-kutu{background:#fff;width:100%;max-width:560px;border-radius:20px 20px 0 0;padding:22px 22px 28px;font-family:Manrope,sans-serif;color:#2B2F33}
.kur-kutu h2{margin:0 0 4px;font:500 22px/1.3 Fraunces,serif}.kur-kutu>p{margin:0 0 16px;font-size:14px;color:#5F656B}
.kur-kutu ol{list-style:none;margin:0;padding:0}.kur-kutu li{display:flex;align-items:center;gap:14px;padding:12px 0;border-top:1px solid #EEF0EC;font-size:16px;line-height:1.4}
.kur-kutu li b.n{flex:none;width:28px;height:28px;border-radius:50%;background:#2B2F33;color:#fff;display:flex;align-items:center;justify-content:center;font-size:14px}
.kur-kutu svg{flex:none;width:26px;height:26px;color:#0A84FF}
.kur-kutu .kur-tamam{margin-top:16px;width:100%;border:0;background:#2B2F33;color:#fff;font:600 15px Manrope,sans-serif;padding:14px;border-radius:12px;cursor:pointer}
.kur-dis{display:block;margin-top:16px;text-align:center;background:#3DDC97;color:#14281E;font:600 15px Manrope,sans-serif;padding:14px;border-radius:12px;text-decoration:none}.kur-dis[hidden],.kur-kopya[hidden]{display:none}
.kur-kopya{margin-top:10px;width:100%;border:1px solid #2B2F33;background:#fff;color:#2B2F33;font:600 15px Manrope,sans-serif;padding:13px;border-radius:12px;cursor:pointer}
.kur-ok{position:fixed;bottom:4px;left:50%;transform:translateX(-50%);z-index:71;color:#fff;font-size:30px;line-height:1}
@media print{.kur-bant,.kur-pen{display:none!important}}
</style>
<div class="kur-bant" id="kur-bant" role="region" aria-label="Uygulama olarak ekle" hidden><img src="/icon-192.png" alt=""><p><b>SNS Hesap</b><small>Hesaplama Merkezi'ni ana ekranınıza ekleyin; internetsiz de çalışır.</small></p><button type="button" class="kur-ac" id="kur-ac">Ekle</button><button type="button" class="kur-x" id="kur-x" aria-label="Kapat">×</button></div>
<div class="kur-pen" id="kur-pen" hidden role="dialog" aria-modal="true" aria-labelledby="kur-b"><div class="kur-kutu"><h2 id="kur-b">Ana ekrana ekleyin</h2><p id="kur-not">Üç adımda telefonunuza uygulama olarak eklenir.</p><ol>
<li><b class="n">1</b><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 15V3M8 7l4-4 4 4"/><path d="M6 10H5a1 1 0 0 0-1 1v9a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-9a1 1 0 0 0-1-1h-1"/></svg><span id="kur-a1">Ekranın altındaki <b>Paylaş</b> simgesine dokunun.</span></li>
<li><b class="n">2</b><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M12 8v8M8 12h8"/></svg><span>Listeyi kaydırıp <b>Ana Ekrana Ekle</b>'yi seçin.</span></li>
<li><b class="n">3</b><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg><span>Sağ üstteki <b>Ekle</b>'ye dokunun. Ana ekranda <b>SNS Hesap</b> simgesi belirir.</span></li>
</ol><a class="kur-dis" id="kur-dis" hidden href="#">Safari'de aç</a><button type="button" class="kur-kopya" id="kur-kopya" hidden>Bağlantıyı kopyala</button><button type="button" class="kur-tamam" id="kur-tamam">Anladım</button></div></div>
<script>(function(){var B=document.getElementById('kur-bant'),P=document.getElementById('kur-pen'),ev=null,ua=navigator.userAgent;
var kurulu=matchMedia('(display-mode: standalone)').matches||navigator.standalone;if(kurulu)return;
var ios=/iphone|ipad|ipod/i.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),mobil=ios||/android/i.test(ua)||matchMedia('(max-width:820px)').matches;
var uygulamaIci=/FBAN|FBAV|FB_IAB|FBIOS|Instagram|WhatsApp|LinkedInApp|Twitter|TikTok|musical_ly|Bytedance|Snapchat|Pinterest|Telegram|GSA\/|Line\//i.test(ua),adr=location.origin+location.pathname+'?kur=1';
function kapali(){try{return +localStorage.getItem('kur-kapat')>Date.now()}catch(e){return false}}
function goster(){if(!kapali())B.hidden=false}
function ac(){if(ev){ev.prompt();ev.userChoice.then(function(){ev=null;B.hidden=true});return}
 var L=document.querySelectorAll('#kur-pen li span');
 if(uygulamaIci){document.getElementById('kur-b').textContent=ios?'Önce Safari\'de açın':'Önce Chrome\'da açın';
  document.getElementById('kur-not').innerHTML='Şu an bir uygulamanın (LinkedIn, Instagram, WhatsApp vb.) kendi tarayıcısındasınız. Buradaki <b>Paylaş</b> düğmesi o uygulamanın paylaşım menüsünü açar; ana ekrana ekleme yalnızca '+(ios?'<b>Safari</b>':'<b>Chrome</b>')+'\'de yapılabilir.';
  L[0].innerHTML=ios?'Aşağıdaki <b>Safari\'de aç</b> düğmesine dokunun. Açılmazsa sağ üstteki <b>⋯</b> menüsünden <b>Safari\'de aç</b> / <b>Tarayıcıda aç</b>\'ı seçin.':'Aşağıdaki <b>Chrome\'da aç</b> düğmesine dokunun ya da sağ üstteki <b>⋮</b> menüsünden <b>Tarayıcıda aç</b>\'ı seçin.';
  L[1].innerHTML=ios?'Safari\'de alttaki <b>Paylaş</b> simgesine dokunun, listeyi kaydırıp <b>Ana Ekrana Ekle</b>\'yi seçin.':'Chrome\'da <b>⋮</b> menüsünden <b>Ana ekrana ekle</b> veya <b>Uygulamayı yükle</b>\'yi seçin.';
  L[2].innerHTML='Ana ekranda <b>SNS Hesap</b> simgesi belirir; araçlar internet olmadan da açılır.';
  var d=document.getElementById('kur-dis');d.hidden=false;
  d.href=ios?'x-safari-'+adr:'intent://'+location.host+location.pathname+'?kur=1#Intent;scheme=https;package=com.android.chrome;S.browser_fallback_url='+encodeURIComponent(adr)+';end';
  d.textContent=ios?'Safari\'de aç':'Chrome\'da aç';document.getElementById('kur-kopya').hidden=false}
 else if(!ios)L[0].innerHTML='Tarayıcı menüsünü (<b>⋮</b>) açın.',L[1].innerHTML='<b>Ana ekrana ekle</b> veya <b>Uygulamayı yükle</b>\'yi seçin.';
 else if(/CriOS|EdgiOS|FxiOS/.test(ua))L[0].innerHTML='Adres çubuğundaki <b>Paylaş</b> simgesine dokunun.';
 P.hidden=false;document.getElementById('kur-tamam').focus()}
document.getElementById('kur-kopya').addEventListener('click',function(){var b=this,t=function(){b.textContent='Bağlantı kopyalandı, Safari\'ye yapıştırın'};
 if(navigator.clipboard)navigator.clipboard.writeText(adr).then(t,function(){prompt('Bağlantıyı kopyalayın:',adr)});else prompt('Bağlantıyı kopyalayın:',adr)});
function kapat(){P.hidden=true}
document.getElementById('kur-ac').addEventListener('click',ac);
document.getElementById('kur-tamam').addEventListener('click',kapat);P.addEventListener('click',function(e){if(e.target===P)kapat()});
document.addEventListener('keydown',function(e){if(e.key==='Escape')kapat()});
document.getElementById('kur-x').addEventListener('click',function(){B.hidden=true;try{localStorage.setItem('kur-kapat',Date.now()+30*864e5)}catch(e){}});
addEventListener('beforeinstallprompt',function(e){e.preventDefault();ev=e;goster()});
addEventListener('appinstalled',function(){B.hidden=true;P.hidden=true});
if(mobil)goster();
if(/[?&]kur=1/.test(location.search)){B.hidden=false;ac()}})();</script>
"""
# --- Arama motorları için: araç sayfalarında yapılandırılmış veri, güncelleme tarihi ve ilgili araçlar ---
import subprocess, datetime
def _git_tarih(yol):
    try:
        s = subprocess.run(["git", "log", "-1", "--format=%cs", "--", yol], capture_output=True, text=True).stdout.strip()
        return s or datetime.date.today().isoformat()
    except Exception:
        return datetime.date.today().isoformat()
_hub = open("kaynak/hesap/index.html", encoding="utf-8").read()
HM_KAT = {}    # kategori kimliği -> (ad, [(href, başlık), ...])
HM_ARAC = {}   # href -> (başlık, [kategori kimlikleri])
HM_ACIK = {}   # href -> katalog kartındaki kısa açıklama
for _m in re.finditer(r'<section class="hk-bolum" id="(k-[a-z-]+)".*?<h2 id="[^"]+">(.*?)</h2>(.*?)</section>', _hub, re.S):
    _kid, _kad, _ic = _m.group(1), re.sub(r"<[^>]+>", "", _m.group(2)).strip(), _m.group(3)
    _lst = re.findall(r'<a class="hm-arac" href="([^"]+)"><h3>(.*?)</h3>', _ic)
    for _h, _p in re.findall(r'<a class="hm-arac" href="([^"]+)"><h3>.*?</h3><p>(.*?)</p>', _ic):
        HM_ACIK.setdefault(_h, _p)
    HM_KAT[_kid] = (_kad, _lst)
    for _h, _b in _lst:
        HM_ARAC.setdefault(_h, (_b, []))[1].append(_kid)
# --- Yazı ↔ araç bağlantıları (tek yerden yönetilir; Ö-20261205-03, öneri 7) ---
# Anahtar: Türkçe yazı slug'ı; değer: araç adresleri (önem sırasıyla). Araç sayfalarındaki "Konuyla ilgili yazılar" kutusu bu tablonun tersinden üretilir.
YAZI_ARAC = {
    "gecikme-zammi-yuzde-3-2-tecil-faizi-yuzde-29": ["gecikme-zammi-faizi", "vergi-borcu-taksitlendirme"],
    "vergi-borclarina-72-ay-taksit-yuzde-18-tecil-faizi": ["vergi-borcu-taksitlendirme", "gecikme-zammi-faizi"],
    "hizmet-ihracati-yuzde-100-kazanc-indirimi": ["hizmet-ihracati-kazanc-indirimi", "kurumlar-vergisi"],
    "ihracatta-vergisel-avantajlar": ["hizmet-ihracati-kazanc-indirimi", "kurumlar-vergisi", "ihracat-belgeleri"],
    "mal-ihracati-ve-yurt-disina-mimarlik-hizmeti": ["kurumlar-vergisi", "hizmet-ihracati-kazanc-indirimi"],
    "led-ekran-yurt-disinda-kurulum-mal-mi-hizmet-mi": ["yurt-disi-proje-teklifi", "hizmet-ihracati-kazanc-indirimi", "ihracat-belgeleri"],
    "libyaya-ihracatta-akreditif-ve-tahsilat": ["incoterms", "fob-cif", "ihracat-belgeleri", "kur-farki-hesaplama"],
    "gecici-ihracat-4-kritik-husus": ["ihracat-belgeleri", "packing-list"],
    "e-ticaret-yeni-gumruk-kurallari": ["ithalat-maliyeti", "kur-donusumu"],
    "yabancilarin-turkiyede-sirket-kurmasi": ["turkiyede-is-kurma-maliyeti", "sahis-limited-karsilastirma"],
    "madde-18-mi-sirket-mi-2026": ["sahis-limited-karsilastirma", "serbest-meslek-makbuzu"],
    "gelir-vergisi-beyannamesinde-cozum-yollari": ["binek-arac-gider-kisitlamasi", "hizmet-ihracati-kazanc-indirimi", "kira-geliri-vergisi"],
    "yil-sonu-yeniden-degerleme-2026": ["yeniden-degerleme", "amortisman"],
    "yeniden-degerleme-orani-2026-ve-e-belge-degisiklikleri": ["yeniden-degerleme", "amortisman"],
    "kurgan-vergi-denetimi": ["finansal-saglik-testi", "finansal-oran-analizi"],
    "kamera-arkasindaki-gizli-kahraman": ["uluslararasi-proje-karliligi", "kur-farki-hesaplama", "gercek-vergi-yuku"],
    "turk-dizi-sektorunun-finansal-analizi": ["uluslararasi-proje-karliligi", "cifte-vergilendirme-anlasmalari", "kur-farki-hesaplama"],
    "sinema-salon-isletmeciligi": ["basa-bas-noktasi", "nakit-akis-projeksiyonu"],
    "2027-mali-hazirlik-yil-sonu-kontrol-listesi": ["yeniden-degerleme", "kurumlar-vergisi", "nakit-akis-projeksiyonu"],
    "dubai-turkiye-ticaret-ve-vergilendirme": ["cifte-vergilendirme-anlasmalari", "yurt-disi-odeme-stopaj", "uluslararasi-proje-karliligi"],
}
# Yabancı dil yazıları yalnızca o dilde çalışan araçlara bağlanır (dil uyumu): Türkçe yazı slug'ı -> [(araç, {dil: başlık})]
YAZI_ARAC_DIL = {
    "yabancilarin-turkiyede-sirket-kurmasi": [("turkiyede-is-kurma-maliyeti", {"en": "Cost of setting up a company in Türkiye", "ar": "تكلفة تأسيس شركة في تركيا", "fa": "هزینه تأسیس شرکت در ترکیه"})],
}
ARAC_KUTU_DIL = {"en": "Calculate it", "ar": "احسبها بنفسك", "fa": "خودتان محاسبه کنید"}
_YZ_BASLIK = {}
for _d in glob.glob("kaynak/yazilar/*.html"):
    _mm = json.loads(re.match(r"<!--META (\{.*?\}) -->\n", open(_d, encoding="utf-8").read(), re.S).group(1))
    _YZ_BASLIK[_mm["slug"]] = _mm["baslik"]
for _y, _al in YAZI_ARAC.items():
    if _y not in _YZ_BASLIK: raise SystemExit("YAZI_ARAC: yazı yok: " + _y)
    for _a in _al:
        if "/hesaplama-merkezi/%s/" % _a not in HM_ARAC: raise SystemExit("YAZI_ARAC: araç katalogda yok: " + _a)
ARAC_YAZI = {}
for _y, _al in YAZI_ARAC.items():
    for _a in _al:
        ARAC_YAZI.setdefault("/hesaplama-merkezi/%s/" % _a, []).append(_y)
def yazi_arac_kutu(slug):
    al = YAZI_ARAC.get(slug)
    if not al: return ""
    return ('<nav class="yz-araclar" aria-labelledby="yz-araclar-b"><h2 id="yz-araclar-b">Bu konuda hesaplayın</h2><ul>'
            + "".join('<li><a href="/hesaplama-merkezi/%s/">%s</a>%s</li>' % (a, HM_ARAC["/hesaplama-merkezi/%s/" % a][0],
                      ("<small>%s</small>" % HM_ACIK["/hesaplama-merkezi/%s/" % a]) if "/hesaplama-merkezi/%s/" % a in HM_ACIK else "") for a in al)
            + "</ul></nav>\n")
def yazi_arac_kutu_dil(tr_yol, dil):
    m = re.match(r"/yazilar/([a-z0-9-]+)/$", tr_yol or "")
    al = YAZI_ARAC_DIL.get(m.group(1)) if m else None
    if not al: return ""
    return ('<nav class="yz-araclar" aria-labelledby="yz-araclar-b"><h2 id="yz-araclar-b">%s</h2><ul>' % ARAC_KUTU_DIL[dil]
            + "".join('<li><a href="/hesaplama-merkezi/%s/#dil=%s">%s</a></li>' % (a, dil, ad[dil]) for a, ad in al if dil in ad) + "</ul></nav>\n")
def hm_yazilar(yol, n=3):
    yl = ARAC_YAZI.get(yol, [])[:n]
    if not yl: return ""
    return ('<nav class="hm-ilgili hm-yazilar" aria-label="Konuyla ilgili yazılar"><h2>Konuyla ilgili yazılar</h2><ul>'
            + "".join('<li><a href="/yazilar/%s/">%s</a></li>' % (y, _YZ_BASLIK[y]) for y in yl) + "</ul></nav>\n")
def hm_ilgili(yol, n=4):
    if yol not in HM_ARAC: return ""
    sec = []
    for kid in HM_ARAC[yol][1]:
        for h, b in HM_KAT[kid][1]:
            if h != yol and h not in [x[0] for x in sec]:
                sec.append((h, b))
    sec = sec[:n]
    if not sec: return ""
    return ('<nav class="hm-ilgili" aria-label="İlgili araçlar"><h2>İlgili araçlar</h2><ul>' + "".join('<li><a href="%s">%s</a></li>' % x for x in sec)
            + '</ul></nav>\n')  # SNS-3568-R03 B028: hizmete yönlendiren kapanış cümlesi kaldırıldı
HM_ILGILI_CSS = (".hm-ilgili{margin:28px 0 8px;padding:18px 20px;background:#FFFFFF;border-radius:14px}.hm-ilgili h2{margin:0 0 10px;font:500 20px/1.3 Fraunces,serif}"
                 ".hm-ilgili ul{margin:0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px 18px}"
                 ".hm-ilgili li a{color:#157A4F;font-weight:600}.hm-yazilar ul{grid-template-columns:1fr}.hm-ilgili p{margin:12px 0 0;color:#4A5055;font-size:14.5px}"
                 ".hm-guncel{margin:-4px 0 18px;color:#666C72;font-size:13.5px}@media print{.hm-ilgili{display:none}}")
def hm_ld(yol, baslik, aciklama, tarih):
    kat = HM_ARAC.get(yol, (None, []))[1]
    kad, kid = (HM_KAT[kat[0]][0], kat[0]) if kat else ("Hesaplama Merkezi", None)
    ad = baslik.split(" · ")[0]
    uyg = {"@context": "https://schema.org", "@type": "WebApplication", "name": ad, "url": ALAN + yol, "description": aciklama,
           "applicationCategory": "FinanceApplication", "operatingSystem": "Web", "inLanguage": "tr", "isAccessibleForFree": True,
           "dateModified": tarih,
           "author": {"@id": ALAN + "/#serdar-sarac"}, "publisher": {"@id": ALAN + "/#buro"}}
    iz = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Hesaplama Merkezi", "item": ALAN + "/hesaplama-merkezi/"}]
        + ([{"@type": "ListItem", "position": 2, "name": kad, "item": ALAN + "/hesaplama-merkezi/#" + kid}] if kid else [])
        + [{"@type": "ListItem", "position": 3 if kid else 2, "name": ad}]}
    return "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False) for x in (uyg, iz))
HM_TARIH = {}
HM_SW_JS = "if('serviceWorker' in navigator){addEventListener('load',function(){navigator.serviceWorker.register('/hesaplama-merkezi/sw.js',{scope:'/hesaplama-merkezi/'}).catch(function(){})})}"
for dosya in sorted(glob.glob("kaynak/hesap/*.html")):
    metin = open(dosya, encoding="utf-8").read()
    m = re.match(r"<!--META (\{.*?\}) -->\n", metin, re.S)
    meta = json.loads(m.group(1)); icerik = metin[m.end():]
    tarih = _git_tarih(dosya); HM_TARIH[meta["yol"]] = tarih
    if meta["yol"] != "/hesaplama-merkezi/":
        gt = datetime.date.fromisoformat(tarih).strftime("%d.%m.%Y")
        icerik = re.sub(r'(<p class="hm-giris">.*?</p>)', r'\1\n<p class="hm-guncel">Son güncelleme: ' + gt + ' · Hazırlayan: <a href="/hakkimizda/">Serdar Saraç, Serbest Muhasebeci Mali Müşavir</a></p>', icerik, count=1, flags=re.S)
        icerik = icerik.replace("<!--PDFALT-->", hm_yazilar(meta["yol"]) + hm_ilgili(meta["yol"]) + "<!--PDFALT-->", 1)
    icerik = icerik.replace("<!--PDFBASLIK-->", PDF_BASLIK).replace("<!--PDFALT-->", PDF_ALT)
    pid = "hesap-" + os.path.basename(dosya)[:-5]
    govde = re.sub(r'<div class="sayfa"[^>]*>', '<div class="sayfa" id="%s">' % pid, ust, count=1) + "\n<script>%s</script>\n" % ortak_js + icerik + "\n" + alt
    sayfa = (bas_yap(meta["yol"], meta["baslik"], meta["aciklama"]) + govde_on + "<style>%s</style>\n" % ortak_css + govde + "\n"
             + "".join("<script>%s</script>\n" % x for x in [yeni_yonlendirme, canli_js, menu_js, HM_SW_JS]) + "</body>\n</html>\n")
    sayfa = sayfa.replace("</head>", HM_PWA_HEAD + "<style>" + HM_ILGILI_CSS + "</style>\n" + (hm_ld(meta["yol"], meta["baslik"], meta["aciklama"], tarih) if meta["yol"] != "/hesaplama-merkezi/" else "") + "</head>", 1)
    sayfa = sayfa.replace("</body>", HM_KUR + "</body>", 1)
    hedef = meta["yol"].strip("/") + "/index.html"
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    open(hedef, "w", encoding="utf-8").write(sayfa)
    uretilen.append((hedef, meta["yol"], len(sayfa))); ek_adresler.append(meta["yol"])

import hashlib
_hm_yollar = sorted(y for y in ek_adresler if y.startswith("/hesaplama-merkezi/"))
_hm_surum = hashlib.sha1("".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob("kaynak/hesap/*"))).encode()).hexdigest()[:10]
open("hesaplama-merkezi/sw.js", "w", encoding="utf-8").write(
    "/* SNS Hesaplama Merkezi, çevrimdışı önbellek. Önce ağ, ağ yoksa önbellek. Derleme: araclar/sayfala.py */\n"
    "const V='hm-%s';\nconst CORE=%s;\n" % (_hm_surum, json.dumps(_hm_yollar + ["/kurlar.json", "/favicon.svg", "/icon-192.png", "/icon-512.png"]))
    + "self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>Promise.all(CORE.map(u=>c.add(u).catch(()=>{})))).then(()=>self.skipWaiting()))});\n"
    "self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('hm-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});\n"
    "self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;\n"
    "  e.respondWith(fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res}).catch(()=>caches.match(r,{ignoreSearch:true}).then(m=>m||caches.match('/hesaplama-merkezi/'))))});\n")
open("hesaplama-merkezi/manifest.webmanifest", "w", encoding="utf-8").write(json.dumps({
    "name": "SNS Hesaplama Merkezi", "short_name": "SNS Hesap", "lang": "tr", "dir": "ltr",
    "description": "Dış ticaret, vergi, personel ve finans hesaplamaları: packing list, CBM, FOB/CIF, ithalat maliyeti, KDV tevkifatı, yeniden değerleme, kâr marjı.",
    "id": "/hesaplama-merkezi/", "start_url": "/hesaplama-merkezi/", "scope": "/hesaplama-merkezi/", "display": "standalone",
    "background_color": "#F4F4F2", "theme_color": "#2B2F33",
    "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
              {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
    ensure_ascii=False, indent=1))

# --- Yazı sayfaları (kaynak/yazilar/*.html) ---
YAZI_SIRASI = re.findall(r'href="/yazilar/([a-z0-9-]+)/"', re.search(r"<ol\b.*?</ol>", s[bolumler["yazilar-sayfa"][0]:bolumler["yazilar-sayfa"][1]], re.S).group(0))
a, b = bolumler["yazilar-sayfa"]
yz_iskelet = baglanti_cevir(s[a:b], None).replace('href="#ana"', 'href="/"')
yz_ust = yz_iskelet[:yz_iskelet.find("</header>") + len("</header>")]
k = yz_iskelet.find("Büro sahibi"); yz_alt = yz_iskelet[yz_iskelet.rfind("<section", 0, k):]
YZ_CSS = (".yz-tablo{overflow-x:auto;margin:10px 0 18px}.yz table{width:100%;min-width:480px;border-collapse:collapse;font-size:15px;line-height:1.55}.yz th,.yz td{border-top:1px solid #E1E4DE;padding:10px 12px;text-align:left;vertical-align:top}.yz thead th{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#5F656B;font-weight:600}.yz tbody th{font-weight:600}.yz h3.yz-alt{margin:22px 0 8px;font:500 19px/1.35 Fraunces,serif}"
          ".yz{max-width:760px;margin:0 auto;padding:64px 24px 0;color:#2B2F33;font-family:Manrope,sans-serif}"
          ".yz-yol{margin:0 0 22px;font-size:13px;color:#666C72}.yz-yol a{color:#666C72}"
          ".yz-ust{margin:0;font-size:13px;letter-spacing:.26em;text-transform:uppercase;border-left:3px solid #1FA86D;padding-left:10px}"
          ".yz h1{margin:14px 0 14px;font:300 clamp(32px,4.4vw,48px)/1.15 Fraunces,serif}"
          ".yz-meta{margin:0 0 34px;padding-bottom:18px;border-bottom:1px solid #E1E4DE;font-size:14px;color:#666C72}"
          ".yz p{margin:0 0 18px;font-size:17.5px;line-height:1.8;color:#2F3437}"
          ".yz h3,.yz h2.yz-ara{margin:34px 0 12px;font:500 24px/1.3 Fraunces,serif}"
          ".yz ul{margin:0 0 18px;padding-left:22px}.yz li{font-size:17px;line-height:1.7;color:#2F3437;margin:0 0 6px}"
          ".yz blockquote{margin:28px 0;padding:4px 0 4px 22px;border-left:2px solid #1FA86D;font:400 20px/1.6 Fraunces,serif}"
          ".yz-dayanak{margin:34px 0 0;padding:16px 18px;background:#FFF;border:1px solid #E1E4DE;border-radius:10px;font-size:14px;line-height:1.6;color:#4A5056}"
          ".yz-not{margin:14px 0 0;font-size:14px;line-height:1.7;color:#5F656B}"
          ".yz-diger{margin:44px 0 0;border-top:1px solid #2B2F33;padding-top:18px}.yz-diger h2{margin:0 0 6px;font:400 22px/1.3 Fraunces,serif}"
          ".yz-diger a{display:block;padding:12px 0;border-bottom:1px solid #E1E4DE;color:#2B2F33;text-decoration:none;font:400 18px/1.4 Fraunces,serif}.yz-diger a:hover{color:#157A4F}"
          ".yz-diger small{display:block;font:600 11.5px/1.3 Manrope,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#666C72;margin-bottom:3px}"
          ".yz-kisaca{margin:0 0 34px;padding:18px 22px 12px;background:#FFF;border:1px solid #E1E4DE;border-left:4px solid #1FA86D;border-radius:10px}"
          ".yz-kisaca h2{margin:0 0 10px;font:600 12px/1.3 Manrope,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#157A4F}"
          ".yz-kisaca ul{margin:0;padding-left:20px}.yz .yz-kisaca li{font-size:16px;line-height:1.65;margin:0 0 8px}"
          ".yz ol{margin:0 0 18px;padding-left:24px}.yz ol li{font-size:17px;line-height:1.7;color:#2F3437;margin:0 0 10px}"
          ".yz .yz-uyari{padding:16px 20px;background:#FFF;border:1px solid #E1E4DE;border-left:4px solid #2B2F33;border-radius:10px;font-size:15.5px;line-height:1.7}"
          ".yz .yz-gonder{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center;margin:26px 0 8px}.yz-gonder span{flex:1 1 280px;font-size:14px;line-height:1.6;color:#5F656B}"
          ".yz-dugme{display:inline-block;background:#3DDC97;color:#14281E;text-decoration:none;font:600 15px/1 Manrope,sans-serif;padding:16px 26px;border-radius:999px}.yz-dugme:hover{background:#1FA86D;color:#FFF}"
          ".yz-sorular{list-style:none;margin:0 0 18px;padding:0;border-top:1px solid #E1E4DE}.yz .yz-sorular li{margin:0;border-bottom:1px solid #E1E4DE}"
          ".yz-sorular a{display:block;padding:14px 0 2px;color:#2B2F33;text-decoration:none;font:400 19px/1.4 Fraunces,serif}.yz-sorular a:hover{color:#157A4F}.yz-sorular small{display:block;padding-bottom:14px;font-size:13px;color:#666C72}"
          ".yz .yz-bos{color:#5F656B;font-style:italic}"
          ".yz-araclar{margin:30px 0 0;padding:18px 22px 10px;background:#FFF;border:1px solid #E1E4DE;border-radius:12px}"
          ".yz-araclar h2{margin:0 0 10px;font:600 12px/1.3 Manrope,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#157A4F}"
          ".yz-araclar ul{list-style:none;margin:0;padding:0}.yz .yz-araclar li{margin:0 0 12px;font-size:16px;line-height:1.5}"
          ".yz-araclar a{color:#157A4F;font-weight:600}.yz-araclar small{display:block;color:#5F656B;font-size:14px;line-height:1.5}"
          "[dir=rtl] .yz-araclar h2{letter-spacing:0;text-transform:none;font-size:15px}@media print{.yz-araclar{display:none}}"
          ".yz-rakam{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin:0 0 30px;border-top:2px solid #07402C;border-bottom:1px solid #E1E4DE}"
          ".yz-rakam div{padding:16px 14px 14px 0}.yz-rakam dt{order:2;font:600 12.5px/1.35 Manrope,sans-serif;color:#4A5056;margin-top:6px}"
          ".yz-rakam dd{margin:0;font:700 clamp(21px,2.4vw,27px)/1.1 Fraunces,serif;color:#07402C;letter-spacing:-.01em;white-space:nowrap}.yz-rakam div{display:flex;flex-direction:column}"
          ".yz-sd{display:inline-block;margin-left:10px;padding:3px 8px;background:#07402C;color:#fff;font:700 11px/1.4 Manrope,sans-serif;letter-spacing:.12em;text-transform:uppercase;border-radius:3px;vertical-align:middle}"
          ".yz-dogrula{margin:-18px 0 28px;font-size:13.5px;line-height:1.6;color:#5F656B}"
          ".og-arsiv{list-style:none;margin:0 0 24px;padding:0;border-top:2px solid #07402C}.yz .og-arsiv li{margin:0;padding:18px 0;border-bottom:1px solid #E1E4DE}"
          ".og-arsiv small{display:block;font:600 12.5px/1.4 Manrope,sans-serif;letter-spacing:.06em;color:#157A4F;margin-bottom:6px}"
          ".og-arsiv a{color:#121614;text-decoration:none;font:600 21px/1.35 Fraunces,serif}.og-arsiv a:hover{color:#157A4F}.yz .og-arsiv p{margin:8px 0 0;font-size:15.5px;line-height:1.6;color:#3F4542}"
          "@media(max-width:700px){.yz{padding:40px 16px 0}.yz p{font-size:16.5px}.yz-rakam{grid-template-columns:1fr 1fr}.yz-rakam dd{font-size:22px}}")
def _iso(t):
    return "-".join(reversed(t.split(".")))


def son_dakika_bitis(o):
    """'Son dakika' ibaresi yalnız doğrulanmış (kaynak bilgisi olan) yeni gelişmede ve yayından sonraki kısa süre için."""
    if not (o.get("son_dakika") and o.get("dogrulama")):
        return None
    return (_dt.date.fromisoformat(_iso(o["yayin"])) + _dt.timedelta(hours=int(o.get("son_dakika_saat", 48)))).isoformat()


def one_cikan_bitis(o):
    return (_dt.date.fromisoformat(_iso(o["yayin"])) + _dt.timedelta(days=int(o.get("one_cikan_gun", 7)))).isoformat()


def rakam_yap(o, n=None):
    r_ = o.get("rakamlar", [])[:n] if n else o.get("rakamlar", [])
    return ('<dl class="yz-rakam">' + "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(e), esc(d)) for d, e in r_) + "</dl>\n") if r_ else ""


def kisaca_yap(meta):
    if not meta.get("kisaca"):
        return ""
    return ('<section class="yz-kisaca" aria-labelledby="yz-kisaca-b"><h2 id="yz-kisaca-b">Kısaca</h2><ul>'
            + "".join("<li>%s</li>" % esc(x).replace("&quot;", '"') for x in meta["kisaca"]) + "</ul></section>\n")
yz_meta = {}
for dosya in glob.glob("kaynak/yazilar/*.html"):
    metin = open(dosya, encoding="utf-8").read()
    m = re.match(r"<!--META (\{.*?\}) -->\n", metin, re.S)
    yz_meta[json.loads(m.group(1))["slug"]] = (json.loads(m.group(1)), metin[m.end():])
assert set(YAZI_SIRASI) == set(yz_meta), set(YAZI_SIRASI) ^ set(yz_meta)
for i, slug in enumerate(YAZI_SIRASI):
    meta, icerik = yz_meta[slug]
    kaynak = re.search(r"<!--KAYNAK (.*?) -->", icerik, re.S)
    icerik = re.sub(r"<!--KAYNAK .*? -->", "", icerik, flags=re.S).strip()
    if "<ins>" in icerik or "<del>" in icerik:
        raise SystemExit("İşaretli taslak yayımlanamaz: " + slug)
    yol = "/yazilar/%s/" % slug
    tarih_iso = "-".join(reversed(meta["guncelleme"].split(".")))
    og = meta.get("onemli")
    ld = {"@context": "https://schema.org", "@type": "NewsArticle" if og else "Article", "headline": meta["baslik"], "description": meta["ozet"],
          "dateModified": tarih_iso, "inLanguage": "tr", "mainEntityOfPage": ALAN + yol, "image": ALAN + "/og/yazilar/%s.png" % slug,
          "author": YAZAR_KISI, "publisher": YAZAR_KISI}  # SNS-3568-R02 B015: yazar ve yayıncı gerçek kişi (Yönetmelik m. 19)
    if og:
        ld["datePublished"] = _iso(og["yayin"]); ld["articleSection"] = "Önemli Gelişmeler · " + og["kategori"]
        sd = son_dakika_bitis(og)
        yol_html = '<a href="/onemli-gelismeler/">Önemli Gelişmeler</a> › %s' % og["kategori"]
        ust_html = 'Önemli Gelişmeler' + ('<span class="yz-sd" data-sd-bitis="%s">Son dakika</span>' % sd if sd else "")
        meta_html = ('Serdar Saraç, Serbest Muhasebeci Mali Müşavir · Yayın: %s · Son güncelleme: %s%s'
                     % (og["yayin"], meta["guncelleme"], (" · Yürürlük: %s" % og["yururluk"]) if og.get("yururluk") else ""))
        ek_ust = rakam_yap(og) + ('<p class="yz-dogrula">Kaynak doğrulama: %s · Son kontrol: %s</p>\n' % (esc(og["dogrulama"]), og.get("son_kontrol", meta["guncelleme"])) if og.get("dogrulama") else "")
    else:
        yol_html = '<a href="/yazilar/">Yazılar</a> › %s' % meta["kategori"]
        ust_html = meta["kategori"].split(" · ")[0]
        meta_html = "Serdar Saraç, Serbest Muhasebeci Mali Müşavir · Son güncelleme: %s" % meta["guncelleme"]
        ek_ust = ""
    diger = [YAZI_SIRASI[(i + j) % len(YAZI_SIRASI)] for j in (1, 2, 3)]
    govde = (re.sub(r'<div class="sayfa"[^>]*>', '<div class="sayfa" id="yazi-%s">' % slug, yz_ust, count=1)
             + '\n<article class="yz"><p class="yz-yol">%s</p><p class="yz-ust">%s</p><h1>%s</h1>'
               '<p class="yz-meta">%s</p>\n%s%s%s\n'
             % (yol_html, ust_html, meta["baslik"], meta_html, ek_ust, kisaca_yap(meta), icerik)
             + ('<p class="yz-dayanak"><b>Dayanak:</b> %s</p>' % kaynak.group(1).strip() if kaynak else "")
             + '<p class="yz-not">Bu yazı genel bilgilendirme amaçlıdır; mevzuat değişebileceğinden somut durumlar için güncel mevzuat ayrıca değerlendirilmelidir.</p>'
             + yazi_arac_kutu(slug)
             + '<nav class="yz-diger" aria-label="Diğer yazılar"><h2>Diğer yazılar</h2>'
             + "".join('<a href="/yazilar/%s/"><small>%s</small>%s</a>' % (d, yz_meta[d][0]["kategori"].split(" · ")[0], yz_meta[d][0]["baslik"]) for d in diger)
             + '<a href="/yazilar/" style="font:600 13px/1 Manrope,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#157A4F;border:0">Tüm yazılar →</a></nav></article>\n' + yz_alt)
    gorsel = ("/og/yazilar/%s.png" % slug, meta["baslik"]) if os.path.exists("og/yazilar/%s.png" % slug) else None
    sayfa = (bas_yap(yol, meta["baslik"] + " · SNS Danışmanlık", meta["ozet"],
                     '<script type="application/ld+json">%s</script>\n' % json.dumps(ld, ensure_ascii=False), gorsel, "article")
             + govde_on + "<style>%s</style>\n" % YZ_CSS + govde + "\n"
             + "".join("<script>%s</script>\n" % x for x in [yeni_yonlendirme, canli_js, menu_js]) + "</body>\n</html>\n")
    hedef = yol.strip("/") + "/index.html"
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    open(hedef, "w", encoding="utf-8").write(sayfa)
    uretilen.append((hedef, yol, len(sayfa))); ek_adresler.append(yol)

# --- Özel sayfalar (kaynak/sayfalar/*.html): yazı iskeletiyle, "Diğer yazılar" olmadan ---
for dosya in sorted(glob.glob("kaynak/sayfalar/*.html")):
    metin = open(dosya, encoding="utf-8").read()
    m = re.match(r"<!--META (\{.*?\}) -->\n", metin, re.S)
    meta = json.loads(m.group(1)); icerik = metin[m.end():]
    if "<!--SORULAR-->" in icerik:
        sorular = [d for d in YAZI_SIRASI if yz_meta[d][0]["kategori"].startswith("Okuyucu sorusu")]
        liste = ('<ul class="yz-sorular">' + "".join('<li><a href="/yazilar/%s/">%s</a><small>%s · %s</small></li>' % (d, yz_meta[d][0]["baslik"], yz_meta[d][0]["kategori"].split(" · ")[-1], yz_meta[d][0]["guncelleme"]) for d in sorular) + '</ul>'
                 if sorular else '<p class="yz-bos">Henüz yayımlanmış yanıt yok. Gelen sorular arasından seçilenler yanıtlandıkça bu listede yer alacak.</p>')
        icerik = icerik.replace("<!--SORULAR-->", liste)
        # Sayfanın "Son güncelleme" tarihi, en son yayımlanan yanıtın tarihinden eski kalmasın
        gun = lambda t: tuple(reversed([int(x) for x in t.split(".")]))
        meta["guncelleme"] = max([meta["guncelleme"]] + [yz_meta[d][0]["guncelleme"] for d in sorular], key=gun)
    if "<!--ONEMLI-->" in icerik:
        sira = sorted(ONEMLI.values(), key=lambda m_: (_iso(m_["onemli"]["yayin"]), m_["guncelleme"][-4:] + m_["guncelleme"][3:5] + m_["guncelleme"][:2]), reverse=True)
        liste = ('<ul class="og-arsiv">' + "".join(
            '<li><small>%s · Yayın %s%s%s</small><a href="/yazilar/%s/">%s</a><p>%s</p></li>'
            % (esc(m_["onemli"]["kategori"]), m_["onemli"]["yayin"], (" · Güncelleme %s" % m_["guncelleme"]) if m_["guncelleme"] != m_["onemli"]["yayin"] else "",
               (" · Yürürlük %s" % m_["onemli"]["yururluk"]) if m_["onemli"].get("yururluk") else "", m_["slug"], esc(m_["baslik"]), esc(m_["ozet"]))
            for m_ in sira) + "</ul>") if sira else '<p class="yz-bos">Henüz yayımlanmış önemli gelişme yok.</p>'
        icerik = icerik.replace("<!--ONEMLI-->", liste)
        gun = lambda t: tuple(reversed([int(x) for x in t.split(".")]))
        meta["guncelleme"] = max([meta["guncelleme"]] + [m_["guncelleme"] for m_ in sira], key=gun)
    kaynak = re.search(r"<!--KAYNAK (.*?) -->", icerik, re.S)
    icerik = re.sub(r"<!--KAYNAK .*? -->", "", icerik, flags=re.S).strip()
    govde = (re.sub(r'<div class="sayfa"[^>]*>', '<div class="sayfa" id="ozel-%s">' % os.path.basename(dosya)[:-5], yz_ust, count=1)
             + '\n<article class="yz"><p class="yz-ust">%s</p><h1>%s</h1><p class="yz-meta">Son güncelleme: %s</p>\n%s\n' % (meta["kategori"], meta["baslik"], meta["guncelleme"], icerik)
             + ('<p class="yz-dayanak"><b>Dayanak:</b> %s</p>' % kaynak.group(1).strip() if kaynak else "") + '</article>\n' + yz_alt)
    sayfa = (bas_yap(meta["yol"], meta["baslik"] + " · SNS Danışmanlık", meta["aciklama"]) + govde_on + "<style>%s</style>\n" % YZ_CSS + govde + "\n"
             + "".join("<script>%s</script>\n" % x for x in [yeni_yonlendirme, canli_js, menu_js]) + "</body>\n</html>\n")
    hedef = meta["yol"].strip("/") + "/index.html"
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    open(hedef, "w", encoding="utf-8").write(sayfa)
    uretilen.append((hedef, meta["yol"], len(sayfa))); ek_adresler.append(meta["yol"])

# --- Mali İncelemeler (araclar/mali_incelemeler.py): yalnız kaynak/mali-incelemeler/yayin.json izin listesindeki yazılar; liste boşsa hiçbir şey üretilmez ---
import mali_incelemeler
MI_YAZILAR = mali_incelemeler.yayinda()
for _mi in mali_incelemeler.sayfalar({"bas_yap": bas_yap, "govde_on": govde_on, "yz_ust": yz_ust, "yz_alt": yz_alt, "css": YZ_CSS,
                                      "js": [yeni_yonlendirme, canli_js, menu_js]}):
    uretilen.append(_mi); ek_adresler.append(_mi[1])

# --- Aylık bülten (kaynak/bulten/<yyyy-aa>.html): /bulten/ arşivi ve ay sayfaları; ayrıca A4 baskı HTML'i (PDF için) ---
BT_AYLAR = {"01": ("Ocak", "Ocak"), "02": ("Şubat", "Subat"), "03": ("Mart", "Mart"), "04": ("Nisan", "Nisan"), "05": ("Mayıs", "Mayis"), "06": ("Haziran", "Haziran"),
            "07": ("Temmuz", "Temmuz"), "08": ("Ağustos", "Agustos"), "09": ("Eylül", "Eylul"), "10": ("Ekim", "Ekim"), "11": ("Kasım", "Kasim"), "12": ("Aralık", "Aralik")}
BT_CSS = (".yz.bt{max-width:980px}.bt-eylem{display:flex;flex-wrap:wrap;gap:12px 18px;align-items:center;margin:-14px 0 30px}"
          ".bt-eylem .yz-dugme{padding:14px 22px}.bt-eylem a.bt-ikinci{color:#157A4F;font-weight:600}"
          ".bt-govde .kutu{background:#FFF;border:1px solid #E1E4DE;border-radius:14px;padding:22px 24px;margin:0 0 20px}"
          ".bt-govde .koyu{background:#2B2F33;border:0;color:#F4F4F2}"
          ".bt-govde h2{display:flex;align-items:center;gap:10px;margin:0 0 14px;font:400 22px/1.3 Fraunces,serif;color:inherit}"
          ".bt-govde h2:before{content:'';flex:none;width:4px;height:20px;border-radius:2px;background:#1FA86D}.bt-govde .koyu h2:before{background:#3DDC97}.yz .bt-govde .koyu p.not{color:#C9CDD0}"
          ".bt-govde h3{margin:0 0 6px;font:500 18px/1.35 Fraunces,serif}"
          ".bt-tablo{overflow-x:auto}.yz .bt-govde table{min-width:0;width:100%;border-collapse:collapse;font-size:15px;line-height:1.5}"
          ".bt-govde th{padding:8px 10px;border-bottom:2px solid #1FA86D;text-align:left;font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:#5F656B}"
          ".bt-govde td{padding:9px 10px;border-bottom:1px solid #E9EBE6;vertical-align:top}.bt-govde tr:last-child td{border-bottom:0}"
          ".bt-govde .sag{text-align:right;white-space:nowrap}"
          ".bt-govde .rakgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}"
          ".bt-govde .rak{display:flex;flex-direction:column;gap:4px;background:#F4F4F2;border-radius:10px;padding:14px}"
          ".bt-govde .rak span{font-size:11.5px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:#5F656B}"
          ".bt-govde .rak b{font:500 21px/1.2 Fraunces,serif}.bt-govde .rak i{font-style:normal;font-size:13px;color:#666C72}"
          ".bt-govde .iki{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:0 0 20px}.bt-govde .iki .kutu{margin:0}"
          ".yz .bt-govde p{margin:0;font-size:15.5px;line-height:1.65;color:#3A3F44}.yz .bt-govde p.not{margin-top:10px;font-size:13.5px;color:#666C72}"
          ".yz .bt-govde ol.gundem{margin:0;padding-left:22px}.yz .bt-govde .gundem li{margin:0 0 12px;font-size:16px;line-height:1.65;color:#E4E5E2}.bt-govde .gundem b{color:#3DDC97}"
          ".yz .bt-govde ul.liste{margin:0;padding-left:20px}.yz .bt-govde .liste li{margin:0 0 6px;font-size:15.5px;line-height:1.6}"
          ".bt-govde .tek{display:grid;gap:16px}"
          ".bt-son{margin:10px 0 0;font-size:14px;line-height:1.7;color:#5F656B}"
          ".bt-gezin{display:flex;justify-content:space-between;gap:16px;margin:34px 0 0;padding-top:18px;border-top:1px solid #2B2F33}"
          ".bt-gezin a{color:#2B2F33;text-decoration:none;font:400 18px/1.4 Fraunces,serif}.bt-gezin a:hover{color:#157A4F}.bt-gezin small{display:block;font:600 11.5px/1.3 Manrope,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#666C72}"
          ".bt-one{display:block;margin:0 0 40px;padding:30px 32px;border-radius:16px;background:#2B2F33;color:#F4F4F2;text-decoration:none;position:relative;overflow:hidden}"
          ".bt-one:after{content:'';position:absolute;left:0;right:0;bottom:0;height:5px;background:#3DDC97}"
          ".bt-one small{font-size:12px;font-weight:700;letter-spacing:.26em;text-transform:uppercase;color:#3DDC97}"
          ".bt-one h2{margin:8px 0 14px;font:300 clamp(30px,4vw,44px)/1.15 Fraunces,serif;color:#F4F4F2}"
          ".yz .bt-one ul{margin:0 0 22px;padding-left:20px}.yz .bt-one li{color:#E4E5E2;font-size:16px;margin:0 0 6px}"
          ".bt-one .yz-dugme{display:inline-block}.bt-one:hover .yz-dugme{background:#FFF;color:#14281E}"
          ".bt-arsiv h2{margin:0 0 6px;font:400 22px/1.3 Fraunces,serif}.bt-yil{margin:30px 0 8px;font-size:12px;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:#157A4F}"
          ".yz ul.bt-liste{list-style:none;margin:0;padding:0;border-top:1px solid #E1E4DE}.yz .bt-liste li{margin:0;border-bottom:1px solid #E1E4DE;font-size:15px}"
          ".bt-liste li{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;gap:6px 18px;padding:14px 0}"
          ".bt-liste a.bt-ad{color:#2B2F33;text-decoration:none;font:400 21px/1.3 Fraunces,serif}.bt-liste a.bt-ad:hover{color:#157A4F}"
          ".bt-liste span{flex:1 1 320px;color:#5F656B;font-size:14.5px;line-height:1.55}.bt-liste a.bt-pdf{color:#157A4F;font-weight:600;font-size:14px;white-space:nowrap}"
          "@media(max-width:760px){.bt-govde .sag{font-size:13px}.bt-govde th,.bt-govde td{padding:8px 6px}.bt-govde .iki{grid-template-columns:1fr}.bt-govde .rakgrid{grid-template-columns:1fr 1fr}.bt-govde .kutu{padding:18px 16px}.bt-govde table{font-size:14px}.bt-one{padding:24px 20px}}")
BT_BASKI_CSS = ("@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:Manrope,sans-serif;color:#2B2F33;background:#fff}"
    ".s{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#F4F4F2}"
    ".ust{background:#2B2F33;color:#F4F4F2;display:flex;justify-content:space-between;align-items:center;padding:9mm 13mm 8mm;position:relative}"
    ".ust:after{content:'';position:absolute;left:0;right:0;bottom:-1.6mm;height:1.6mm;background:#3DDC97}"
    ".ub{text-align:right;display:flex;flex-direction:column;gap:1mm}.ub span{font-size:7.5pt;letter-spacing:.28em;color:#3DDC97;font-weight:700}.ub b{font-family:Fraunces;font-weight:400;font-size:21pt}.ub i{font-style:normal;font-size:7.5pt;color:#B9BEC2}"
    ".ic{padding:6mm 13mm 0}.kutu{background:#fff;border-radius:3.5mm;padding:4.5mm 6mm;margin-bottom:4mm;border:0.25mm solid #E1E4DE}"
    ".koyu{background:#2B2F33;color:#F4F4F2;border:0}.koyu li{color:#E4E5E2}"
    "h2{font-family:Fraunces;font-weight:400;font-size:14.5pt;margin:0 0 3mm;display:flex;align-items:center;gap:2.5mm}h2:before{content:'';width:1mm;height:5mm;background:#1FA86D;border-radius:1mm}.koyu h2:before{background:#3DDC97}.koyu .not{color:#C9CDD0}"
    "h3{font-family:Fraunces;font-weight:500;font-size:11pt;margin:0 0 1.5mm}"
    "table{width:100%;border-collapse:collapse;font-size:8.6pt}th{font-size:7pt;letter-spacing:.12em;text-transform:uppercase;color:#5F656B;font-weight:700;padding:1.6mm 2mm;border-bottom:0.4mm solid #1FA86D;text-align:left}td{padding:1.35mm 2mm;border-bottom:0.2mm solid #E9EBE6}tr:last-child td{border-bottom:0}.sag{text-align:right;white-space:nowrap}"
    ".rakgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}.rak{background:#F4F4F2;border-radius:2.5mm;padding:3mm;display:flex;flex-direction:column;gap:.8mm}.rak span{font-size:6.8pt;letter-spacing:.06em;text-transform:uppercase;color:#5F656B;font-weight:600}.rak b{font-family:Fraunces;font-weight:500;font-size:13pt}.rak i{font-style:normal;font-size:7pt;color:#666C72}"
    ".iki{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-bottom:4mm}.iki .kutu{margin-bottom:0}"
    ".gundem{margin:0;padding-left:5mm;font-size:9pt;line-height:1.55}.gundem li{margin-bottom:2mm}.gundem b{color:#3DDC97}"
    ".liste{margin:0;padding-left:4.5mm;font-size:8.8pt;line-height:1.6}.tek{display:grid;gap:3mm}.tek p{margin:0;font-size:8.4pt;line-height:1.5;color:#3A3F44}"
    ".alt{position:absolute;left:0;right:0;bottom:0;padding:4mm 13mm 5mm;font-size:6.8pt;line-height:1.55;color:#4A5056;border-top:0.3mm solid #E1E4DE;background:#F4F4F2}.alt .uy{color:#666C72;margin-top:1mm}"
    ".not{font-size:7pt;color:#666C72;margin:2mm 0 0}")
BT_LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" width="190" height="60"><rect width="80" height="10" fill="#3DDC97"/><rect width="10" height="38" fill="#3DDC97"/>'
           '<rect y="33" width="80" height="10" fill="#F4F4F2"/><rect x="70" y="38" width="10" height="38" fill="#3DDC97"/><rect y="66" width="80" height="10" fill="#3DDC97"/>'
           '<text x="104" y="42" font-family="Fraunces" font-size="40" fill="#F4F4F2">SNS</text><text x="105" y="68" font-family="Manrope" font-size="11.5" letter-spacing="3.4" fill="#A9AEB3">DANIŞMANLIK</text></svg>')
BT_ALT = ('<div><b>SNS Danışmanlık</b> · Serdar Saraç, Serbest Muhasebeci Mali Müşavir · İSMMMO Sicil No 60446</div>'
          '<div>Hamidiye Mah., Girne Cad. Çelik Özer İş Merkezi No: 49/1 İç Kapı No: 2, 34408 Kâğıthane / İstanbul · <a href="' + iletisim_wa.baglanti('tr') + '" style="color:#157A4F">WhatsApp</a> · 0538 515 44 54 · serdar.sarac@snsdanismanlik.com.tr · snsdanismanlik.com.tr</div>'
          '<div class="uy">Bu bülten genel bilgilendirme amacıyla hazırlanmıştır. Somut işlemler, ilgili mevzuat ve işlemin kendine özgü koşulları dikkate alınarak ayrıca değerlendirilmelidir.</div>')
bultenler = []
for dosya in sorted(glob.glob("kaynak/bulten/[0-9]*.html"), reverse=True):
    metin = open(dosya, encoding="utf-8").read()
    m = re.match(r"<!--META (\{.*?\}) -->\n", metin, re.S)
    meta = json.loads(m.group(1)); govde = metin[m.end():]
    yil, ay = meta["ay"].split("-")
    for isaret, ek in (("<!--TABLOLAR2026-->", "kaynak/bulten/_tablolar-%s.html" % yil), ("<!--SURELER-->", "kaynak/bulten/_sureler.html")):
        if isaret in govde:
            govde = govde.replace(isaret, open(ek, encoding="utf-8").read())
    # SNS-3568-R05: düzeltme tarihi tek yerden (META "duzeltme"); yayın günü yalnız META güncellenir
    # SNS-3568-RC02b: META "duzeltme" boşsa tarih uydurulmaz; "Düzeltme: … (konular)" satırı tarihsiz
    #   "Düzeltilen konular: …" olarak kalır (web ve PDF aynı kaynaktan). Yer tutucu kalırsa derleme durur.
    if meta.get("duzeltme", "").strip():
        govde = govde.replace("%DUZELTME%", meta["duzeltme"].strip())
    else:
        govde = re.sub(r"Düzeltme: %DUZELTME% \(([^)]*)\)", r"Düzeltilen konular: \1", govde)
    if "%DUZELTME%" in govde:
        raise SystemExit("HATA: %s içinde çözülmemiş %%DUZELTME%% yer tutucusu" % dosya)
    meta["parcalar"] = [p.strip() for p in govde.split("<!--SAYFA-->")]
    meta["yol"] = "/bulten/%s/" % meta["ay"]
    meta["pdf"] = "/bulten/pdf/SNS-Bulten-%s-%s.pdf" % (BT_AYLAR[ay][1], yil)
    bultenler.append(meta)
    # A4 baskı HTML'i: araclar/bulten_pdf.js bunu PDF'e çevirir
    os.makedirs("araclar/bulten-baski", exist_ok=True)
    n = len(meta["parcalar"])
    sayfalar = "".join('<div class="s"><div class="ust"><div>%s</div><div class="ub"><span>AYLIK BÜLTEN</span><b>%s</b><i>%d / %d</i></div></div><div class="ic">\n%s\n</div><div class="alt">%s</div></div>'
                       % (BT_LOGO, meta["ad"], i + 1, n, p, BT_ALT) for i, p in enumerate(meta["parcalar"]))
    open("araclar/bulten-baski/%s.html" % meta["ay"], "w", encoding="utf-8").write(
        '<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>SNS Aylık Bülten %s</title><style>%s</style></head><body>%s</body></html>\n'
        % (meta["ad"], BT_BASKI_CSS, sayfalar))
def bt_sayfa(yol, baslik, aciklama, ic, kimlik):
    govde = (re.sub(r'<div class="sayfa"[^>]*>', '<div class="sayfa" id="%s">' % kimlik, yz_ust, count=1)
             + '\n<article class="yz bt">' + ic + '</article>\n' + yz_alt)
    sayfa = (bas_yap(yol, baslik, aciklama) + govde_on + "<style>%s%s</style>\n" % (YZ_CSS, BT_CSS) + govde + "\n"
             + "".join("<script>%s</script>\n" % x for x in [yeni_yonlendirme, canli_js, menu_js]) + "</body>\n</html>\n")
    hedef = yol.strip("/") + "/index.html"
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    open(hedef, "w", encoding="utf-8").write(sayfa)
    uretilen.append((hedef, yol, len(sayfa))); ek_adresler.append(yol)
def bt_pdf_bag(b, sinif="bt-ikinci"):
    return ('<a class="%s" href="%s" download>PDF olarak indir</a>' % (sinif, b["pdf"])) if os.path.exists(b["pdf"].lstrip("/")) else ""
for i, b in enumerate(bultenler):
    yeni = bultenler[i - 1] if i > 0 else None; eski = bultenler[i + 1] if i + 1 < len(bultenler) else None
    tablolu = "\n".join(b["parcalar"]).replace("<table>", '<div class="bt-tablo" tabindex="0" role="region" aria-label="Tablo"><table>').replace("</table>", "</table></div>")
    gezin = ('<nav class="bt-gezin" aria-label="Diğer bültenler">'
             + ('<a href="%s"><small>← Önceki bülten</small>%s</a>' % (eski["yol"], eski["ad"]) if eski else "<span></span>")
             + ('<a href="%s" style="text-align:right"><small>Sonraki bülten →</small>%s</a>' % (yeni["yol"], yeni["ad"]) if yeni else '<a href="/bulten/" style="text-align:right"><small>Arşiv</small>Tüm bültenler</a>')
             + '</nav>')
    ic = ('<p class="yz-yol"><a href="/">Ana sayfa</a> › <a href="/bulten/">Aylık bülten</a> › %s</p><p class="yz-ust">Aylık bülten</p><h1>%s bülteni</h1>'
          '<p class="yz-meta">Hazırlayan: Serdar Saraç, Serbest Muhasebeci Mali Müşavir%s</p>'
          '<div class="bt-eylem">%s<a class="bt-ikinci" href="/bulten/">Tüm bültenler</a></div>\n<div class="bt-govde">\n%s\n</div>'
          '<p class="bt-son">Bu bülten genel bilgilendirme amacıyla hazırlanmıştır; mali veya hukuki görüş niteliği taşımaz. Tarih ve tutarlar bültenin hazırlandığı aydaki mevzuata göredir.</p>%s'
          % (b["ad"], b["ad"], ((" · İlk yayın: %s" % b["yayin"]) if b.get("yayin") else "") + ((" · Düzeltme: %s" % b["duzeltme"]) if b.get("duzeltme") else ""), bt_pdf_bag(b, "yz-dugme"), tablolu, gezin))
    bt_sayfa(b["yol"], "%s aylık bülteni: vergi takvimi ve önemli gelişmeler · SNS Danışmanlık" % b["ad"], b["ozet"], ic, "bulten-" + b["ay"])
if bultenler:
    s0 = bultenler[0]
    one = ('<a class="bt-one" href="%s"><small>Son bülten · yeni</small><h2>%s</h2><ul>%s</ul><span class="yz-dugme">Bülteni oku →</span></a>'
           % (s0["yol"], s0["ad"], "".join("<li>%s</li>" % x for x in s0.get("basliklar", []))))
    arsiv, son_yil = "", None
    for b in bultenler:
        y = b["ay"][:4]
        if y != son_yil:
            arsiv += ("</ul>" if son_yil else "") + '<p class="bt-yil">%s</p><ul class="bt-liste">' % y; son_yil = y
        arsiv += '<li><a class="bt-ad" href="%s">%s</a><span>%s</span>%s</li>' % (b["yol"], b["ad"], esc(b["ozet"]), bt_pdf_bag(b, "bt-pdf"))
    arsiv += "</ul>"
    ic = ('<p class="yz-yol"><a href="/">Ana sayfa</a> › Aylık bülten</p><p class="yz-ust">Gündem</p><h1>Aylık bülten</h1>'
          '<p class="yz-meta">Her ayın başında: vergi ve SGK takvimi, geçerli tutarlar ve ayın öne çıkan düzenlemeleri</p>'
          + one + '<section class="bt-arsiv" aria-labelledby="bt-arsiv-b"><h2 id="bt-arsiv-b">Tüm bültenler</h2>' + arsiv + '</section>')
    bt_sayfa("/bulten/", "Aylık bülten: vergi takvimi ve mevzuat özeti · SNS Danışmanlık",
             "SNS Danışmanlık aylık bülteni: ayın vergi ve SGK takvimi, geçerli tutarlar ve öne çıkan mevzuat değişiklikleri; en güncelden geriye arşiv.", one and ic, "bulten")

# --- Yabancı dil sayfaları (kaynak/en/*.html, kaynak/ar/*.html) ---
# Her kaynak dosya: <!--META {"yol": "/en/...", "tr": "/turkce-karsiligi/", "baslik": ..., "aciklama": ..., "tur": "sayfa"|"yazi"} --> + gövde
DILLER = {
    "en": {"ad": "English", "kisa": "EN", "dir": "ltr", "locale": "en_US",
           "unvan": "Certified Public Accountant", "unvan_ust": "Certified Public Accountant (SMMM, Türkiye)",
           "menu": [("Services", "/en/services/"), ("International", "/en/international/"), ("About", "/en/about/"), ("Calculators <span class=\"dl-tr\">(Turkish)</span>", "/hesaplama-merkezi/")],
           "iletisim": ("Contact", "/en/contact/"), "menu_ad": "Main menu", "atla": "Skip to content",
           "yaz_meta": "Serdar Saraç, Certified Public Accountant · Last updated: %s", "kisaca": "In brief",
           "dayanak": "Legal basis", "yazi_not": "This article is for general information only. Legislation may change; specific cases should be assessed under the legislation in force at the time.",
           "alt": [("Office holder", "Serdar Saraç<br/>Certified Public Accountant (<span lang=\"tr\">SMMM</span>, Türkiye · <span lang=\"tr\">Serbest Muhasebeci Mali Müşavir</span>)"),
                   ("Registered office", "<span lang=\"tr\">Serdar Saraç Serbest Muhasebeci Mali Müşavir Bürosu</span><br/>Office reg. no 27853 · Trade name used: <span lang=\"tr\">SNS Danışmanlık</span>"),
                   ("Professional chamber", "Istanbul Chamber of Certified Public Accountants (<span lang=\"tr\">İSMMMO</span>)<br/>Reg. no 60446 · Licence no 342135321<br/>Licence date: 05.03.2024"),
                   ("Languages", "Turkish · English"),
                   ("Address", "<span lang=\"tr\">Hamidiye Mah., Girne Cad. Çelik Özer İş Merkezi No: 49/1 İç Kapı No: 2, 34408 Kağıthane / İstanbul</span>, Türkiye"),
                   ("Contact", "<a href=\"%s\" target=\"_blank\" rel=\"noopener\">WhatsApp</a><br/>" % iletisim_wa.baglanti("en") + "serdar.sarac@snsdanismanlik.com.tr<br/>info@snsdanismanlik.com.tr")],
           "alt_link": [("Privacy &amp; cookies", "/en/privacy/"), ("Accessibility (in Turkish)", "/erisilebilirlik/"),
                        ("LinkedIn", "https://www.linkedin.com/in/serdar-sara%C3%A7-3660466a/"), ("X", "https://x.com/SerdarSaracSMMM"), ("Instagram", "https://www.instagram.com/serdar.sarac2026/"), ("Facebook", "https://www.facebook.com/serdarsaracsmmm")]},
    "ar": {"ad": "العربية", "kisa": "AR", "dir": "rtl", "locale": "ar_AR",
           "unvan": "محاسب قانوني معتمد", "unvan_ust": "محاسب قانوني معتمد (SMMM، تركيا)",
           "menu": [("الخدمات", "/ar/services/"), ("التجارة الدولية", "/ar/international/"), ("من نحن", "/ar/about/"), ("مركز الحسابات <span class=\"dl-tr\">(بالتركية)</span>", "/hesaplama-merkezi/")],
           "iletisim": ("اتصل بنا", "/ar/contact/"), "menu_ad": "القائمة الرئيسية", "atla": "انتقل إلى المحتوى",
           "yaz_meta": "سردار سراج، محاسب قانوني معتمد · آخر تحديث: %s", "kisaca": "باختصار",
           "dayanak": "السند القانوني", "yazi_not": "هذا المقال لأغراض المعلومات العامة فقط. قد تتغير التشريعات، لذا يجب تقييم كل حالة بعينها وفق التشريعات السارية وقت التقييم.",
           "alt": [("صاحب المكتب", "سردار سراج (<span lang=\"tr\">Serdar Saraç</span>)<br/>محاسب قانوني معتمد في تركيا (<span lang=\"tr\" dir=\"ltr\">Serbest Muhasebeci Mali Müşavir</span>)"),
                   ("الاسم الرسمي للمكتب", "<span lang=\"tr\" dir=\"ltr\">Serdar Saraç Serbest Muhasebeci Mali Müşavir Bürosu</span><br/>رقم تسجيل المكتب 27853 · الاسم المستخدم: <span lang=\"tr\" dir=\"ltr\">SNS Danışmanlık</span>"),
                   ("الغرفة المهنية", "غرفة المحاسبين القانونيين المعتمدين في إسطنبول (<span lang=\"tr\">İSMMMO</span>)<br/>رقم التسجيل 60446 · رقم الترخيص 342135321<br/>تاريخ الترخيص: 05.03.2024"),
                   ("لغات العمل", "التركية · الإنجليزية"),
                   ("العنوان", "<span lang=\"tr\" dir=\"ltr\">Hamidiye Mah., Girne Cad. Çelik Özer İş Merkezi No: 49/1 İç Kapı No: 2, 34408 Kağıthane / İstanbul</span>، تركيا"),
                   ("التواصل", "<a href=\"%s\" target=\"_blank\" rel=\"noopener\">واتساب</a><br/>" % iletisim_wa.baglanti("ar") + "<span dir=\"ltr\">serdar.sarac@snsdanismanlik.com.tr</span><br/><span dir=\"ltr\">info@snsdanismanlik.com.tr</span>")],
           "alt_link": [("الخصوصية وملفات تعريف الارتباط", "/ar/privacy/"), ("إمكانية الوصول (بالتركية)", "/erisilebilirlik/"),
                        ("LinkedIn", "https://www.linkedin.com/in/serdar-sara%C3%A7-3660466a/"), ("X", "https://x.com/SerdarSaracSMMM"), ("Instagram", "https://www.instagram.com/serdar.sarac2026/"), ("Facebook", "https://www.facebook.com/serdarsaracsmmm")]},
    "fa": {"ad": "فارسی", "kisa": "FA", "dir": "rtl", "locale": "fa_IR",
           "unvan": "حسابدار رسمی و مشاور مالی", "unvan_ust": "حسابدار رسمی و مشاور مالی (SMMM، ترکیه)",
           "menu": [("خدمات", "/fa/services/"), ("تجارت بین‌المللی", "/fa/international/"), ("درباره ما", "/fa/about/"), ("مرکز محاسبات <span class=\"dl-tr\">(به ترکی)</span>", "/hesaplama-merkezi/")],
           "iletisim": ("تماس با ما", "/fa/contact/"), "menu_ad": "منوی اصلی", "atla": "رفتن به محتوا",
           "yaz_meta": "سردار ساراچ، حسابدار رسمی و مشاور مالی · آخرین به‌روزرسانی: %s", "kisaca": "به طور خلاصه",
           "dayanak": "مبنای قانونی", "yazi_not": "این مطلب صرفاً جنبه اطلاع‌رسانی عمومی دارد. مقررات ممکن است تغییر کند؛ بنابراین هر مورد مشخص باید بر اساس مقررات جاری بررسی شود.",
           "alt": [("مدیر دفتر", "سردار ساراچ (<span lang=\"tr\">Serdar Saraç</span>)<br/>حسابدار رسمی و مشاور مالی ترکیه (<span lang=\"tr\" dir=\"ltr\">Serbest Muhasebeci Mali Müşavir</span>)"),
                   ("نام رسمی دفتر", "<span lang=\"tr\" dir=\"ltr\">Serdar Saraç Serbest Muhasebeci Mali Müşavir Bürosu</span><br/>شماره ثبت دفتر 27853 · نام مورد استفاده: <span lang=\"tr\" dir=\"ltr\">SNS Danışmanlık</span>"),
                   ("کانون حرفه‌ای", "کانون حسابداران رسمی و مشاوران مالی استانبول (<span lang=\"tr\">İSMMMO</span>)<br/>شماره عضویت 60446 · شماره پروانه 342135321<br/>تاریخ پروانه: 05.03.2024"),
                   ("زبان‌های کاری", "ترکی · انگلیسی"),
                   ("نشانی", "<span lang=\"tr\" dir=\"ltr\">Hamidiye Mah., Girne Cad. Çelik Özer İş Merkezi No: 49/1 İç Kapı No: 2, 34408 Kağıthane / İstanbul</span>، ترکیه"),
                   ("تماس", "<a href=\"%s\" target=\"_blank\" rel=\"noopener\">واتس‌اپ</a><br/>" % iletisim_wa.baglanti("fa") + "<span dir=\"ltr\">serdar.sarac@snsdanismanlik.com.tr</span><br/><span dir=\"ltr\">info@snsdanismanlik.com.tr</span>")],
           "alt_link": [("حریم خصوصی و کوکی‌ها", "/fa/privacy/"), ("دسترس‌پذیری (به ترکی)", "/erisilebilirlik/"),
                        ("LinkedIn", "https://www.linkedin.com/in/serdar-sara%C3%A7-3660466a/"), ("X", "https://x.com/SerdarSaracSMMM"), ("Instagram", "https://www.instagram.com/serdar.sarac2026/"), ("Facebook", "https://www.facebook.com/serdarsaracsmmm")]},
}
DIL_CSS = (".dl{background:#F4F4F2;color:#2B2F33;font-family:Manrope,sans-serif;min-height:100vh}"
           ".dl-ust{max-width:1248px;margin:0 auto;padding:28px 24px;display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between}"
           ".dl-logo{display:flex;align-items:center;gap:16px;text-decoration:none;color:#2B2F33}"
           ".dl-logo b{display:block;font:400 22px/1.2 Fraunces,serif}.dl-logo small{display:block;margin-top:4px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#4A5056}"
           ".dl-menu{display:flex;flex-wrap:wrap;align-items:center;gap:12px 30px;font-size:14px;letter-spacing:.08em;text-transform:uppercase}.dl-tr{text-transform:none;letter-spacing:0;font-size:.86em;color:#666C72}"
           ".dl-menu a{color:#2F3437;text-decoration:none}.dl-menu a[aria-current]{color:#2B2F33;border-bottom:1px solid #1FA86D;padding-bottom:3px}"
           ".dl-menu a.dl-ilet{border:1px solid #1FA86D;padding:12px 22px;color:#2B2F33}"
           ".dl-dil{display:flex;gap:10px;color:#666C72}.dl-dil a{color:#666C72}.dl-dil b{color:#2B2F33;font-weight:600}"
           ".dl-w{max-width:1248px;margin:0 auto;padding:0 24px}"
           ".dl-hero{border-top:1px solid #E1E4DE;padding:72px 0 56px;background:radial-gradient(circle 300px at 76% 40%,rgba(61,220,151,.30),rgba(61,220,151,0) 100%),radial-gradient(circle 220px at 58% 85%,rgba(31,168,109,.12),rgba(31,168,109,0) 100%)}"
           ".dl-ey{margin:0;font-size:13px;letter-spacing:.26em;text-transform:uppercase;color:#2B2F33;border-left:3px solid #1FA86D;padding-left:10px}"
           ".dl h1{margin:22px 0 0;max-width:22ch;font:300 clamp(40px,5.2vw,72px)/1.08 Fraunces,serif;letter-spacing:-.015em;text-wrap:balance}"
           ".dl h2,.dl h3,.yz h1{text-wrap:balance}"
           ".dl-lead{margin:28px 0 0;max-width:680px;font-size:19px;line-height:1.7;color:#4A5056}"
           ".dl-cta{margin-top:36px;display:flex;flex-wrap:wrap;gap:18px;align-items:center;font-size:16px;color:#4A5056}"
           ".dl-btn{background:#3DDC97;color:#14281E;border-radius:999px;padding:18px 30px;text-decoration:none;font-weight:600;letter-spacing:.03em}.dl-btn:hover{background:#1FA86D;color:#FFF}"
           ".dl-sec{padding-top:96px}.dl-sec>.dl-ey{margin-bottom:0}"
           ".dl h2{margin:16px 0 0;font:400 clamp(30px,3.6vw,44px)/1.15 Fraunces,serif}"
           ".dl-p{margin:18px 0 0;max-width:760px;font-size:17px;line-height:1.75;color:#3A3F44}"
           ".dl-grid{margin-top:40px;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,260px),1fr));border-top:1px solid #E1E4DE;border-left:1px solid #E1E4DE}"
           ".dl-grid.dl-g3{grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr))}"
           ".dl-card{background:#FFF;padding:30px 28px;border-right:1px solid #E1E4DE;border-bottom:1px solid #E1E4DE}.dl-card h3{margin:0 0 12px;font:500 22px/1.3 Fraunces,serif}"
           ".dl-no{margin:0 0 10px;font:13px 'JetBrains Mono',monospace;color:#2B2F33}"
           ".dl-card ul{margin:0;padding-left:18px;font-size:15.5px;line-height:1.85;color:#3A3F44}.dl-card p{margin:0;font-size:15.5px;line-height:1.7;color:#3A3F44}"
           ".dl-card a{color:#157A4F}.dl-kucuk{margin:20px 0 0;font-size:14px;line-height:1.6;color:#5F656B}"
           ".dl-tl{margin:24px 0 0;padding:0;list-style:none;border-top:1px solid #E1E4DE}.dl-tl li{display:flex;flex-wrap:wrap;gap:4px 24px;padding:14px 0;border-bottom:1px solid #E1E4DE;font-size:16px}"
           ".dl-tl b{flex:0 0 120px;font:600 14px 'JetBrains Mono',monospace;color:#157A4F}.dl-tl span{flex:1 1 280px}"
           ".dl-bilgi{margin-top:48px;border:1px solid #E1E4DE;border-radius:14px;padding:28px 32px;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px 32px;font-size:15px;line-height:1.6;color:#2F3437}"
           ".dl-bilgi p{margin:0}.dl-bilgi p:first-child{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:#666C72}.dl-bilgi p+p{margin-top:4px}"
           ".dl-alt{max-width:1248px;margin:0 auto;padding:40px 24px 48px;display:flex;flex-wrap:wrap;gap:16px 32px;justify-content:space-between;font-size:14px;color:#666C72}"
           ".dl-alt a{color:#666C72}.dl-alt span{display:flex;flex-wrap:wrap;gap:24px}"
           ".dl table{border-collapse:collapse;width:100%;font-size:15.5px}.dl td,.dl th{text-align:start;padding:10px 12px;border-bottom:1px solid #E1E4DE}"
           "@media(max-width:700px){.dl-hero{padding:48px 0 40px}.dl-sec{padding-top:64px}.dl-card{padding:24px 20px}}"
           # Arapça: sağdan sola, Noto Naskh Arabic; büyük harf ve harf aralığı Arapçada kullanılmaz
           "[dir=rtl] .dl,[dir=rtl].dl{font-family:'Noto Naskh Arabic',Manrope,serif}"
           "[dir=rtl] .dl-menu,[dir=rtl] .dl-ey,[dir=rtl] .dl-logo small,[dir=rtl] .dl-bilgi p:first-child{letter-spacing:0;text-transform:none}"
           "[dir=rtl] .dl-menu{font-size:16px}[dir=rtl] .dl-ey{font-size:15px;border-left:0;padding-left:0;border-right:3px solid #1FA86D;padding-right:10px}"
           "[dir=rtl] h1,[dir=rtl] h2,[dir=rtl] h3{font-family:'Noto Naskh Arabic',serif!important;font-weight:600!important;letter-spacing:0}"
           "[dir=rtl] .dl h1{line-height:1.35}[dir=rtl] .dl h2{line-height:1.4}[dir=rtl] .dl-lead,[dir=rtl] .dl-p{line-height:1.9}"
           "[dir=rtl] .dl-card ul{padding-left:0;padding-right:18px}[dir=rtl] .dl-logo b,[dir=rtl] [lang=tr],[dir=rtl] [lang=en]{font-family:Manrope,sans-serif}"
           "[dir=rtl] .dl-logo b{font-family:Fraunces,serif}"
           "[dir=rtl] .yz{font-family:'Noto Naskh Arabic',serif}[dir=rtl] .yz p{line-height:1.95}[dir=rtl] .yz ul,[dir=rtl] .yz ol{padding-left:0;padding-right:22px}"
           "[dir=rtl] .yz blockquote{border-left:0;padding:4px 22px 4px 0;border-right:2px solid #1FA86D;font-family:'Noto Naskh Arabic',serif}"
           "[dir=rtl] .yz-ust{letter-spacing:0;text-transform:none;font-size:15px;border-left:0;padding-left:0;border-right:3px solid #1FA86D;padding-right:10px}"
           "[dir=rtl] .yz-kisaca{border-left:1px solid #E1E4DE;border-right:4px solid #1FA86D}[dir=rtl] .yz-kisaca h2{letter-spacing:0;text-transform:none;font-size:15px}"
           "[dir=rtl] .yz-kisaca ul{padding-left:0;padding-right:20px}[dir=rtl] .dl-tl b[dir=ltr]{text-align:right}")
LOGO_SVG = ('<svg aria-hidden="true" height="40" style="flex:none" viewBox="8 10 80 76" width="40"><rect fill="#1FA86D" height="10" width="80" x="8" y="10"></rect>'
            '<rect fill="#1FA86D" height="38" width="10" x="8" y="10"></rect><rect fill="#2B2F33" height="10" width="80" x="8" y="43"></rect>'
            '<rect fill="#1FA86D" height="38" width="10" x="78" y="48"></rect><rect fill="#1FA86D" height="10" width="80" x="8" y="76"></rect></svg>')
DIL_ESLES = {}   # Türkçe adres -> {dil: adres}; hreflang ve dil seçici için
dil_sayfalar = []
for dil, D in DILLER.items():
    for dosya in sorted(glob.glob("kaynak/%s/*.html" % dil) + glob.glob("kaynak/%s/yazilar/*.html" % dil)):
        metin = open(dosya, encoding="utf-8").read()
        m = re.match(r"<!--META (\{.*?\}) -->\n", metin, re.S)
        meta = json.loads(m.group(1)); meta["icerik"] = metin[m.end():]; meta["dil"] = dil
        dil_sayfalar.append(meta)
        if meta.get("tr"):
            DIL_ESLES.setdefault(meta["tr"], {})[dil] = meta["yol"]
def hreflang(tr_yol, diller):
    h = '<link rel="alternate" hreflang="tr" href="%s%s">\n' % (ALAN, tr_yol)
    h += "".join('<link rel="alternate" hreflang="%s" href="%s%s">\n' % (d, ALAN, y) for d, y in sorted(diller.items()))
    return h + '<link rel="alternate" hreflang="x-default" href="%s%s">\n' % (ALAN, tr_yol)
for meta in dil_sayfalar:
    dil, D, yol = meta["dil"], DILLER[meta["dil"]], meta["yol"]
    tr_yol = meta.get("tr") or "/"
    menu = "".join('<a href="%s"%s>%s</a>' % (y, (' hreflang="tr"' if y.startswith("/hesaplama-merkezi/") else "") + (' aria-current="page"' if yol.startswith(y) else ""), ad) for ad, y in D["menu"])
    karsilik = DIL_ESLES.get(tr_yol, {}) if meta.get("tr") else {}
    secici = '<a href="%s" lang="tr" hreflang="tr" aria-label="TR – Türkçe">TR</a>' % tr_yol + "".join(
        ('<b aria-current="true" lang="%s">%s</b>' % (d, DILLER[d]["kisa"])) if d == dil else
        ('<a href="%s" lang="%s" hreflang="%s" aria-label="%s – %s">%s</a>' % (karsilik.get(d, "/%s/" % d), d, d, DILLER[d]["kisa"], DILLER[d]["ad"], DILLER[d]["kisa"]))
        for d in DILLER)
    ust = ('<div class="sayfa" id="%s"><div class="dl" dir="%s">\n<header class="dl-ust">\n<a class="dl-logo" href="/%s/">%s<span><b lang="tr">SNS Danışmanlık</b><small>Serdar Saraç · %s</small></span></a>\n'
           '<nav class="dl-menu" aria-label="%s">%s<span class="dl-dil">%s</span>'
           '<a class="dl-ilet" href="%s"%s>%s</a></nav>\n</header>\n'
           % ("%s-%s" % (dil, yol.strip("/").replace("/", "-") or "ana"), D["dir"], dil, LOGO_SVG, D["unvan_ust"], D["menu_ad"], menu, secici,
              D["iletisim"][1], ' aria-current="page"' if yol == D["iletisim"][1] else "", D["iletisim"][0]))
    alt = ('<section class="dl-w"><div class="dl-bilgi">' + "".join('<div><p>%s</p><p>%s</p></div>' % x for x in D["alt"]) + '</div></section>\n'
           '<footer class="dl-alt"><span>© 2026 <span lang="tr">SNS Danışmanlık</span></span><span>'
           + "".join('<a href="%s">%s</a>' % (y, ad) for ad, y in D["alt_link"]) + '</span></footer>\n</div></div>')
    icerik = meta["icerik"]
    ek_bas = hreflang(tr_yol, DIL_ESLES.get(tr_yol, {dil: yol})) if meta.get("tr") else ""
    if meta.get("tur") == "yazi":
        kaynak = re.search(r"<!--KAYNAK (.*?) -->", icerik, re.S)
        icerik = re.sub(r"<!--KAYNAK .*? -->", "", icerik, flags=re.S).strip()
        kis = ('<section class="yz-kisaca" aria-labelledby="yz-kisaca-b"><h2 id="yz-kisaca-b">%s</h2><ul>' % D["kisaca"]
               + "".join("<li>%s</li>" % x for x in meta["kisaca"]) + "</ul></section>\n") if meta.get("kisaca") else ""
        icerik = ('<article class="yz"><p class="yz-ust">%s</p><h1>%s</h1><p class="yz-meta">%s</p>\n%s%s\n'
                  % (meta["kategori"], meta["baslik"], D["yaz_meta"] % meta["guncelleme"], kis, icerik)
                  + ('<p class="yz-dayanak"><b>%s:</b> %s</p>' % (D["dayanak"], kaynak.group(1).strip()) if kaynak else "")
                  + '<p class="yz-not">%s</p>' % D["yazi_not"] + yazi_arac_kutu_dil(meta.get("tr"), dil) + '</article>\n')
        tarih_iso = "-".join(reversed(meta["guncelleme"].split(".")))
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": meta["baslik"], "description": meta["aciklama"],
              "dateModified": tarih_iso, "inLanguage": dil, "mainEntityOfPage": ALAN + yol,
              "author": dict(YAZAR_KISI, jobTitle=D["unvan_ust"]), "publisher": dict(YAZAR_KISI, jobTitle=D["unvan_ust"])}
        ek_bas += '<script type="application/ld+json">%s</script>\n' % json.dumps(ld, ensure_ascii=False)
    elif meta.get("buro_kaydi"):
        ek_bas += ISLETME_LD_HTML
    bas = bas_yap(yol, meta["baslik"] + " · SNS Danışmanlık", meta["aciklama"], ek_bas, None, "article" if meta.get("tur") == "yazi" else "website")
    bas = bas.replace('<html lang="tr">', '<html lang="%s" dir="%s">' % (dil, D["dir"]), 1).replace('content="tr_TR"', 'content="%s"' % D["locale"], 1)
    sayfa = (bas + '<a class="atla" href="#icerik">%s</a>\n' % D["atla"] + govde_on + "<style>%s%s</style>\n" % (DIL_CSS, YZ_CSS)
             + ust + icerik + "\n" + alt + "\n</body>\n</html>\n")
    hedef = yol.strip("/") + "/index.html"
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    open(hedef, "w", encoding="utf-8").write(sayfa)
    uretilen.append((hedef, yol, len(sayfa))); ek_adresler.append(yol)

# --- Son işlem: menü etiketleri ve kur bandı sunucu tarafında hazır gelsin (sayfa yüklenirken kayma olmasın) ---
MENU_ETIKET = dict(re.findall(r"'([^']+)':\{t:'([^']+)'", menu_js))
try:
    KUR = json.load(open("kurlar.json", encoding="utf-8"))
except Exception:
    KUR = {}
def tr4(x):
    return ("%.4f" % float(x)).replace(".", ",")
def kur_bandi(html):
    K = KUR.get("kurlar") or {}
    if not K.get("USD"):
        return html
    html = re.sub(r'(<span data-kod="([A-Z]{3})">\2 <strong[^>]*>)–(</strong>)',
                  lambda m: m.group(1) + (tr4(K[m.group(2)]) if m.group(2) in K else "–") + m.group(3), html)
    P = KUR.get("parite") or {}
    try:
        eu = P.get("EUR/USD") or float(K["EUR"]) / float(K["USD"]); gu = P.get("GBP/USD") or float(K["GBP"]) / float(K["USD"])
        L = [("EUR/USD", eu), ("GBP/USD", gu), ("EUR/GBP", P.get("EUR/GBP") or eu / gu), ("USD/QAR", P.get("USD/QAR") or float(K["USD"]) / float(K["QAR"]))]
    except Exception:
        return html
    par = ('<span class="kur-parite" style="margin-left:auto;display:flex;gap:18px;flex-wrap:nowrap;white-space:nowrap;color:#C9CDD0" title="Çapraz kurlar (TCMB)">'
           '<span style="color:#3DDC97;font-weight:600;letter-spacing:.04em">Parite</span>'
           + "".join('<span>%s <strong style="color:#FFFFFF;font-weight:600">%s</strong></span>' % (a, tr4(v)) for a, v in L) + '</span>\n')
    return re.sub(r'<span style="margin-left: auto; color: #B9BEC2" class="kur-tarih">TCMB</span>',
                  par + '<span style="margin-left: 0; color: #B9BEC2" class="kur-tarih">TCMB · %s</span>' % KUR.get("tarih", ""), html)
def menu_etiket(html):
    def nav(m):
        return re.sub(r'<a href="([^"]+)" style="([^"]*)">([^<]*)</a>',
                      lambda a: '<a class="mm-on" href="%s" style="%s">%s</a>' % (a.group(1), a.group(2), MENU_ETIKET[a.group(1)]) if a.group(1) in MENU_ETIKET else a.group(0), m.group(0))
    return re.sub(r'<nav aria-label="Ana menü".*?</nav>', nav, html, flags=re.S)

# erişilebilirlik: İngilizce terimler ekran okuyucuda İngilizce telaffuzla okunsun (yalnız görünen metin düğümleri)
EN_TERIM = ["Commercial Invoice", "Proforma Invoice", "Packing List", "packing list", "Origin Declaration", "Incoterms", "Cash Flow", "Notify"]
_EN_RE = re.compile(r"\b(" + "|".join(re.escape(x) for x in sorted(EN_TERIM, key=len, reverse=True)) + r")\b")
_ATLA = ("script", "style", "title", "option", "textarea", "head", "svg")
# Metricool: sosyal medya + site ziyaret raporu (çerezsiz). IP saklama: sözleşme 16.2.1'e göre en fazla 36 saat; yardım sayfası farklı beyan eder (SNS-3568-R04/R05 B017)
# SNS-3568-R05-11: iki ölçüm aracı derlemede bağımsız açılıp kapatılabilir.
# SNS-3568-RC02: varsayılan KAPALI. Kur botu dahil ortam değişkeni verilmeyen her derleme ölçüm kodu eklemez.
#   SNS_METRICOOL=1   → Metricool web takibi eklenir
#   SNS_CLOUDFLARE=1  → Cloudflare Web Analytics eklenir
# Açmadan önce gizlilik ve çerez metinleri (dört dil) yeniden düzenlenmelidir; metinler şu an ölçüm aracı olmadığını söyler.
ANALITIK_METRICOOL = os.environ.get("SNS_METRICOOL", "0").strip() == "1"
ANALITIK_CLOUDFLARE = os.environ.get("SNS_CLOUDFLARE", "0").strip() == "1"
SAYMA = '<script>(function(){var k="sns-sayma",m=/[?&]sayma=([01])/.exec(location.search);try{if(m){m[1]==="1"?localStorage.setItem(k,"1"):localStorage.removeItem(k)}}catch(e){}})();</script>'
# Ölçüm kodları yalnızca snsdanismanlik.com.tr alan adında ve otomasyon tarayıcısı (navigator.webdriver: Playwright/CI testleri) değilken çalışır; localhost ve test trafiği sayılmaz
METRICOOL = """<script>(function(){if(!/(^|\.)snsdanismanlik\.com\.tr$/.test(location.hostname)||navigator.webdriver)return;try{if(localStorage.getItem("sns-sayma")==="1")return}catch(e){}var s=document.createElement("script");s.src="https://tracker.metricool.com/resources/be.js";s.async=true;s.onload=function(){try{beTracker.t({hash:"de2276775d9301ec198b5cbb857b9904"})}catch(e){}};document.head.appendChild(s)})();</script>\n"""
# "Beni sayma": büro cihazlarında adrese ?sayma=1 eklenip bir kez açılınca o tarayıcının ziyaretleri istatistiğe girmez (?sayma=0 geri alır)
CF_ANALIZ = """<script>(function(){var k="sns-sayma",m=/[?&]sayma=([01])/.exec(location.search);try{if(m){m[1]==="1"?localStorage.setItem(k,"1"):localStorage.removeItem(k)}if(localStorage.getItem(k)==="1")return}catch(e){}
if(!/(^|\.)snsdanismanlik\.com\.tr$/.test(location.hostname)||navigator.webdriver)return;var s=document.createElement("script");s.defer=true;s.src="https://static.cloudflareinsights.com/beacon.min.js";s.setAttribute("data-cf-beacon",'{"token": "5aa168602cf0464588b7ead2a05a12a6"}');document.body.appendChild(s)})();</script>\n"""
def ingilizce_isaretle(html):
    parca = re.split(r"(<[^>]+>)", html); ic = []; out = []
    for p in parca:
        if p.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", p)
            if m and m.group(2).lower() in _ATLA and not p.endswith("/>"):
                if m.group(1): 
                    if ic and ic[-1] == m.group(2).lower(): ic.pop()
                else: ic.append(m.group(2).lower())
            out.append(p)
        elif ic or not p.strip():
            out.append(p)
        else:
            out.append(_EN_RE.sub(r'<span lang="en">\1</span>', p))
    return "".join(out)
RH_CSS = (".rh-bant{display:flex;align-items:center;flex-wrap:wrap;gap:6px 12px;border:1px solid #1FA86D;padding:9px 16px;font-size:14px;line-height:1.3;background:#FFFFFF}"
          ".rh-e{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#157A4F;font-weight:600}"
          ".rh-bant a{color:#2B2F33;text-decoration:none;border-bottom:1px solid #1FA86D}.rh-bant a:hover,.rh-bant a:focus-visible{color:#157A4F}"
          ".rh-n{color:#8A9096}.rh-3{font-weight:600}@media (max-width:640px){.rh-n,.rh-2{display:none}.rh-3{margin-left:6px}.rh-bant{padding:7px 12px}}")
OG_CSS = ("#onemli{padding-top:56px}#onemli .og-ic{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:28px 56px;align-items:end;border-top:3px solid var(--r-koyu,#07402C);padding-top:26px}"
          "#onemli .og-et{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:0 0 14px;font:700 13px/1.3 var(--r-sans,Manrope,sans-serif);letter-spacing:.14em;text-transform:uppercase;color:var(--r-koyu,#07402C)}"
          "#onemli .og-sd{padding:4px 8px;background:var(--r-koyu,#07402C);color:#fff;border-radius:3px;letter-spacing:.12em}"
          "#onemli .og-tar{font-weight:600;letter-spacing:.02em;text-transform:none;color:var(--r-ikincil,#3F4542)}"
          "#onemli h2{margin:0 0 14px;font:700 clamp(28px,3.2vw,44px)/1.12 var(--r-serif,Fraunces,serif);letter-spacing:-.02em;color:var(--r-metin,#121614)}"
          "#onemli h2 a{color:inherit;text-decoration:none}#onemli h2 a:hover{color:var(--r-koyu,#07402C);text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px}"
          "#onemli .og-oz{margin:14px 0 0!important;max-width:62ch;font:500 17px/1.6 var(--r-sans,Manrope,sans-serif);color:var(--r-ikincil,#3F4542)}"
          "#onemli dl{display:grid;grid-template-columns:1fr;margin:0;border-top:1px solid var(--r-cizgi,#CFCABE)}"
          "#onemli dl div{display:flex;flex-direction:row-reverse;justify-content:space-between;align-items:baseline;gap:16px;padding:14px 0;border-bottom:1px solid var(--r-cizgi,#CFCABE)}#onemli dt{font:600 14px/1.35 var(--r-sans,Manrope,sans-serif);color:var(--r-ikincil,#3F4542)}"
          "#onemli dd{margin:0;font:700 clamp(24px,2.5vw,36px)/1.05 var(--r-serif,Fraunces,serif);color:var(--r-koyu,#07402C);letter-spacing:-.015em;white-space:nowrap}"
          "#onemli .og-git{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:6px 28px;margin:0;padding:0 0 4px}"
          "#onemli .og-git a{font:700 15px/1.4 var(--r-sans,Manrope,sans-serif);color:var(--r-koyu,#07402C)}"
          "@media(max-width:860px){#onemli .og-ic{grid-template-columns:1fr;gap:20px}#onemli{padding-top:40px}}"
          "@media(max-width:520px){#onemli dl div{flex-direction:column-reverse;align-items:flex-start;gap:4px}}")


def onemli_blok():
    """Öne çıkarma süresi dolmamış en yeni önemli gelişme; süre dolunca blok çıkmaz (haber arşivde kalır)."""
    bugun = _dt.date.today().isoformat()
    aday = sorted((m_ for m_ in ONEMLI.values() if one_cikan_bitis(m_["onemli"]) >= bugun), key=lambda m_: _iso(m_["onemli"]["yayin"]), reverse=True)
    if not aday:
        return ""
    m_ = aday[0]; o = m_["onemli"]; sd = son_dakika_bitis(o)
    oz = re.split(r"(?<=[^\d])\.\s+", m_["ozet"])
    oz = ". ".join(oz[:2]).rstrip(".") + "."
    return ('<section id="onemli" class="r5-b" aria-labelledby="og-baslik" data-bitis="%s"><style>%s</style><div class="og-ic"><div>'
            '<p class="og-et"><span>Önemli gelişme</span>%s<span class="og-tar">%s · %s</span></p>'
            '<h2 id="og-baslik"><a href="/yazilar/%s/">%s</a></h2><p class="og-oz">%s</p></div>'
            '<dl>%s</dl><p class="og-git"><a href="/yazilar/%s/">Haberin tamamı ve hesaplamalar →</a><a href="/onemli-gelismeler/">Tüm önemli gelişmeler →</a></p></div>'
            "<script>(function(){var d=new Date(),b=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);"
            "var s=document.getElementById('onemli');if(s&&b>s.getAttribute('data-bitis'))s.hidden=true;"
            "document.querySelectorAll('[data-sd-bitis]').forEach(function(e){if(b>e.getAttribute('data-sd-bitis'))e.remove()})})();</script></section>\n"
            % (one_cikan_bitis(o), OG_CSS, ('<span class="og-sd" data-sd-bitis="%s">Son dakika</span>' % sd) if sd and sd >= bugun else "",
               esc(o["kategori"]), o["yayin"], m_["slug"], esc(m_["baslik"]), esc(oz),
               "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(e), esc(d)) for d, e in o.get("rakamlar", [])[:3]), m_["slug"]))


import ui_a1plus
import yazi_tipleri
import ui_signature
import ui_premium
print("ölçüm araçları: Metricool %s · Cloudflare %s" % ("açık" if ANALITIK_METRICOOL else "KAPALI", "açık" if ANALITIK_CLOUDFLARE else "KAPALI"))
ui_signature.varliklari_yaz()
for h, y, n in uretilen:
    t = open(h, encoding="utf-8").read()
    t2 = menu_etiket(kur_bandi(t))
    t2 = ingilizce_isaretle(t2)
    # ziyaret sayacı: Cloudflare Web Analytics (çerezsiz, kişiyi tanımlamaz)
    if ANALITIK_CLOUDFLARE and "cloudflareinsights" not in t2:
        t2 = t2.replace("</body>", CF_ANALIZ + "</body>", 1)
    elif not ANALITIK_CLOUDFLARE and ANALITIK_METRICOOL and "sns-sayma" not in t2:
        t2 = t2.replace("</body>", SAYMA + "</body>", 1)  # "beni sayma" ayarı Cloudflare kapalıyken de çalışsın
    if ANALITIK_METRICOOL and "tracker.metricool.com" not in t2:
        t2 = t2.replace("</body>", METRICOOL + "</body>", 1)
    # erişilebilirlik: içeriğe geç bağlantısı, kur bandı etiketi, hesap sonuçlarının ekran okuyucuya bildirilmesi
    if 'class="atla"' not in t2:
        t2 = t2.replace("<body>\n", '<body>\n<a class="atla" href="#icerik">İçeriğe geç</a>\n', 1)
    # dil seçici ve hreflang: Türkçe sayfalarda menüdeki boş alana diğer dil bağlantıları
    if not any(h.startswith(d + "/") for d in DILLER):
        karsilik = DIL_ESLES.get(y, {})
        secici = "".join('<a href="%s" lang="%s" hreflang="%s" style="color: #666C72; text-decoration: none" aria-label="%s – %s">%s</a>'
                         % (karsilik.get(d, "/%s/" % d), d, d, DILLER[d]["kisa"], DILLER[d]["ad"], DILLER[d]["kisa"]) for d in DILLER)
        t2 = t2.replace('<span style="display: flex; gap: 12px; color: #666C72"></span>',
                        '<span style="display: flex; gap: 12px; color: #666C72"><b style="color: #2B2F33; font-weight: 600" aria-current="true">TR</b>%s</span>' % secici, 1)
        if karsilik and 'hreflang="x-default"' not in t2:
            t2 = t2.replace("</head>", hreflang(y, karsilik) + "</head>", 1)
    k = t2.find("</header>")
    if k > 0 and 'id="icerik"' not in t2:
        t2 = t2[:k + 9] + '\n<span id="icerik" tabindex="-1"></span>' + t2[k + 9:]
    t2 = t2.replace('<div class="kurdis" style=', '<div class="kurdis" role="region" aria-label="TCMB döviz kurları ve pariteler" style=')
    if h.startswith("hesaplama-merkezi/"):
        t2 = re.sub(r'class="hm-izgara"(?![^>]*aria-live)', 'class="hm-izgara" aria-live="polite"', t2, count=1)
    # SNS-3568-RC01: yazı şablonunda ana içerik bölgesi (tek <main>; "İçeriğe geç" hedefi #icerik korunur)
    if re.search(r'^(yazilar/[^/]+|(en|ar|fa)/articles/[^/]+)/index\.html$', h) and "<main" not in t2:
        ma = t2.find('<article class="yz'); mb = t2.find('</article>', ma)
        if ma > 0 and mb > ma:
            t2 = t2[:ma] + '<main class="yz-ana">\n' + t2[ma:mb + 10] + '\n</main>' + t2[mb + 10:]
    if h.startswith("yazilar/") and h != "yazilar/index.html":
        a = t2.find('<article class="yz">'); b = t2.find('</article>', a)
        # düz <h3> ve yalnız id taşıyan <h3 id="..."> ara başlık olur (içindekiler bağlantıları için); sınıflı h3'ler (SSS soruları) korunur
        t2 = t2[:a] + re.sub(r'<h3((?:\s+id="[^"]*")?)>(.*?)</h3>', r'<h2 class="yz-ara"\1>\2</h2>', t2[a:b], flags=re.S) + t2[b:]
    # erişilebilirlik: kaydırılabilir tablolar klavyeyle odaklanabilsin (axe: scrollable-region-focusable)
    if '<div class="yz-tablo">' in t2:
        m_dil = re.search(r'<html lang="([a-z]+)"', t2)
        etiket = {"en": "Table", "ar": "جدول", "fa": "جدول"}.get(m_dil.group(1) if m_dil else "tr", "Tablo")
        t2 = t2.replace('<div class="yz-tablo">', '<div class="yz-tablo" tabindex="0" role="region" aria-label="%s">' % etiket)
    # Rehberler bağlantısı: Türkçe sayfalarda logo satırının sağında (dar ekranda kısalır)
    if not any(h.startswith(d + "/") for d in DILLER) and 'class="rh-bant"' not in t2:
        mh = re.search(r'(<header[^>]*>\s*<a href="/"[^>]*>.*?</a>)', t2, re.S)
        if mh:
            bant = ('\n<nav class="rh-bant" aria-label="Rehberler"><span class="rh-e">Rehberler</span>'
                    '<a href="/sirket-islemleri-rehberi/">Şirket işlemleri</a><span class="rh-n" aria-hidden="true">·</span>'
                    '<a class="rh-2" href="/yazilar/yabancilarin-turkiyede-sirket-kurmasi/">Yabancılar için şirket kurma</a><span class="rh-n" aria-hidden="true">·</span>'
                    '<a class="rh-3" href="/bulten/">Aylık bülten</a></nav>')
            t2 = t2[:mh.end()] + bant + t2[mh.end():]
            t2 = t2.replace("</head>", "<style>" + RH_CSS + "</style>\n</head>", 1)
    # SSS: data-sss işaretli bölümdeki soru-cevaplardan FAQPage yapılandırılmış verisi
    m = re.search(r"<section[^>]*data-sss[^>]*>(.*?)</section>", t2, re.S)
    if m and '"FAQPage"' not in t2:
        temiz = lambda x: html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
        ciftler = re.findall(r"<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>", m.group(1), re.S)
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": temiz(q), "acceptedAnswer": {"@type": "Answer", "text": temiz(a)}} for q, a in ciftler]}
        t2 = t2.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(ld, ensure_ascii=False), 1)
    # SNS-UI-001 · A1 Plus görsel katmanı (kur ve gündem bantları, ana sayfa giriş görseli, hedef pazar haritası)
    t2 = ui_a1plus.uygula(t2, h, KUR)
    # SNS-UI-008 · yerel yazı tipleri (Google Fonts istekleri kaldırıldı; araclar/yazi_tipleri.py)
    t2 = yazi_tipleri.uygula(t2)
    # SNS-ILETISIM-001 · sağ altta sabit WhatsApp düğmesi (harici hizmet, takip kodu ve çerez yok)
    t2 = iletisim_wa.uygula(t2, h)
    # SNS-UI-010-R03 · Signature tasarım katmanı (PROTOTİP; yalnız taslak/ui010-signature-r03 dalında)
    t2 = ui_signature.uygula(t2, h)
    # SNS-UI-011 · ana sayfada giriş görselinden sonra, SNS Gündem'in üstünde öne çıkan önemli gelişme
    if h == "index.html" and 'id="onemli"' not in t2:
        t2 = t2.replace('<section id="canli"', onemli_blok() + '<section id="canli"', 1)
    # Mali İncelemeler · D Plus (izin listesi boşsa sayfa değişmez)
    t2 = mali_incelemeler.uygula(t2, h, MI_YAZILAR)
    # SNS Premium R02 · Mali Mütalaa (YEREL TASLAK): ortak başlık ve Türkçe ana sayfa görsel katmanı
    t2 = ui_premium.uygula(t2, h, MI_YAZILAR)
    if t2 != t:
        open(h, "w", encoding="utf-8").write(t2)

open("sitemap.xml", "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join("  <url><loc>%s%s</loc>%s</url>\n" % (ALAN, y, ("<lastmod>%s</lastmod>" % HM_TARIH[y]) if y in HM_TARIH else "") for y in [v[0] for v in SAYFALAR.values()] + ek_adresler)
    + "</urlset>\n")
open("robots.txt", "w", encoding="utf-8").write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % ALAN)

# llms.txt: yapay zekâ arama araçlarının siteyi hızlı tanıması için sade özet (llmstxt.org biçimi)
import html
def _baslik_aciklama(y):
    t = open((y.strip("/") + "/index.html") if y != "/" else "index.html", encoding="utf-8").read()
    b = re.search(r"<title>(.*?)</title>", t, re.S).group(1)
    a = re.search(r'<meta name="description" content="(.*?)">', t, re.S).group(1)
    return html.unescape(b).split(" · SNS")[0], html.unescape(a)
_gruplar = [("Ana sayfalar", lambda y: not y.startswith(("/yazilar/", "/hesaplama-merkezi/", "/en/", "/ar/", "/fa/", "/mali-incelemeler/")) or y == "/yazilar/"),
            ("English pages", lambda y: y.startswith("/en/")),
            ("صفحات باللغة العربية (Arabic pages)", lambda y: y.startswith("/ar/")),
            ("صفحات به زبان فارسی (Persian pages)", lambda y: y.startswith("/fa/")),
            ("Yazılar ve okuyucu soruları", lambda y: y.startswith("/yazilar/") and y != "/yazilar/"),
            ("Hesaplama Merkezi", lambda y: y.startswith("/hesaplama-merkezi/"))]
if MI_YAZILAR:
    _gruplar.insert(5, (mali_incelemeler.AD, lambda y: y.startswith("/mali-incelemeler/")))
_tum = [v[0] for v in SAYFALAR.values()] + ek_adresler
_llms = ("# SNS Danışmanlık · Serdar Saraç, Serbest Muhasebeci Mali Müşavir\n\n"
         "> Serdar Saraç Serbest Muhasebeci Mali Müşavir Bürosu (İSMMMO sicil no 60446), Kağıthane / İstanbul. "
         "Muhasebe, vergi, SGK ve bordro, dış ticaret ve şirket işlemleri konularında hizmet verir. "
         "Sitedeki yazılar ve okuyucu soruları genel bilgilendirme amaçlıdır; somut bir olaya ilişkin mesleki görüş yerine geçmez.\n\n"
         "Adres: Hamidiye Mah. Girne Cad. Çelik Özer İş Merkezi No: 49/1 İç Kapı No: 2, 34408 Kağıthane / İstanbul · "
         "E-posta: serdar.sarac@snsdanismanlik.com.tr, info@snsdanismanlik.com.tr · WhatsApp: " + iletisim_wa.TEMEL + "\n")
for _ad, _f in _gruplar:
    _llms += "\n## %s\n\n" % _ad + "".join("- [%s](%s%s): %s\n" % (*_baslik_aciklama(y)[:1], ALAN, y, _baslik_aciklama(y)[1]) for y in _tum if _f(y))
open("llms.txt", "w", encoding="utf-8").write(_llms)

for h, y, n in uretilen:
    print("%-34s %-24s %7d bayt" % (h, y, n))

# Proje belgesi: hesaplama araçlarının formül ve kaynak dökümü (_belgeler/HESAPLAMA-KAYNAKLARI.md; sitede yayınlanmaz)
import subprocess as _sp, sys as _sys
_sp.run([_sys.executable, "araclar/belge_hesap.py"], check=False)
_sp.run([_sys.executable, "araclar/belge_envanter.py"], check=False)
