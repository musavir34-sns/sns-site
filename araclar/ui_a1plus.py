"""SNS-UI-001 · A1 Plus görsel kimliği (derleme son işlemi; araclar/sayfala.py çağırır).

Ne yapar (yalnız görsel katman; metin, başlık, URL, canonical, hreflang ve yapılandırılmış veri değişmez):
- Türkçe sayfalardaki iki satırlı kur bandını tek satır akan finans bandına çevirir; EN/AR/FA sayfalara aynı bandı ekler.
- Menünün altına "SNS Gündem" bandı ekler: başlıklar tarih ve güncellik kontrolünden geçer (GUNDEM_PENCERE, sns:gecerlilik).
- Dört dildeki ana sayfaya A1 Plus giriş görselini, iki bağlantıyı (Hesaplama Merkezi dolu, İletişim çerçeveli),
  hedef pazar haritasını ve logonun tek seferlik açılışını ekler.
Kurlar: yalnız TCMB (kurlar.json). Önceki iş günü verisi ('onceki') yoksa ya da bir kur eksikse değişim gösterilmez.
Hesaplama araçlarının hesap kodlarına dokunmaz.
"""
import datetime as dt, html, json, re
from pathlib import Path

e = html.escape
KOK = Path(__file__).resolve().parent.parent
HARITA_SVG = (KOK / "kaynak/ui/hedef-pazarlar.svg").read_text(encoding="utf-8")
ANA_SAYFA = {"index.html": "tr", "en/index.html": "en", "ar/index.html": "ar", "fa/index.html": "fa"}
# Gündem güncellik penceresi (gün): tarih = yazının dateModified (yoksa datePublished) / duyurunun tarihi
GUNDEM_PENCERE = {"mevzuat": 120, "genel": 365, "duyuru": 30}
MEVZUAT_KONU = {"Gündem", "Mevzuat", "Vergi", "SGK", "Duyuru", "Ticaret"}
# Ülke rehberi hazır oldukça eklenir: {ülke kodu: {dil: adres}}; adres sitede yoksa bağlantı verilmez
REHBER = {"LBY": {"tr": "/yazilar/libyaya-ihracatta-akreditif-ve-tahsilat/"}}

M = {
    "tr": {"menu": "Menü", "et_k": "TCMB", "et": "TCMB döviz alış", "kiyas": "önceki iş günü", "dur": "Kur bandını durdur", "bas": "Kur bandını oynat", "yuk": "yükseliş", "dus": "düşüş",
           "sabit": "değişmedi", "bolge": "TCMB döviz kurları ve pariteler", "eski": "güncel değil", "gundem": "SNS Gündem",
           "gbolge": "SNS Gündem: son yazılar ve mevzuat duyuruları", "tum": "Tümü", "tum_url": "/yazilar/", "onc": "Önceki başlık", "son": "Sonraki başlık",
           "gdur": "Başlıkları durdur", "gbas": "Başlıkları oynat", "hesap": "Hesaplama Merkezi", "hesap_dil": "",
           "hb": "Hedef pazarlar", "hb_alt": "Türkiye merkezli dış ticaret danışmanlığı",
           "hb_not": "Harita, büronun dış ticaret danışmanlığında odaklandığı pazarları gösterir; ofis, şube veya temsilcilik anlamı taşımaz. İşlemler İstanbul'daki bürodan yürütülür. Ülke rehberi hazırlanan pazarlar bağlantılıdır.",
           "harita_b": "Türkiye merkezli hedef pazarlar", "rehber": "rehber"},
    "en": {"menu": "Menu", "et_k": "CBRT", "et": "CBRT buying rates", "kiyas": "previous business day", "dur": "Pause rates ticker", "bas": "Play rates ticker", "yuk": "up", "dus": "down",
           "sabit": "unchanged", "bolge": "CBRT exchange rates and cross rates", "eski": "not current", "gundem": "SNS Updates",
           "gbolge": "SNS Updates: latest articles", "tum": "All", "tum_url": "/en/", "onc": "Previous headline", "son": "Next headline",
           "gdur": "Pause headlines", "gbas": "Play headlines", "hesap": "Calculation Centre", "hesap_dil": " (Turkish)",
           "hb": "Target markets", "hb_alt": "Türkiye-centred foreign-trade advisory",
           "hb_not": "The map shows the markets on which the office's foreign-trade advisory focuses; it does not indicate offices, branches or representation. Work is carried out from the office in Istanbul.",
           "harita_b": "Target markets centred on Türkiye", "rehber": "guide"},
    "ar": {"menu": "القائمة", "et_k": "المركزي التركي", "et": "المركزي التركي · شراء", "kiyas": "يوم العمل السابق", "dur": "إيقاف شريط الأسعار", "bas": "تشغيل شريط الأسعار", "yuk": "ارتفاع", "dus": "انخفاض",
           "sabit": "دون تغيير", "bolge": "أسعار صرف البنك المركزي التركي", "eski": "غير محدّث", "gundem": "مستجدات SNS",
           "gbolge": "مستجدات SNS: أحدث المقالات", "tum": "الكل", "tum_url": "/ar/", "onc": "العنوان السابق", "son": "العنوان التالي",
           "gdur": "إيقاف العناوين", "gbas": "تشغيل العناوين", "hesap": "مركز الحسابات", "hesap_dil": " (بالتركية)",
           "hb": "الأسواق المستهدفة", "hb_alt": "استشارات التجارة الخارجية انطلاقاً من تركيا",
           "hb_not": "تعرض الخريطة الأسواق التي تركّز عليها استشارات المكتب في التجارة الخارجية، ولا تشير إلى مكاتب أو فروع أو تمثيل. تُنفَّذ الأعمال من المكتب في إسطنبول.",
           "harita_b": "الأسواق المستهدفة انطلاقاً من تركيا", "rehber": "دليل"},
    "fa": {"menu": "منو", "et_k": "بانک مرکزی ترکیه", "et": "بانک مرکزی ترکیه · خرید", "kiyas": "روز کاری قبل", "dur": "توقف نوار نرخ‌ها", "bas": "پخش نوار نرخ‌ها", "yuk": "افزایش", "dus": "کاهش",
           "sabit": "بدون تغییر", "bolge": "نرخ‌های ارز بانک مرکزی ترکیه", "eski": "به‌روز نیست", "gundem": "تازه‌های SNS",
           "gbolge": "تازه‌های SNS: جدیدترین مقاله‌ها", "tum": "همه", "tum_url": "/fa/", "onc": "عنوان قبلی", "son": "عنوان بعدی",
           "gdur": "توقف عنوان‌ها", "gbas": "پخش عنوان‌ها", "hesap": "مرکز محاسبات", "hesap_dil": " (به ترکی)",
           "hb": "بازارهای هدف", "hb_alt": "مشاوره تجارت خارجی با مرکزیت ترکیه",
           "hb_not": "این نقشه بازارهایی را نشان می‌دهد که مشاوره تجارت خارجی دفتر بر آن‌ها متمرکز است و به معنای دفتر، شعبه یا نمایندگی نیست. کارها از دفتر استانبول انجام می‌شود.",
           "harita_b": "بازارهای هدف با مرکزیت ترکیه", "rehber": "راهنما"},
}
PAZAR_SIRA = ["LBY", "EGY", "LBN", "IRQ", "IRN", "SAU", "QAT", "ARE", "GBR"]


def _bugun():
    return dt.date.today()


def _gun(s, bicim):
    try:
        return dt.datetime.strptime(s, bicim).date()
    except (TypeError, ValueError):
        return None


def sayi(v, d, dil):
    s = f"{float(v):,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") if dil == "tr" else s


def yuzde(x, dil):
    return "%" + sayi(abs(x), 2, "tr") if dil == "tr" else sayi(abs(x), 2, dil) + "%"


# ---------------- kur bandı ----------------
KODLAR = ["USD", "EUR", "GBP", "CHF", "QAR", "AED", "SAR", "CNY"]
PARITE = ["EUR/USD", "GBP/USD", "EUR/GBP", "USD/QAR"]


def _onceki(KUR):
    o = KUR.get("onceki") or {}
    b, a = _gun(KUR.get("tarih"), "%d.%m.%Y"), _gun(o.get("tarih"), "%d.%m.%Y")
    return o if (b and a and a < b) else {}


def kur_ogeleri(KUR):
    O = _onceki(KUR)
    def oran(v, o):
        try:
            o = float(o)
            return (v - o) / o * 100 if o > 0 else None
        except (TypeError, ValueError):
            return None
    out = []
    for k in KODLAR:
        if k in (KUR.get("kurlar") or {}):
            v = float(KUR["kurlar"][k]); out.append((k, v, oran(v, (O.get("kurlar") or {}).get(k))))
    for k in PARITE:
        if k in (KUR.get("parite") or {}):
            v = float(KUR["parite"][k]); out.append((k, v, oran(v, (O.get("parite") or {}).get(k))))
    return out, O


def kur_li(k, v, deg, dil):
    m = M[dil]
    if deg is None:
        return f"<li>{k}<b>{sayi(v, 4, dil)}</b></li>"
    if abs(deg) < 0.005:
        s, ok, ad = "s", "●", m["sabit"]
    elif deg > 0:
        s, ok, ad = "y", "▲", m["yuk"]
    else:
        s, ok, ad = "a", "▼", m["dus"]
    return (f'<li>{k}<b>{sayi(v, 4, dil)}</b><span class="fb-d {s}"><span aria-hidden="true">{ok}</span>'
            f'<span class="sr">{e(m["kiyas"])}: {e(ad)}</span> {yuzde(deg, dil)}</span></li>')


def kur_bandi(KUR, dil):
    m = M[dil]
    og, O = kur_ogeleri(KUR)
    if not og:
        return ""
    seri = "".join(kur_li(*x, dil) for x in og)
    sv = lambda a: e(m[a])
    return (f'<div class="fb fb-hareket" role="region" aria-label="{sv("bolge")}" data-dil="{dil}" data-tarih="{e(KUR.get("tarih", ""))}"'
            f' data-kiyas="{sv("kiyas")}" data-yuk="{sv("yuk")}" data-dus="{sv("dus")}" data-sabit="{sv("sabit")}" data-eski="{sv("eski")}"><div class="fb-ic">'
            f'<span class="fb-et">{sv("et_k")}<span class="fb-et-u">{e(m["et"][len(m["et_k"]):])}</span> <time>· {e(KUR.get("tarih", ""))}</time></span>'
            f'<div class="fb-pen" tabindex="0"><div class="fb-akis"><ul class="fb-seri">{seri}</ul><ul class="fb-seri" aria-hidden="true">{seri}</ul></div></div>'
            f'<button class="fb-dur" type="button" aria-pressed="false" data-dur="{sv("dur")}" data-bas="{sv("bas")}" aria-label="{sv("dur")}">'
            '<svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-dur" d="M5 3h2v10H5zM9 3h2v10H9z"/><path class="i-bas" d="M5 3l8 5-8 5z"/></svg></button>'
            + (f'<span class="fb-not">{sv("kiyas")}: {e(O["tarih"])}</span>' if O else "") + "</div></div>")


# ---------------- gündem ----------------
_GUNDEM = {}


def _yazi_tarih(yol):
    f = KOK / yol.strip("/") / "index.html"
    if not f.exists():
        return None, None
    t = f.read_text(encoding="utf-8")
    m = re.search(r'"dateModified":\s*"(\d{4}-\d{2}-\d{2})', t) or re.search(r'"datePublished":\s*"(\d{4}-\d{2}-\d{2})', t)
    g = re.search(r'<meta name="sns:gecerlilik" content="(\d{4}-\d{2}-\d{2})"', t)
    return (_gun(m.group(1), "%Y-%m-%d") if m else None), (_gun(g.group(1), "%Y-%m-%d") if g else None)


def gundem_ogeleri(dil, bugun=None):
    """Güncel başlıklar: [(konu, başlık, adres, tarih, son_gun)]. son_gun geçmişse başlık gösterilmez."""
    bugun = bugun or _bugun()
    if (dil, bugun) in _GUNDEM:
        return _GUNDEM[(dil, bugun)]
    aday = []
    if dil == "tr":
        t = (KOK / "yazilar/index.html").read_text(encoding="utf-8")
        i = t.find("<ol"); j = t.find("</ol>", i)
        for h, ic in re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', t[i:j], re.S):
            sp = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<span[^>]*>(.*?)</span>", ic, re.S)]
            if len(sp) > 1:
                aday.append((sp[0], sp[1], h))
    else:
        for f in sorted((KOK / "kaynak" / dil / "yazilar").glob("*.html")):
            meta = json.loads(re.search(r"<!--META (.*?) -->", f.read_text(encoding="utf-8"), re.S).group(1))
            aday.append((meta.get("kategori", "").split("·")[0].strip(), meta["baslik"], meta["yol"]))
    out = []
    for konu, baslik, yol in aday:
        tarih, gecer = _yazi_tarih(yol)
        if not tarih:
            continue  # tarihi doğrulanamayan başlık gösterilmez
        pencere = GUNDEM_PENCERE["mevzuat" if konu in MEVZUAT_KONU else "genel"]
        son = tarih + dt.timedelta(days=pencere)
        if gecer:
            son = min(son, gecer)
        if son >= bugun:
            out.append((konu, baslik, yol, tarih, son))
    out.sort(key=lambda x: x[3], reverse=True)
    out = out[:6]
    if dil == "tr":
        try:
            D = json.loads((KOK / "duyurular.json").read_text(encoding="utf-8"))
        except Exception:
            D = {}
        for kaynak, ad, capa in (("turmob", "TÜRMOB", "/gundem/#gundem-turmob"), ("ismmmo", "İSMMMO", "/gundem/#gundem-ismmmo")):
            for d in (D.get(kaynak) or [])[:1]:
                tarih = _gun(d.get("tarih"), "%d.%m.%Y")
                if tarih and tarih + dt.timedelta(days=GUNDEM_PENCERE["duyuru"]) >= bugun:
                    out.append((ad, d.get("baslik", ""), capa, tarih, tarih + dt.timedelta(days=GUNDEM_PENCERE["duyuru"])))
        out.sort(key=lambda x: x[3], reverse=True)
    _GUNDEM[(dil, bugun)] = out
    return out


def gundem_bandi(dil):
    m = M[dil]
    og = gundem_ogeleri(dil)
    if not og:
        return ""
    def li(i, x):
        konu, baslik, yol, tarih, son = x
        k = "" if konu in ("Gündem", "") else f'<span class="sg-k">{e(konu)}</span>'
        tr = tarih.strftime("%d.%m.%Y")
        return (f'<li{" class=\"on\"" if i == 0 else ""} data-son="{son.isoformat()}"><a href="{e(yol)}">{k}{e(baslik)}'
                f' <time class="sg-t" datetime="{tarih.isoformat()}">{tr}</time></a></li>')
    sv = lambda a: e(m[a])
    return (f'<nav class="sg" aria-label="{sv("gbolge")}"><div class="sg-ic"><a class="sg-et" href="{"/gundem/" if dil == "tr" else m["tum_url"]}">{sv("gundem")}</a>'
            f'<ul class="sg-pen">{"".join(li(i, x) for i, x in enumerate(og))}</ul><span class="sg-dg">'
            f'<button type="button" class="sg-b" data-y="-1" aria-label="{sv("onc")}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg></button>'
            f'<button type="button" class="sg-b sg-d" aria-pressed="false" data-dur="{sv("gdur")}" data-bas="{sv("gbas")}" aria-label="{sv("gdur")}"><svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-dur" d="M5 3h2v10H5zM9 3h2v10H9z"/><path class="i-bas" d="M5 3l8 5-8 5z"/></svg></button>'
            f'<button type="button" class="sg-b" data-y="1" aria-label="{sv("son")}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg></button>'
            f'</span><a class="sg-tum" href="{m["tum_url"]}">{sv("tum")} →</a></div></nav>')


# ---------------- A1 Plus giriş görseli ----------------
def _ofset(nokta, o):
    import math
    n = len(nokta); out = []
    def nrm(a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); return (-dy / L, dx / L)
    for i in range(n):
        if i == 0: nx, ny = nrm(nokta[0], nokta[1])
        elif i == n - 1: nx, ny = nrm(nokta[-2], nokta[-1])
        else:
            a, b = nrm(nokta[i - 1], nokta[i]), nrm(nokta[i], nokta[i + 1]); nx, ny = a[0] + b[0], a[1] + b[1]
        out.append((nokta[i][0] + nx * o, nokta[i][1] + ny * o))
    return out


def _kapanis(t, i, etiket):
    """t[i]'de açılan <etiket> öğesinin kapanış etiketinin başlangıç konumu (iç içe aynı etiketler sayılır)."""
    d = 0
    for m in re.finditer(r"<(/?)%s\b[^>]*>" % etiket, t[i:]):
        d += -1 if m.group(1) else 1
        if d == 0:
            return i + m.start()
    raise ValueError("kapanış bulunamadı: " + etiket)


def a1plus_svg():
    """Logodaki S'nin (beş çubuk) merkez çizgisi; dört yan şerit + ana vurgu çizgisi; bir kez ışık; zeminde bir kez koyu yeşil ışık."""
    s, ox, oy = 5.0, 150, 22
    S = [(88, 15), (13, 15), (13, 48), (83, 48), (83, 81), (8, 81)]
    P = [((x - 8) * s + ox, (y - 10) * s + oy) for x, y in S]
    yan = []
    for k, (o, renk, op, gen) in enumerate(((-18, "#1FA86D", ".75", 1.4), (-9, "#3DDC97", ".9", 1.5), (9, "#3DDC97", ".9", 1.5), (18, "#1FA86D", ".75", 1.4))):
        d = "M" + " L".join("%.1f %.1f" % xy for xy in _ofset(P, o))
        yan.append('<path class="a1-s" style="--g:%.2fs" d="%s" stroke="%s" stroke-opacity="%s" stroke-width="%s" pathLength="1"/>' % (0.1 + 0.12 * k, d, renk, op, gen))
    d0 = "M" + " L".join("%.1f %.1f" % xy for xy in P)
    cubuk = "".join('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f"/>' % ((x - 8) * s + ox, (y - 10) * s + oy, w * s, h * s)
                    for x, y, w, h in ((8, 10, 80, 10), (8, 10, 10, 38), (8, 43, 80, 10), (78, 48, 10, 38), (8, 76, 80, 10)))
    return ('<svg class="hg" viewBox="0 0 640 420" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            '<defs><radialGradient id="a1pI" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#1FA86D" stop-opacity=".30"/><stop offset=".6" stop-color="#1FA86D" stop-opacity=".08"/><stop offset="1" stop-color="#1FA86D" stop-opacity="0"/></radialGradient></defs>'
            '<ellipse class="a1p-isik" cx="330" cy="210" rx="300" ry="220" fill="url(#a1pI)"/>'
            '<g fill="none" stroke="#3DDC97" stroke-opacity=".09">%s</g><g fill="none" stroke-linejoin="round">%s</g>'
            '<path class="a1p-hale" d="%s" fill="none" stroke="#3DDC97" stroke-opacity=".18" stroke-width="9" stroke-linejoin="round" pathLength="1"/>'
            '<path class="a1p-ana" d="%s" fill="none" stroke="#3DDC97" stroke-width="2.6" stroke-linejoin="round" pathLength="1"/>'
            '<path class="a1-isik" d="%s" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" pathLength="1"/></svg>' % (cubuk, "".join(yan), d0, d0, d0))


# ---------------- hedef pazar haritası ----------------
def harita_blogu(dil):
    m = M[dil]
    svg = HARITA_SVG
    svg = re.sub(r'<text([^>]*?) data-tr="([^"]*)" data-ar="([^"]*)" data-en="([^"]*)" data-fa="([^"]*)">[^<]*</text>',
                 lambda x: '<text%s>%s</text>' % (x.group(1), e({"tr": x.group(2), "ar": x.group(3), "en": x.group(4), "fa": x.group(5)}[dil])), svg)
    svg = svg.replace('<title id="harita-b">Türkiye merkezli hedef pazarlar</title>', '<title id="harita-b">%s</title>' % e(m["harita_b"]))
    svg = re.sub(r'<desc id="harita-a">[^<]*</desc>', '<desc id="harita-a">%s</desc>' % e(m["hb_not"]), svg)
    adlar = dict(zip(PAZAR_SIRA, [re.search(r'data-k="%s"[^>]*>.*?<text[^>]*>([^<]*)</text>' % k, svg, re.S).group(1) for k in PAZAR_SIRA]))
    def bag(k):
        url = (REHBER.get(k) or {}).get(dil)
        return url if url and (KOK / url.strip("/") / "index.html").exists() else None
    for k in PAZAR_SIRA:
        url = bag(k)
        if url:
            svg = re.sub(r'(<g class="hs" data-k="%s".*?</g>)' % k, lambda x: '<a class="hs-a" href="%s" aria-label="%s: %s">%s</a>' % (url, adlar[k], m["rehber"], x.group(1)), svg, count=1, flags=re.S)
    if 'class="hs-a"' in svg:
        # içinde bağlantı olan SVG "img" olamaz (axe: nested-interactive); grup olarak işaretlenir
        svg = svg.replace('<svg class="harita" viewBox', '<svg class="harita" role="group" viewBox', 1).replace(' role="img" aria-labelledby', ' aria-labelledby', 1)
    li = "".join(('<li><a href="%s">%s</a></li>' % (bag(k), adlar[k])) if bag(k) else "<li>%s</li>" % adlar[k] for k in PAZAR_SIRA)
    return (f'<figure class="hb hb-hareket"><div class="hb-sv">{svg}</div><figcaption><b>{e(m["hb"])}</b><span class="hb-alt">{e(m["hb_alt"])}</span>'
            f'<ul class="hb-l">{li}</ul><small>{e(m["hb_not"])}</small></figcaption></figure>')


# ---------------- CSS ve betik ----------------
CSS = r"""
.sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}
/* finans bandı (yalnız TCMB) */
.fb{background:#1C2023;color:#BFC5C8;font:500 13.5px/1 Manrope,system-ui,sans-serif;border-bottom:1px solid #2C3236}
.fb-ic{max-width:1248px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:16px;height:36px}
.fb-et{color:#3DDC97;font-weight:600;white-space:nowrap;flex:none;letter-spacing:.02em}.fb-et time{color:#959CA1;font-weight:500}.fb-et.eski time{color:#FFB4A9}
.fb-pen{flex:1;min-width:0;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 14px,#000 calc(100% - 14px),transparent);mask-image:linear-gradient(90deg,transparent,#000 14px,#000 calc(100% - 14px),transparent);border-radius:4px;border-inline-start:1px solid #3B4246}
.fb-pen:focus-visible{outline:2px solid #3DDC97;outline-offset:4px}
.fb-akis{display:flex;width:max-content;animation:fbAk 80s linear infinite}
.fb-seri{display:flex;gap:30px;padding:0 15px 0 30px;margin:0;list-style:none}[dir=rtl] .fb-seri{padding:0 30px 0 15px}.fb-seri li{line-height:1.2}
.fb-seri li{white-space:nowrap;font-variant-numeric:tabular-nums;direction:ltr}
.fb-seri b{color:#FFFFFF;font-weight:600;margin-inline-start:7px}
.fb-d{font-size:12px;margin-inline-start:7px;font-weight:600}.fb-d.y{color:#3DDC97}.fb-d.a{color:#FF8A80}.fb-d.s{color:#959CA1}
.fb-not{flex:none;color:#959CA1;font-size:12px;white-space:nowrap}
.fb-dur,.sg-b{flex:none;display:inline-grid;place-items:center;width:30px;height:30px;padding:0;border-radius:50%;cursor:pointer;transition:background .2s,border-color .2s}
.fb-dur{border:1px solid #3B4246;background:transparent;color:#C9CDD0}.fb-dur:hover{border-color:#3DDC97;color:#3DDC97}
.fb-dur svg,.sg-b svg{width:12px;height:12px;fill:currentColor}
.i-bas{display:none}[aria-pressed=true] .i-dur{display:none}[aria-pressed=true] .i-bas{display:inline}
.fb:hover .fb-akis,.fb .fb-pen:focus-within .fb-akis,.fb .fb-pen:focus .fb-akis,.fb.durdu .fb-akis{animation-play-state:paused}
@keyframes fbAk{to{transform:translateX(-50%)}}[dir=rtl] .fb-akis{animation-name:fbAkR}@keyframes fbAkR{to{transform:translateX(50%)}}
@media (max-width:900px){.fb-not{display:none}}
@media (max-width:600px){.fb-ic{padding:0 12px;gap:10px;height:38px}.fb-et{font-size:12px}.fb-et time,.fb-et-u{display:none}.fb-seri{gap:24px}}
/* SNS Gündem bandı */
.sg{background:#FFFFFF;border-top:1px solid #E1E4DE;border-bottom:1px solid #E1E4DE;font:500 14px/1.3 Manrope,system-ui,sans-serif}
.sg-ic{max-width:1248px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:14px;min-height:40px}
.sg-et{flex:none;background:#2B2F33;color:#3DDC97!important;font-weight:700;font-size:12px;letter-spacing:.08em;text-transform:uppercase;text-decoration:none;padding:6px 10px;border-radius:4px}
[dir=rtl] .sg-et{text-transform:none;letter-spacing:0}
.sg-pen{flex:1;min-width:0;display:grid;grid-template-columns:minmax(0,1fr);min-height:22px;margin:0;padding:0;list-style:none}
.sg-pen li{grid-area:1/1;min-width:0;opacity:0;transform:translateY(8px);transition:opacity .45s ease,transform .45s ease;visibility:hidden}
.sg-pen li.on{opacity:1;transform:none;visibility:visible}
.sg a{color:#2B2F33;text-decoration:none}
.sg-pen a{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sg-pen a:hover,.sg-pen a:focus-visible{color:#157A4F;text-decoration:underline;text-decoration-color:#1FA86D}
.sg-k{color:#157A4F;font-weight:700;font-size:12px;letter-spacing:.04em;margin-inline-end:10px}
.sg-t{color:#666C72;font-size:12px;font-weight:500;margin-inline-start:6px;font-variant-numeric:tabular-nums}
.sg-dg{display:flex;gap:4px;flex:none}
.sg-b{border:1px solid #E1E4DE;background:#FFFFFF;color:#4A5056}.sg-b:hover{border-color:#1FA86D;color:#157A4F}
.sg-b path[d^="M10"],.sg-b path[d^="m6"]{fill:none;stroke:currentColor;stroke-width:1.8}
[dir=rtl] .sg-b[data-y] svg{transform:scaleX(-1)}
.sg-tum{flex:none;font-size:13px;font-weight:600;color:#157A4F!important}
@media (max-width:700px){
.sg-ic{display:grid;grid-template-columns:auto 1fr auto;grid-template-areas:"et . dg" "pen pen pen";grid-template-rows:minmax(36px,auto) auto;padding:8px 12px 10px;row-gap:8px}
.sg-et{grid-area:et;justify-self:start}.sg-dg{grid-area:dg}.sg-tum{display:none}
.sg-pen{grid-area:pen}.sg-pen a{white-space:normal;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;line-height:1.35;font-size:14.5px}
.sg-b{width:36px;height:36px}}
/* üst alan: daha az dikey boşluk */
.fb + header:not(.dl-ust){padding-top:10px!important;padding-bottom:10px!important;row-gap:4px!important}
.fb + header .rh-bant{padding:5px 12px!important;font-size:13px}
.fb + header:not(.dl-ust) > a > svg{width:36px;height:36px}
.fb + header nav[aria-label="Ana menü"] > a[href="/iletisim/"]{padding:9px 18px!important}
.fb + header .mm-vurgu .mm-btn{padding:7px 12px!important}
.fb + header nav[aria-label="Ana menü"]{gap:8px 26px!important}
.fb + header.dl-ust{padding-top:12px;padding-bottom:12px}
@media (max-width:900px){.fb + header:not(.dl-ust){display:grid!important;grid-template-columns:minmax(0,1fr) auto;gap:10px 12px!important;align-items:center}
.fb + header:not(.dl-ust) > a{grid-column:1;grid-row:1;gap:12px!important}.fb + header .menu-btn{grid-column:2;grid-row:1;padding:10px 12px;min-height:44px}
.fb + header .rh-bant{grid-column:1/-1;grid-row:2;border:0!important;padding:0!important;font-size:13px}
.fb + header:not(.dl-ust) > a > span > span:first-child{white-space:nowrap;font-size:20px!important}.fb + header nav[aria-label="Ana menü"]{grid-column:1/-1}}
/* ortak mobil menü (dört dil): logo + MENÜ düğmesi; bağlantılar ve dil seçimi açılır panelde */
.fb + header .menu-btn,.dl-mbtn{color:#157A4F;border:1px solid #1FA86D}
.dl-mbtn{display:none;align-items:center;gap:10px;background:none;font:600 13px/1 Manrope,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;padding:10px 12px;min-height:44px;cursor:pointer}
.dl-mbtn svg{width:18px;height:18px}[dir=rtl] .dl-mbtn{letter-spacing:0;text-transform:none;font:600 15px/1 'Noto Naskh Arabic',Manrope,sans-serif}
@media (max-width:900px){
.dl-ust{display:grid!important;grid-template-columns:minmax(0,1fr) auto;gap:10px 12px!important;align-items:center}
.dl-mbtn{display:inline-flex}.dl-menu{display:none!important;grid-column:1/-1}
.dl-ust.acik .dl-menu{display:flex!important;flex-direction:column;align-items:flex-start;gap:4px;border-top:1px solid #E1E4DE;padding-top:12px}
.dl-ust.acik .dl-menu > a:not(.dl-ilet){padding:10px 0;font-size:15px}.dl-ust.acik .dl-dil{padding:8px 0}.dl-ust.acik .dl-ilet{margin-top:6px;padding:12px 22px!important}
.fb + header:not(.dl-ust) > a > span > span:last-child{font-size:11px!important;letter-spacing:.1em!important}
.dl-logo{gap:12px!important}.dl-logo b{font-size:20px!important;white-space:nowrap}.dl-logo small{font-size:11px!important;letter-spacing:.12em!important}}
/* EN/AR/FA mobil giriş alanı: daha sıkı tipografi; metin aynen korunur, Hesaplama Merkezi daha yukarıda */
@media (max-width:600px){
.dl-hero{padding:28px 0 18px!important}
.dl-hero .dl-ey{font-size:11.5px!important;letter-spacing:.16em!important}[dir=rtl] .dl-hero .dl-ey{font-size:13.5px!important;letter-spacing:0!important}
.dl-hero h1{margin-top:14px!important;font-size:clamp(30px,8.4vw,36px)!important;line-height:1.1!important}[dir=rtl] .dl-hero h1{line-height:1.35!important}
.dl-hero .dl-lead{margin-top:14px!important;font-size:16px!important;line-height:1.6!important}[dir=rtl] .dl-hero .dl-lead{line-height:1.75!important}
.dl-hero .dl-cta{margin-top:18px!important}}
/* zarif geçişler */
.fb + header nav[aria-label="Ana menü"] > a,.mm-btn,.dl-menu a{position:relative}
.fb + header nav[aria-label="Ana menü"] > a::after,.mm-btn::after,.dl-menu a:not(.dl-ilet)::after{content:"";position:absolute;inset-inline:0;bottom:-6px;height:2px;background:#1FA86D;transform:scaleX(0);transform-origin:left;transition:transform .25s ease}
[dir=rtl] .dl-menu a::after{transform-origin:right}
.fb + header nav[aria-label="Ana menü"] > a:hover::after,.mm-btn:hover::after,.mm-item.acik .mm-btn::after,.dl-menu a:hover::after{transform:scaleX(1)}
.fb + header nav[aria-label="Ana menü"] > a[href="/iletisim/"]::after{display:none}
.ui-cta a,.dl-cta a,.fb + header a[href="/iletisim/"]{transition:transform .2s ease,box-shadow .2s ease,background-color .2s ease}
.ui-cta a:hover,.dl-cta a:hover,.fb + header a[href="/iletisim/"]:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(31,168,109,.28)}
#canli > div > section,#yazilar > div:nth-of-type(2) > *,#ulus-bolum div[style*="background: #FFFFFF"],.dl-card{transition:transform .25s ease,box-shadow .25s ease,border-color .25s ease}
#canli > div > section:hover,#yazilar > div:nth-of-type(2) > *:hover,#ulus-bolum div[style*="background: #FFFFFF"]:hover{transform:translateY(-3px);box-shadow:0 12px 28px rgba(20,24,27,.08);border-color:#BFE8D3!important}
#hizmetler > div:nth-of-type(2) > div:hover,.dl-card:hover{box-shadow:inset 0 3px 0 #1FA86D}
/* A1 Plus giriş alanı: Türkçe (#ust) ve EN/AR/FA (.dl-hero) */
#ust{max-width:none!important;padding:0 max(24px,calc((100% - 1200px)/2))!important;background:#121517!important;position:relative;overflow:hidden}
#ust > div{border-top:0!important}
#ust > div > div{position:relative;z-index:1;padding:56px 0 56px!important}
#ust p,#ust h1{color:#E6E9E7!important}#ust p[style*="font-size: 19px"]{color:#AEB5B9!important;max-width:560px!important}
#ust p[style*="border-left"]{border-color:#3DDC97!important;color:#3DDC97!important}
#ust a{color:#3DDC97!important;text-decoration-color:#3DDC97!important}
#ust span,#ust div[style*="color"]{color:#AEB5B9!important}
#ust h1{max-width:700px;font-size:clamp(40px,4.6vw,64px)!important}
.dl{overflow-x:clip}
.dl-hero{position:relative;isolation:isolate;border-top:0!important;background:none!important;padding:60px 0 56px!important}
.dl-hero::before{content:"";position:absolute;top:0;bottom:0;left:-100vmax;right:-100vmax;background:#121517;z-index:-2}
.dl-hero .dl-ey{color:#3DDC97;border-color:#3DDC97}.dl-hero h1{color:#E6E9E7}.dl-hero .dl-lead,.dl-hero .dl-cta{color:#AEB5B9}.dl-hero .dl-lead a{color:#3DDC97!important}
.dl-hero > :not(.hg){position:relative;z-index:1;max-width:min(640px,57%)}.dl-hero h1{max-width:min(16ch,57%)}
.hg{position:absolute;inset-inline-end:max(0px,calc((100% - 1320px)/2));top:50%;transform:translateY(-50%);width:min(540px,40%);height:auto;aspect-ratio:640/420;z-index:0;
 -webkit-mask-image:radial-gradient(ellipse 72% 72% at 55% 50%,#000 50%,transparent 100%);mask-image:radial-gradient(ellipse 72% 72% at 55% 50%,#000 50%,transparent 100%)}
.dl-hero .hg{inset-inline-end:-24px;z-index:-1}
/* iki bağlantı: Hesaplama Merkezi dolu yeşil, İletişim yeşil çerçeveli */
.ui-cta{display:flex;flex-wrap:wrap;gap:12px!important;align-items:center}
#ust a.ui-birinci,.dl-cta a.ui-birinci{background:#3DDC97!important;color:#0E2A1E!important;border:1.5px solid #3DDC97;border-radius:999px;padding:17px 28px!important;text-decoration:none!important;font-weight:600;font-size:16px;letter-spacing:.03em}
#ust a.ui-cerceve,.dl-cta a.ui-cerceve{background:transparent!important;color:#E6E9E7!important;border:1.5px solid #3DDC97!important;border-radius:999px;padding:17px 28px!important;text-decoration:none!important;font-weight:600}
#ust a.ui-cerceve:hover,.dl-cta a.ui-cerceve:hover{background:rgba(61,220,151,.12)!important}
.ui-dil{font-weight:500;opacity:.8}
/* A1 Plus animasyonu: hepsi bir kez, 5 sn altında */
.a1-s{stroke-dasharray:1;stroke-dashoffset:1;animation:ciz 2.2s var(--g) cubic-bezier(.4,0,.2,1) forwards}
.a1p-ana,.a1p-hale{stroke-dasharray:1;stroke-dashoffset:1;animation:ciz 2.4s .35s cubic-bezier(.4,0,.2,1) forwards}
.a1-isik{stroke-dasharray:.05 1;stroke-dashoffset:.05;opacity:0;animation:isik 2.2s 2.5s ease-in-out 1 forwards}
.a1p-isik{opacity:0;transform:translateX(-260px);animation:zemin 3.6s .2s ease-out forwards}
@keyframes ciz{to{stroke-dashoffset:0}}
@keyframes isik{0%{opacity:0;stroke-dashoffset:.05}10%{opacity:.9}90%{opacity:.9}100%{opacity:0;stroke-dashoffset:-1}}
@keyframes zemin{0%{opacity:0;transform:translateX(-260px)}35%{opacity:1}100%{opacity:.55;transform:translateX(40px)}}
/* tablet ve mobil: görsel metnin arkasında değil, bağlantıların altında; daha düşük parlaklık (R04/3) */
@media (max-width:1100px){
#ust{display:flex;flex-direction:column}#ust > .hg{order:2}
.dl-hero{display:flex;flex-direction:column}.dl-hero > :not(.hg){max-width:none}.dl-hero h1{max-width:none}
.hg{position:static;transform:none;order:9;width:100%;height:150px;aspect-ratio:auto;margin:4px 0 20px;opacity:.55;
 -webkit-mask-image:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent);mask-image:linear-gradient(90deg,transparent,#000 18%,#000 82%,transparent)}
.dl-hero .hg{margin:24px 0 -20px}}
@media (max-width:600px){
#ust > div > div{padding:36px 0 22px!important}
#ust p[style*="border-left"]{font-size:11.5px!important;letter-spacing:.18em!important}
#ust h1{margin-top:16px!important;font-size:clamp(32px,9vw,38px)!important;line-height:1.08!important}
#ust p[style*="font-size: 19px"]{margin-top:16px!important;font-size:16px!important;line-height:1.6!important}
.ui-cta{margin-top:22px!important;gap:10px!important}
.ui-cta a,.dl-cta a,#ust a.ui-birinci,#ust a.ui-cerceve,.dl-cta a.ui-birinci,.dl-cta a.ui-cerceve{box-sizing:border-box;flex:1 1 calc(50% - 5px);min-width:0;text-align:center;padding:14px 6px!important;font-size:14.5px!important;letter-spacing:0!important}
.ui-dil{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}
.ui-cta span,.dl-cta span{flex:1 1 100%;font-size:14px!important}
.dl-hero{padding:40px 0 22px!important}.dl-cta{gap:10px!important}}
/* hedef pazar haritası */
.hb{margin:40px 0 0;display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:28px;align-items:center;background:#171B1E;border-radius:16px;padding:22px;color:#C9CDD0}
.hb-sv{min-width:0;direction:ltr}.harita{display:block;width:100%;height:auto}
.hd{fill:none;stroke-linecap:round;stroke-width:5}.hd-kara{stroke:#30373B;stroke-width:4.2}.hd-pazar{stroke:#1FA86D}.hd-merkez{stroke:#3DDC97}
.hy{fill:none;stroke:#3DDC97;stroke-width:1.3;stroke-linecap:round;stroke-opacity:.75}
.hs circle{fill:#3DDC97}.hs-merkez circle{fill:#FFFFFF}.hs .hs-n{fill:none;stroke:#3DDC97;stroke-opacity:.5;stroke-width:1.5}
.hs text{font:600 13px Manrope,system-ui,sans-serif;fill:#E6E9E7;paint-order:stroke;stroke:#171B1E;stroke-width:4px}
[dir=rtl] .hs text{font-family:'Noto Naskh Arabic',Manrope,sans-serif;font-size:14px}
.hs-merkez text{font-weight:700;fill:#FFFFFF}
a.hs-a text{fill:#3DDC97;text-decoration:underline}a.hs-a:focus{outline:none}a.hs-a:focus-visible text{stroke:#3DDC97;stroke-width:1px;fill:#FFFFFF}
.hb figcaption b{display:block;color:#3DDC97;font-size:12px;letter-spacing:.12em;text-transform:uppercase}[dir=rtl] .hb figcaption b{letter-spacing:0;font-size:14px}
.hb-alt{display:block;color:#E6E9E7;font:400 20px/1.3 Fraunces,serif;margin:6px 0 14px}[dir=rtl] .hb-alt{font-family:'Noto Naskh Arabic',serif;font-weight:600}
.hb-l{margin:0 0 14px;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px}
.hb-l li{font-size:14px;color:#E6E9E7;border:1px solid #2F363A;border-radius:999px;padding:5px 11px}
.hb-l a{color:#3DDC97}.hb small{display:block;color:#959CA1;font-size:13px;line-height:1.55}
.hb-hareket .hy{stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset 1.6s ease}
.hb-hareket .hy:nth-child(3n+2){transition-delay:.25s}.hb-hareket .hy:nth-child(3n){transition-delay:.5s}
.hb-hareket.gor .hy{stroke-dashoffset:0}.hb-hareket.gor .hs-merkez .hs-n{animation:nabiz 2.4s ease-out 2}
@keyframes nabiz{from{r:6;stroke-opacity:.7}to{r:22;stroke-opacity:0}}
@media (max-width:800px){.hb{grid-template-columns:1fr;padding:14px}.hs text{display:none}.hs-merkez text{display:inline;font-size:26px}}
/* logo açılışı (yalnız ana sayfa, oturumda bir kez): şekil ve renk aynı */
.lg-ilk .fb + header > a svg rect,.lg-ilk .dl-logo svg rect{transform-box:fill-box;animation:lgY .45s cubic-bezier(.2,.7,.2,1) both}
.lg-ilk .fb + header > a svg rect:nth-child(2n),.lg-ilk .dl-logo svg rect:nth-child(2n){animation-name:lgD}
.lg-ilk header svg rect:nth-child(1){transform-origin:left;animation-delay:.05s}.lg-ilk header svg rect:nth-child(2){transform-origin:top;animation-delay:.2s}
.lg-ilk header svg rect:nth-child(3){transform-origin:left;animation-delay:.35s}.lg-ilk header svg rect:nth-child(4){transform-origin:top;animation-delay:.5s}.lg-ilk header svg rect:nth-child(5){transform-origin:right;animation-delay:.65s}
@keyframes lgY{from{transform:scaleX(0)}to{transform:none}}@keyframes lgD{from{transform:scaleY(0)}to{transform:none}}
/* hareketi azalt: yalnız bu katmanın hareketleri kapanır */
@media (prefers-reduced-motion:reduce){
.fb-akis,[dir=rtl] .fb-akis{animation:none!important}.fb-pen{overflow-x:auto;scrollbar-width:none}.fb-seri[aria-hidden]{display:none}.fb-dur,.sg-d{display:none}
.sg-pen li{transition:none}.ui-cta a,.dl-cta a,.dl-card,.fb + header a,#canli > div > section,#yazilar > div:nth-of-type(2) > *{transition:none}
.a1-s,.a1p-ana,.a1p-hale{animation:none;stroke-dashoffset:0}.a1-isik{animation:none;opacity:0}.a1p-isik{animation:none;opacity:.55;transform:translateX(40px)}
.hb-hareket .hy{transition:none;stroke-dashoffset:0}.hs-n{animation:none!important}.lg-ilk header svg rect{animation:none!important}
.fb + header nav a::after,.mm-btn::after,.dl-menu a::after{transition:none}}
"""

JS = r"""<script>
(function(){
 function dug(b,d){b.setAttribute('aria-pressed',d?'true':'false');b.setAttribute('aria-label',d?b.dataset.bas:b.dataset.dur)}
 var mb=document.querySelector('.dl-mbtn');if(mb){var mh=mb.closest('header');mb.addEventListener('click',function(){var a=!mh.classList.contains('acik');mh.classList.toggle('acik',a);mb.setAttribute('aria-expanded',a?'true':'false')});document.addEventListener('keydown',function(x){if(x.key==='Escape'&&mh.classList.contains('acik')){mh.classList.remove('acik');mb.setAttribute('aria-expanded','false');mb.focus()}})}
 var bugun=new Date(),iso=bugun.getFullYear()+'-'+('0'+(bugun.getMonth()+1)).slice(-2)+'-'+('0'+bugun.getDate()).slice(-2);
 var fb=document.querySelector('.fb');
 if(fb){var fd=fb.querySelector('.fb-dur');if(fd)fd.addEventListener('click',function(){var d=!fb.classList.contains('durdu');fb.classList.toggle('durdu',d);dug(fd,d)});
  var dil=fb.dataset.dil;
  function sy(v,d){var s=(+v).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});return dil==='tr'?s.replace(/,/g,'X').replace(/\./g,',').replace(/X/g,'.'):s}
  function yz(x){return dil==='tr'?'%'+sy(Math.abs(x),2):sy(Math.abs(x),2)+'%'}
  function gn(s){var m=/(\d+)\.(\d+)\.(\d+)/.exec(s||'');return m?new Date(+m[3],m[2]-1,+m[1]):null}
  function kli(k,v,o){var x=(o>0)?(v-o)/o*100:null,b='<li>'+k+'<b>'+sy(v,4)+'</b>';if(x===null||!isFinite(x))return b+'</li>';
   var c=Math.abs(x)<0.005?['s','●',fb.dataset.sabit]:x>0?['y','▲',fb.dataset.yuk]:['a','▼',fb.dataset.dus];
   return b+'<span class="fb-d '+c[0]+'"><span aria-hidden="true">'+c[1]+'</span><span class="sr">'+fb.dataset.kiyas+': '+c[2]+'</span> '+yz(x)+'</span></li>'}
  /* SNS-UI-005 (19.12.2026): "güncel değil" yalnız kur tarihinden sonra, bugün hariç, en az 2 TCMB iş günü geçtiyse.
     Hafta sonu ve resmî tatiller iş günü sayılmaz (liste vergi takvimiyle aynı; listede olmayan yılda yalnız hafta sonu). */
  var TT={2026:'01-01 03-20 03-21 03-22 04-23 05-01 05-19 05-27 05-28 05-29 05-30 07-15 08-30 10-29',
          2027:'01-01 03-09 03-10 03-11 04-23 05-01 05-16 05-17 05-18 05-19 07-15 08-30 10-29'};
  function isg(d){var g=d.getDay();if(g===0||g===6)return false;var l=TT[d.getFullYear()],a=('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);return !(l&&l.indexOf(a)>=0)}
  function eskimi(bt,simdi){if(!bt)return false;var g=new Date(simdi.getFullYear(),simdi.getMonth(),simdi.getDate()),d=new Date(bt.getTime()),n=0;
   d.setDate(d.getDate()+1);while(d<g&&n<2){if(isg(d))n++;d.setDate(d.getDate()+1)}return n>=2}
  function etiket(tarih){var t=fb.querySelector('.fb-et time'),e=fb.querySelector('.fb-et');if(!t||!e)return;var es=eskimi(gn(tarih),new Date());
   e.classList.toggle('eski',es);t.textContent='· '+tarih+(es?' ('+fb.dataset.eski+')':'')}
  var son=0;
  function guncelle(){son=Date.now();fetch('/kurlar.json?t='+son,{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(K){
   if(!K||!K.kurlar||!K.kurlar.USD)throw 0;var O=K.onceki||{},bt=gn(K.tarih),ot=gn(O.tarih);if(!(bt&&ot&&ot<bt))O={};
   var h='';['USD','EUR','GBP','CHF','QAR','AED','SAR','CNY'].forEach(function(k){if(K.kurlar[k])h+=kli(k,+K.kurlar[k],O.kurlar?+O.kurlar[k]:0)});
   ['EUR/USD','GBP/USD','EUR/GBP','USD/QAR'].forEach(function(k){if(K.parite&&K.parite[k])h+=kli(k,+K.parite[k],O.parite?+O.parite[k]:0)});
   var s=fb.querySelectorAll('.fb-seri');s[0].innerHTML=h;if(s[1])s[1].innerHTML=h;
   var n=fb.querySelector('.fb-not');if(n){n.style.display=O.tarih?'':'none';if(O.tarih)n.textContent=n.textContent.replace(/\d{1,2}\.\d{1,2}\.\d{4}/,O.tarih)}
   fb.dataset.tarih=K.tarih;etiket(K.tarih)
  }).catch(function(){etiket(fb.dataset.tarih)})}
  guncelle();
  /* Geri/ileri önbellekten dönen ya da uzun süre arka planda kalan sekmede kur yeniden okunur */
  addEventListener('pageshow',function(x){if(x.persisted)guncelle()});
  document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible'&&Date.now()-son>18e5)guncelle()});}
 var sg=document.querySelector('.sg');if(sg){
  [].slice.call(sg.querySelectorAll('.sg-pen li')).forEach(function(l){if(l.dataset.son&&l.dataset.son<iso)l.remove()});
  var li=[].slice.call(sg.querySelectorAll('.sg-pen li'));
  if(!li.length){sg.querySelector('.sg-dg').style.display='none'}
  else{if(!sg.querySelector('.sg-pen li.on'))li[0].classList.add('on');
   var i=li.indexOf(sg.querySelector('.sg-pen li.on')),durdu=false,t=null,az=matchMedia('(prefers-reduced-motion: reduce)').matches;
   function goster(n){li[i].classList.remove('on');i=(n+li.length)%li.length;li[i].classList.add('on')}
   function kur(){clearInterval(t);if(!durdu&&!az&&li.length>1)t=setInterval(function(){goster(i+1)},6500)}
   sg.querySelectorAll('[data-y]').forEach(function(b){b.addEventListener('click',function(){goster(i+(+b.dataset.y));kur()})});
   var sd=sg.querySelector('.sg-d');sd.addEventListener('click',function(){durdu=!durdu;dug(sd,durdu);kur()});
   sg.addEventListener('mouseenter',function(){clearInterval(t)});sg.addEventListener('mouseleave',kur);
   sg.addEventListener('focusin',function(){clearInterval(t)});sg.addEventListener('focusout',kur);kur()}}
 var hb=document.querySelector('.hb-hareket');if(hb&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(x){if(x[0].isIntersecting){hb.classList.add('gor');io.disconnect()}},{threshold:.35});io.observe(hb)}else if(hb)hb.classList.add('gor');
})();
</script>
"""
LOGO_JS = "<script>try{if(!sessionStorage.getItem('sns-lg')){document.documentElement.classList.add('lg-ilk');sessionStorage.setItem('sns-lg','1')}}catch(e){}</script>"


def _dil(t):
    m = re.search(r'<html lang="([a-z]+)"', t)
    return m.group(1) if m and m.group(1) in M else "tr"


def uygula(t, yol, KUR):
    """yol: depo köküne göre dosya yolu (ör. 'index.html', 'en/about/index.html'). Değişmiş HTML döner."""
    if 'id="ui-a1p"' in t:
        return t
    tr_sayfa, dl_sayfa = 'class="kurdis"' in t, 'class="dl-ust"' in t
    if not (tr_sayfa or dl_sayfa):
        return t
    dil = _dil(t)
    bant = kur_bandi(KUR, dil)
    if tr_sayfa:
        i = t.find('<div class="kurdis"')
        j = t.find("</div>\n</div>", i) + len("</div>\n</div>")
        if bant:
            t = t[:i] + bant + t[j:]
    elif bant:
        t = t.replace('<header class="dl-ust">', bant + '\n<header class="dl-ust">', 1)
    if dl_sayfa and 'class="dl-mbtn"' not in t:
        t = t.replace('<nav class="dl-menu"', '<button class="dl-mbtn" type="button" aria-expanded="false" aria-controls="dl-menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>%s</button>\n<nav id="dl-menu" class="dl-menu"' % e(M[dil]["menu"]), 1)
    k = t.find("</header>")
    if k > 0:
        t = t[:k + 9] + gundem_bandi(dil) + t[k + 9:]
    ana = ANA_SAYFA.get(yol) == dil
    if ana and dil == "tr":
        # Görsel giriş bölümünün sonuna konur (SNS-UI-008): görünüm aynıdır (masaüstünde mutlak konum, mobilde zaten
        # en sonda dizilir), ama sayfa parça parça yüklenirken arkasından gelen metin görseli itmez (CLS).
        i = t.find('<section id="ust"'); j = _kapanis(t, i, "section")
        t = t[:j] + a1plus_svg() + t[j:]
        eski = '<div style="margin-top: 40px; display: flex; flex-wrap: wrap; gap: 18px; align-items: center">\n<a href="/iletisim/" style="'
        if eski in t:
            t = t.replace(eski, '<div class="ui-cta" style="margin-top: 40px; display: flex; flex-wrap: wrap; gap: 18px; align-items: center">\n'
                          '<a class="ui-birinci" href="/hesaplama-merkezi/">Hesaplama Merkezi</a>\n<a class="ui-cerceve" href="/iletisim/" style="', 1)
        i = t.find('<section id="ulus-bolum"'); j = t.find("</section>", i)
        if i > 0:
            t = t[:j] + harita_blogu(dil) + t[j:]
    elif ana:
        m = M[dil]
        i = t.find('<div class="dl-hero">'); j = _kapanis(t, i, "div")
        t = t[:j] + a1plus_svg() + t[j:]
        t = re.sub(r'<div class="dl-cta"><a class="dl-btn" href="([^"]+)">',
                   lambda x: '<div class="dl-cta ui-cta"><a class="dl-btn ui-birinci" href="/hesaplama-merkezi/" hreflang="tr">%s<span class="ui-dil">%s</span></a><a class="dl-btn ui-cerceve" href="%s">'
                   % (e(m["hesap"]), e(m["hesap_dil"]), x.group(1)), t, count=1)
        i = t.find('aria-labelledby="h-intl"')
        if i > 0:
            j = t.find("</section>", i)
            t = t[:j] + harita_blogu(dil) + t[j:]
    t = t.replace("</head>", '<style id="ui-a1p">' + CSS + "</style>\n" + (LOGO_JS if ana else "") + "</head>", 1)
    t = t.replace("</body>", JS + "</body>", 1)
    return t
