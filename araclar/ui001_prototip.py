"""SNS-UI-001 · dinamik kurumsal tasarım prototipleri (yalnız yerel; canlı siteye uygulanmaz).

Derlenmiş sayfaları (index.html, ar/index.html) okur, üst alanı ve seçili bölümleri değiştirerek
karşılaştırılabilir prototip sayfaları üretir. Hesaplama motorlarına ve kaynak dosyalara dokunmaz.

Kullanım (depo kökünde, site derlenmişken):
  python3 araclar/ui001_prototip.py <onceki_kurlar.json> <svg_klasoru> <cikti_klasoru>
  (svg_klasoru: araclar/ui001_harita.py çıktısı; harita.svg ve kure.svg)
Üretilenler: mevcut.html, a1.html, a2.html, a3.html, b.html, c.html, a-ar.html, mevcut-ar.html
"""
import html, json, re, sys
from pathlib import Path

ONCEKI, HARITA, CIKTI = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
CIKTI.mkdir(parents=True, exist_ok=True)
KUR = json.load(open("kurlar.json", encoding="utf-8"))
ESKI = KUR.get("onceki") or (json.load(open(ONCEKI, encoding="utf-8")) if ONCEKI.name != "-" and ONCEKI.exists() else {})
if not (ESKI.get("tarih") and ESKI.get("tarih") != KUR.get("tarih")):
    ESKI = {}
DUY = json.load(open("duyurular.json", encoding="utf-8"))
SVG_HARITA = (HARITA / "harita.svg").read_text(encoding="utf-8")
SVG_KURE = (HARITA / "kure.svg").read_text(encoding="utf-8")
e = html.escape


def tr_sayi(x, d=4):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------- veri: kur bandı ----------
def kur_ogeleri(dil):
    """(kod, değer, değişim% ya da None, ondalık). Önceki bülten veya o kur yoksa değişim None (gösterilmez)."""
    def oran(v, o):
        try:
            o = float(o); return (v - o) / o * 100 if o > 0 else None
        except (TypeError, ValueError):
            return None
    out = []
    for k in ["USD", "EUR", "GBP", "CHF", "QAR", "AED", "SAR", "CNY"]:
        if k in KUR["kurlar"]:
            v = float(KUR["kurlar"][k]); out.append((k, v, oran(v, ESKI.get("kurlar", {}).get(k)), 4))
    for k in ["EUR/USD", "GBP/USD", "EUR/GBP", "USD/QAR"]:
        if k in KUR["parite"]:
            v = float(KUR["parite"][k]); out.append((k, v, oran(v, ESKI.get("parite", {}).get(k)), 4))
    return out


METIN = {
    "tr": {"etiket": "TCMB döviz alış", "kiyas": "önceki iş günü", "dur": "Kur bandını durdur", "bas": "Kur bandını oynat",
           "yuk": "yükseliş", "dus": "düşüş", "sabit": "değişmedi", "bolge": "TCMB döviz kurları ve pariteler",
           "gundem": "SNS Gündem", "gbolge": "SNS Gündem: son yazılar ve mevzuat duyuruları", "tum": "Tümü",
           "onc": "Önceki başlık", "son": "Sonraki başlık", "gdur": "Başlıkları durdur", "gbas": "Başlıkları oynat"},
    "ar": {"etiket": "المركزي التركي · شراء", "kiyas": "يوم العمل السابق", "dur": "إيقاف شريط الأسعار",
           "bas": "تشغيل شريط الأسعار", "yuk": "ارتفاع", "dus": "انخفاض", "sabit": "دون تغيير", "bolge": "أسعار صرف البنك المركزي التركي",
           "gundem": "مستجدات SNS", "gbolge": "مستجدات SNS: أحدث المقالات", "tum": "الكل",
           "onc": "العنوان السابق", "son": "العنوان التالي", "gdur": "إيقاف العناوين", "gbas": "تشغيل العناوين"},
}


def kur_bandi(dil, hareketli=True):
    m = METIN[dil]
    def oge(k, v, deg, d):
        if deg is None:
            return f'<li>{k}<b>{tr_sayi(v, d)}</b></li>'
        if abs(deg) < 0.005:
            sinif, ok, ad = "s", "●", m["sabit"]
        elif deg > 0:
            sinif, ok, ad = "y", "▲", m["yuk"]
        else:
            sinif, ok, ad = "a", "▼", m["dus"]
        yuzde = ("%" + tr_sayi(abs(deg), 2)) if dil == "tr" else (tr_sayi(abs(deg), 2) + "%")
        return (f'<li>{k}<b>{tr_sayi(v, d)}</b><span class="fb-d {sinif}"><span aria-hidden="true">{ok}</span>'
                f'<span class="sr">{e(m["kiyas"])}: {ad}</span> {yuzde}</span></li>')
    seri = "".join(oge(*x) for x in kur_ogeleri(dil))
    tarih = KUR["tarih"]
    ikinci = f'<ul class="fb-seri" aria-hidden="true">{seri}</ul>' if hareketli else ""
    dugme = (f'<button class="fb-dur" type="button" aria-pressed="false" data-dur="{e(m["dur"])}" data-bas="{e(m["bas"])}" aria-label="{e(m["dur"])}">'
             '<svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-dur" d="M5 3h2v10H5zM9 3h2v10H9z"/><path class="i-bas" d="M5 3l8 5-8 5z"/></svg></button>') if hareketli else ""
    return (f'<div class="fb{" fb-hareket" if hareketli else " fb-sabit"}" role="region" aria-label="{e(m["bolge"])}"><div class="fb-ic">'
            f'<span class="fb-et">{e(m["etiket"])} <time>· {tarih}</time></span>'
            f'<div class="fb-pen" tabindex="0"><div class="fb-akis"><ul class="fb-seri">{seri}</ul>{ikinci}</div></div>{dugme}'
            + (f'<span class="fb-not">{e(m["kiyas"])}: {ESKI["tarih"]}</span>' if ESKI else "") + '</div></div>')


# ---------- veri: gündem ----------
def yazilar_tr():
    t = open("yazilar/index.html", encoding="utf-8").read()
    i = t.find("<ol"); j = t.find("</ol>", i)
    out = []
    for h, ic in re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', t[i:j], re.S):
        sp = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<span[^>]*>(.*?)</span>", ic, re.S)]
        if len(sp) > 1:
            out.append({"konu": sp[0], "baslik": sp[1], "url": h})
    return out


def gundem_ogeleri(dil):
    if dil == "ar":
        return [{"konu": "دليل", "baslik": "كيف يؤسس الأجانب شركة في تركيا؟", "url": "/ar/articles/how-foreigners-set-up-a-company-in-turkiye/"},
                {"konu": "ضرائب", "baslik": "الحوافز الضريبية للمصدّرين", "url": "/ar/articles/tax-incentives-for-exporters/"},
                {"konu": "تجارة", "baslik": "التجارة الدولية والشركات ذات رأس المال الأجنبي", "url": "/ar/international/"}]
    y = yazilar_tr()[:6]
    for kaynak, ad in (("turmob", "TÜRMOB"), ("ismmmo", "İSMMMO")):
        if DUY.get(kaynak):
            d = DUY[kaynak][0]
            y.insert(2 if kaynak == "turmob" else 5, {"konu": ad, "baslik": d["baslik"], "url": "/gundem/"})
    return y


def k(x):
    return "" if x["konu"] in ("Gündem",) else '<span class="sg-k">%s</span>' % e(x["konu"])


def gundem_bandi(dil, hareketli=True):
    m = METIN[dil]
    og = gundem_ogeleri(dil)
    tum = "/yazilar/" if dil == "tr" else "/ar/articles/"
    if not hareketli:   # B: sabit, ilk üç başlık
        li = "".join(f'<li><a href="{x["url"]}">{k(x)}{e(x["baslik"])}</a></li>' for x in og[:3])
        return (f'<nav class="sg sg-sabit" aria-label="{e(m["gbolge"])}"><div class="sg-ic"><a class="sg-et" href="/gundem/">{e(m["gundem"])}</a>'
                f'<ul class="sg-liste">{li}</ul><a class="sg-tum" href="{tum}">{e(m["tum"])} →</a></div></nav>')
    li = "".join(f'<li{" class=\"on\"" if i == 0 else ""}><a href="{x["url"]}">{k(x)}{e(x["baslik"])}</a></li>' for i, x in enumerate(og))
    return (f'<nav class="sg" aria-label="{e(m["gbolge"])}"><div class="sg-ic"><a class="sg-et" href="/gundem/">{e(m["gundem"])}</a>'
            f'<ul class="sg-pen">{li}</ul><span class="sg-dg">'
            f'<button type="button" class="sg-b" data-y="-1" aria-label="{e(m["onc"])}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg></button>'
            f'<button type="button" class="sg-b sg-d" aria-pressed="false" data-dur="{e(m["gdur"])}" data-bas="{e(m["gbas"])}" aria-label="{e(m["gdur"])}"><svg viewBox="0 0 16 16" aria-hidden="true"><path class="i-dur" d="M5 3h2v10H5zM9 3h2v10H9z"/><path class="i-bas" d="M5 3l8 5-8 5z"/></svg></button>'
            f'<button type="button" class="sg-b" data-y="1" aria-label="{e(m["son"])}"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg></button>'
            f'</span><a class="sg-tum" href="{tum}">{e(m["tum"])} →</a></div></nav>')


# ---------- görseller ----------
def _ofset(nokta, o):
    """Dik açılı çoklu çizginin sabit uzaklıkta paraleli (köşelerde gönye)."""
    import math
    n = len(nokta); out = []
    for i in range(n):
        def nrm(a, b):
            dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); return (-dy / L, dx / L)
        if i == 0: nx, ny = nrm(nokta[0], nokta[1])
        elif i == n - 1: nx, ny = nrm(nokta[-2], nokta[-1])
        else:
            a, b = nrm(nokta[i - 1], nokta[i]), nrm(nokta[i], nokta[i + 1]); nx, ny = a[0] + b[0], a[1] + b[1]
        out.append((nokta[i][0] + nx * o, nokta[i][1] + ny * o))
    return out


def hero_a1():
    """A1: logodaki S geometrisinin (beş çubuk) merkez çizgisi; paralel ince şeritler sırayla çizilir."""
    s, ox, oy = 5.0, 150, 22
    S = [(88, 15), (13, 15), (13, 48), (83, 48), (83, 81), (8, 81)]
    P = [((x - 8) * s + ox, (y - 10) * s + oy) for x, y in S]
    renk = ["#1FA86D", "#3DDC97", "#E6E9E7", "#3DDC97", "#1FA86D"]
    serit = []
    for k, o in enumerate((-16, -8, 0, 8, 16)):
        q = _ofset(P, o)
        d = "M" + " L".join("%.1f %.1f" % xy for xy in q)
        serit.append('<path class="a1-s" style="--g:%.2fs" d="%s" stroke="%s" stroke-opacity="%s" pathLength="1"/>' % (0.12 * k, d, renk[k], (".55", ".85", ".5", ".85", ".55")[k]))
    d0 = "M" + " L".join("%.1f %.1f" % xy for xy in P)
    cubuk = "".join('<rect x="%.0f" y="%.0f" width="%.0f" height="%.0f"/>' % ((x - 8) * s + ox, (y - 10) * s + oy, w * s, h * s)
                    for x, y, w, h in ((8, 10, 80, 10), (8, 10, 10, 38), (8, 43, 80, 10), (78, 48, 10, 38), (8, 76, 80, 10)))
    return ('<svg class="hg hg-maske" viewBox="0 0 640 420" aria-hidden="true" focusable="false">'
            '<g class="a1-cubuk" fill="none" stroke="#3DDC97" stroke-opacity=".10">%s</g>'
            '<g fill="none" stroke-width="1.6" stroke-linejoin="round">%s</g>'
            '<path class="a1-isik" d="%s" fill="none" stroke="#FFFFFF" stroke-width="2.6" stroke-linecap="round" pathLength="1"/></svg>' % (cubuk, "".join(serit), d0))


def hero_a3():
    """A3: soldan dağınık gelen ince yeşil akışlar sağda düzenli bir demete toplanır (veriden rapora)."""
    import random
    r = random.Random(11); yol = []
    for i in range(13):
        y0 = 30 + i * 28 + r.uniform(-10, 10); y1 = 196 + (i - 6) * 7
        c1 = y0 + r.uniform(-60, 60); c2 = y1 + r.uniform(-30, 30)
        d = "M-20 %.0f C 160 %.0f, 300 %.0f, 470 %.0f S 600 %.0f 660 %.0f" % (y0, c1, c2, y1, y1, y1)
        op = 0.25 + 0.55 * (1 - abs(i - 6) / 6)
        yol.append('<path class="a3-y" style="--g:%.2fs" d="%s" stroke-opacity="%.2f" pathLength="1"/>' % (0.06 * i, d, op))
    paket = "".join('<path class="a3-p" style="--g:%.2fs" d="%s" pathLength="1"/>' % (1.1 + 0.25 * k, re.search(r' d="([^"]+)"', yol[i]).group(1))
                    for k, i in enumerate((2, 5, 6, 8, 11)))
    izg = "".join('<path d="M%d 0V420"/>' % x for x in range(470, 660, 38))
    return ('<svg class="hg hg-maske" viewBox="0 0 640 420" aria-hidden="true" focusable="false">'
            '<g stroke="#3DDC97" stroke-opacity=".07">%s</g><g fill="none" stroke="#3DDC97" stroke-width="1.3">%s</g>'
            '<g fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round">%s</g>'
            '<g fill="#3DDC97"><circle cx="560" cy="196" r="3.5"/></g></svg>' % (izg, "".join(yol), paket))


def hero_a1p():
    """A1 Plus: aynı S geometrisi; şeritler daha canlı, orta şerit ana vurgu çizgisi (hafif hale ile),
    ana çizgi üzerinden tek ışık geçişi; zeminde bir kez soldan sağa kayan çok hafif koyu yeşil ışık. Sürekli animasyon yok."""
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
    return ('<svg class="hg hg-maske hg-a1p" viewBox="0 0 640 420" aria-hidden="true" focusable="false">'
            '<defs><radialGradient id="a1pI" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#1FA86D" stop-opacity=".30"/><stop offset=".6" stop-color="#1FA86D" stop-opacity=".08"/><stop offset="1" stop-color="#1FA86D" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="a1pL" x1="0" x2="1"><stop offset="0" stop-color="#3DDC97" stop-opacity="0"/><stop offset=".5" stop-color="#FFFFFF"/><stop offset="1" stop-color="#3DDC97" stop-opacity="0"/></linearGradient></defs>'
            '<ellipse class="a1p-isik" cx="330" cy="210" rx="300" ry="220" fill="url(#a1pI)"/>'
            '<g fill="none" stroke="#3DDC97" stroke-opacity=".09">%s</g>'
            '<g fill="none" stroke-linejoin="round">%s</g>'
            '<path class="a1p-hale" d="%s" fill="none" stroke="#3DDC97" stroke-opacity=".18" stroke-width="9" stroke-linejoin="round" pathLength="1"/>'
            '<path class="a1p-ana" d="%s" fill="none" stroke="#3DDC97" stroke-width="2.6" stroke-linejoin="round" pathLength="1"/>'
            '<path class="a1-isik" d="%s" fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" pathLength="1"/></svg>' % (cubuk, "".join(yan), d0, d0, d0))


HERO = {"a1": hero_a1(), "a1p": hero_a1p(), "a2": SVG_KURE, "a3": hero_a3()}

HERO_B = """<svg class="hgb" viewBox="0 0 560 420" aria-hidden="true" focusable="false"><g fill="none" stroke="#1FA86D">
<path d="M20 360H540" stroke-opacity=".25"/><path d="M20 300H540M20 240H540M20 180H540M20 120H540" stroke-opacity=".08"/>
<path d="M20 330C90 320 120 300 170 296S260 250 300 246 380 210 420 196 500 150 540 128" stroke-width="2"/>
<path d="M20 350C90 345 140 338 190 330S290 312 330 300 430 282 540 260" stroke-opacity=".35" stroke-width="1.5" stroke-dasharray="4 6"/></g>
<g fill="#1FA86D"><circle cx="300" cy="246" r="4"/><circle cx="420" cy="196" r="4"/><circle cx="540" cy="128" r="5"/></g>
<g fill="#2B2F33" opacity=".9"><rect x="60" y="372" width="64" height="4" rx="2"/><rect x="190" y="372" width="64" height="4" rx="2" opacity=".4"/><rect x="320" y="372" width="64" height="4" rx="2" opacity=".25"/></g></svg>"""


PAZAR_AD = {"tr": ["Libya", "Mısır", "Lübnan", "Irak", "İran", "Suudi Arabistan", "Katar", "BAE", "İngiltere"],
            "ar": ["ليبيا", "مصر", "لبنان", "العراق", "إيران", "السعودية", "قطر", "الإمارات", "المملكة المتحدة"]}


def harita_blogu(dil, hareketli=True):
    from importlib import util
    sp = util.spec_from_file_location("hrt", str(Path(__file__).with_name("ui001_harita.py"))); h = util.module_from_spec(sp); sp.loader.exec_module(h)
    adlar = []
    for (kod, *_), ad in zip(h.PAZAR, PAZAR_AD[dil]):
        url = h.REHBER.get(kod)
        adlar.append(f'<li><a href="{url}">{e(ad)}</a></li>' if url and Path("." + url + "index.html").exists() else f"<li>{e(ad)}</li>")
    if dil == "ar":
        bas, alt, not_ = "الأسواق المستهدفة", "تركيا في المركز", "تعرض الخريطة الأسواق التي تركّز عليها خدمات المكتب في التجارة الخارجية، ولا تشير إلى مكاتب أو فروع. تُنفَّذ المعاملات من المكتب في إسطنبول."
    else:
        bas, alt = "Hedef pazarlar", "Türkiye merkezli dış ticaret danışmanlığı"
        not_ = "Harita, büronun dış ticaret danışmanlığında odaklandığı pazarları gösterir; ofis, şube veya temsilcilik anlamı taşımaz. İşlemler İstanbul'daki bürodan yürütülür. Ülke rehberi hazırlanan pazarlar bağlantılıdır."
    return (f'<figure class="hb{" hb-hareket" if hareketli else ""}"><div class="hb-sv">{SVG_HARITA}</div>'
            f'<figcaption><b>{bas}</b><span class="hb-alt">{alt}</span><ul class="hb-l">{"".join(adlar)}</ul><small>{e(not_)}</small></figcaption></figure>')


# ---------- CSS ----------
CSS_ORTAK = r"""
.sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}
/* finans bandı */
.fb{background:#1C2023;color:#BFC5C8;font:500 13.5px/1 Manrope,system-ui,sans-serif;border-bottom:1px solid #2C3236}
.fb-ic{max-width:1248px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:16px;height:36px}
.fb-et{color:#3DDC97;font-weight:600;white-space:nowrap;flex:none;letter-spacing:.02em}.fb-et time{color:#8F969B;font-weight:500}
.fb-pen{flex:1;min-width:0;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 28px,#000 calc(100% - 28px),transparent);mask-image:linear-gradient(90deg,transparent,#000 28px,#000 calc(100% - 28px),transparent);border-radius:4px}
.fb-pen:focus-visible{outline:2px solid #3DDC97;outline-offset:4px}
.fb-akis{display:flex;width:max-content}
.fb-seri{display:flex;gap:30px;padding:0 15px;margin:0;list-style:none}
.fb-hareket .fb-seri{padding:0 15px 0 45px}[dir=rtl] .fb-hareket .fb-seri{padding:0 45px 0 15px}
.fb-seri li{white-space:nowrap;font-variant-numeric:tabular-nums;direction:ltr}
.fb-seri b{color:#FFFFFF;font-weight:600;margin-inline-start:7px}
.fb-d{font-size:12px;margin-inline-start:7px;font-weight:600}.fb-d.y{color:#3DDC97}.fb-d.a{color:#FF8A80}.fb-d.s{color:#8F969B}
.fb-not{flex:none;color:#959CA1;font-size:12px;white-space:nowrap}
.fb-dur,.sg-b{flex:none;display:inline-grid;place-items:center;width:30px;height:30px;padding:0;border-radius:50%;cursor:pointer;transition:background .2s,border-color .2s}
.fb-dur{border:1px solid #3B4246;background:transparent;color:#C9CDD0}.fb-dur:hover{border-color:#3DDC97;color:#3DDC97}
.fb-dur svg,.sg-b svg{width:12px;height:12px;fill:currentColor}
.i-bas{display:none}[aria-pressed=true] .i-dur{display:none}[aria-pressed=true] .i-bas{display:inline}
.fb-hareket .fb-akis{animation:fbAk 80s linear infinite}
.fb-hareket:hover .fb-akis,.fb-hareket .fb-pen:focus-within .fb-akis,.fb-hareket .fb-pen:focus .fb-akis,.fb.durdu .fb-akis{animation-play-state:paused}
@keyframes fbAk{to{transform:translateX(-50%)}}
[dir=rtl] .fb-hareket .fb-akis{animation-name:fbAkR}@keyframes fbAkR{to{transform:translateX(50%)}}
.fb-sabit .fb-pen{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent);overflow-x:auto;scrollbar-width:none;scroll-snap-type:x proximity}.fb-sabit .fb-pen::-webkit-scrollbar{display:none}.fb-sabit li{scroll-snap-align:start}
@media (max-width:900px){.fb-not{display:none}}
@media (max-width:600px){.fb-ic{padding:0 12px;gap:10px;height:38px}.fb-et{font-size:12px}.fb-et time{display:none}}
/* gündem bandı */
.sg{background:#FFFFFF;border-top:1px solid #E1E4DE;border-bottom:1px solid #E1E4DE;font:500 14px/1.3 Manrope,system-ui,sans-serif}
.sg-ic{max-width:1248px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:14px;min-height:40px}
.sg-et{flex:none;background:#2B2F33;color:#3DDC97!important;font-weight:700;font-size:12px;letter-spacing:.08em;text-transform:uppercase;text-decoration:none;padding:6px 10px;border-radius:4px}
[dir=rtl] .sg-et{text-transform:none;letter-spacing:0}
.sg-pen{flex:1;min-width:0;position:relative;height:22px;margin:0;padding:0;list-style:none}
.sg-pen li{position:absolute;inset:0;opacity:0;transform:translateY(8px);transition:opacity .45s ease,transform .45s ease;visibility:hidden}
.sg-pen li.on{opacity:1;transform:none;visibility:visible}
.sg a{color:#2B2F33;text-decoration:none}
.sg-pen a,.sg-liste a{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sg-pen a:hover,.sg-liste a:hover{color:#157A4F;text-decoration:underline;text-decoration-color:#1FA86D}
.sg-k{color:#157A4F;font-weight:700;font-size:12px;letter-spacing:.04em;margin-inline-end:10px}
.sg-dg{display:flex;gap:4px;flex:none}
.sg-b{border:1px solid #E1E4DE;background:#FFFFFF;color:#4A5056}.sg-b:hover{border-color:#1FA86D;color:#157A4F}
.sg-b path[d^="M10"],.sg-b path[d^="m6"]{fill:none;stroke:currentColor;stroke-width:1.8}
[dir=rtl] .sg-b[data-y] svg{transform:scaleX(-1)}
.sg-tum{flex:none;font-size:13px;font-weight:600;color:#157A4F!important}
.sg-liste{flex:1;min-width:0;display:flex;gap:28px;margin:0;padding:0;list-style:none;overflow:hidden}.sg-liste li{min-width:0;flex:1 1 0}
@media (max-width:700px){.sg-ic{padding:0 12px;gap:8px}.sg-dg .sg-b[data-y]{display:none}.sg-tum{display:none}.sg-liste li:not(:first-child){display:none}}
/* üst alan: dikey boşluk */
.fb + header{padding-top:10px!important;padding-bottom:10px!important;row-gap:4px!important}
.fb + header .rh-bant{padding:5px 12px!important;font-size:13px}
.fb + header > a > svg{width:36px;height:36px}
.fb + header nav[aria-label="Ana menü"] > a[href="/iletisim/"]{padding:9px 18px!important}
.fb + header .mm-vurgu .mm-btn{padding:7px 12px!important}
.fb + header nav[aria-label="Ana menü"]{gap:8px 26px!important}
#ust > div{border-top:0!important}
@media (max-width:900px){.fb + header:not(.dl-ust){display:grid!important;grid-template-columns:minmax(0,1fr) auto;gap:10px 12px!important;align-items:center}
.fb + header > a{grid-column:1;grid-row:1}.fb + header .menu-btn{grid-column:2;grid-row:1;padding:10px 12px;min-height:44px}
.fb + header .rh-bant{grid-column:1/-1;grid-row:2;border:0!important;padding:0!important;font-size:13px}.fb + header:not(.dl-ust) > a > span > span:first-child{white-space:nowrap;font-size:20px!important}.fb + header:not(.dl-ust) > a{gap:12px!important}.fb + header nav[aria-label="Ana menü"]{grid-column:1/-1}}
/* zarif geçişler */
.fb + header nav[aria-label="Ana menü"] > a,.mm-btn{position:relative}
.fb + header nav[aria-label="Ana menü"] > a::after,.mm-btn::after{content:"";position:absolute;inset-inline:0;bottom:-6px;height:2px;background:#1FA86D;transform:scaleX(0);transform-origin:left;transition:transform .25s ease}
[dir=rtl] .fb + header nav a::after{transform-origin:right}
.fb + header nav[aria-label="Ana menü"] > a:hover::after,.mm-btn:hover::after,.mm-item.acik .mm-btn::after{transform:scaleX(1)}
.fb + header nav[aria-label="Ana menü"] > a[href="/iletisim/"]::after{display:none}
#ust a[style*="border-radius"],.fb + header a[href="/iletisim/"]{transition:transform .2s ease,box-shadow .2s ease,background-color .2s ease}
#ust a[style*="border-radius"]:hover,.fb + header a[href="/iletisim/"]:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(31,168,109,.28)}
#canli > div > section,#hizmetler > div:nth-of-type(2) > div,#yazilar > div:nth-of-type(2) > *,#ulus-bolum a[style*="border"],#ulus-bolum div[style*="background: #FFFFFF"]{transition:transform .25s ease,box-shadow .25s ease,border-color .25s ease}
#canli > div > section:hover,#yazilar > div:nth-of-type(2) > *:hover,#ulus-bolum div[style*="background: #FFFFFF"]:hover{transform:translateY(-3px);box-shadow:0 12px 28px rgba(20,24,27,.08);border-color:#BFE8D3!important}
#hizmetler > div:nth-of-type(2) > div:hover{box-shadow:inset 0 3px 0 #1FA86D}
/* harita */
.hb{margin:40px 0 0;display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:28px;align-items:center;background:#171B1E;border-radius:16px;padding:22px;color:#C9CDD0}
.hb-sv{min-width:0}.harita{display:block;width:100%;height:auto}
.hd{fill:none;stroke-linecap:round;stroke-width:5}.hd-kara{stroke:#30373B;stroke-width:4.2}.hd-pazar{stroke:#1FA86D}.hd-merkez{stroke:#3DDC97}
.hy{fill:none;stroke:#3DDC97;stroke-width:1.3;stroke-linecap:round;stroke-opacity:.75}
.hs circle{fill:#3DDC97}.hs-merkez circle{fill:#FFFFFF}
.hs .hs-n{fill:none;stroke:#3DDC97;stroke-opacity:.5;stroke-width:1.5}
.hs text{font:600 13px Manrope,system-ui,sans-serif;fill:#E6E9E7;paint-order:stroke;stroke:#171B1E;stroke-width:4px}
.hs-merkez text{font-weight:700;fill:#FFFFFF}
a.hs-a text{fill:#3DDC97;text-decoration:underline}a.hs-a:focus-visible{outline:none}a.hs-a:focus-visible text{stroke:#3DDC97;stroke-width:1px;fill:#FFFFFF}
.hb figcaption b{display:block;color:#3DDC97;font-size:12px;letter-spacing:.12em;text-transform:uppercase}
.hb-alt{display:block;color:#E6E9E7;font:400 20px/1.3 Fraunces,serif;margin:6px 0 14px}
.hb-l{margin:0 0 14px;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px}
.hb-l li{font-size:14px;color:#E6E9E7;border:1px solid #2F363A;border-radius:999px;padding:5px 11px}
.hb-l a{color:#3DDC97}.hb small{display:block;color:#8F969B;font-size:13px;line-height:1.55}
.hb-hareket .hy{stroke-dasharray:1 1;stroke-dashoffset:1;transition:stroke-dashoffset 1.6s ease}
.hb-hareket .hy:nth-child(3n+2){transition-delay:.25s}.hb-hareket .hy:nth-child(3n){transition-delay:.5s}
.hb-hareket.gor .hy{stroke-dashoffset:0}
.hb-hareket.gor .hs-merkez .hs-n{animation:nabiz 2.4s ease-out 2}
@keyframes nabiz{from{r:6;stroke-opacity:.7}to{r:22;stroke-opacity:0}}
@media (max-width:800px){.hb{grid-template-columns:1fr;padding:14px}.hs text{display:none}.hs-merkez text{display:inline;font-size:26px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}
.fb-hareket .fb-pen{overflow-x:auto}.fb-seri[aria-hidden]{display:none}.fb-dur,.sg-d{display:none}.hb-hareket .hy{stroke-dashoffset:0}}
"""

CSS_A = r"""
/* A: koyu fintek kahraman alanı */
#ust{max-width:none!important;padding:0 max(24px,calc((100% - 1200px)/2))!important;background:#121517!important;position:relative;overflow:hidden}
#ust > div > div{position:relative;z-index:1;padding:56px 0 56px!important}
#ust p,#ust h1{color:#E6E9E7!important}#ust p[style*="font-size: 19px"],#ust p[style*="font-size:19px"]{color:#AEB5B9!important}
#ust p[style*="border-left"]{border-color:#3DDC97!important;color:#3DDC97!important}
#ust a{color:#3DDC97!important;text-decoration-color:#3DDC97!important}
#ust a[style*="border-radius"]{color:#0E2A1E!important}
#ust span,#ust div[style*="color"]{color:#AEB5B9!important}
#ust h1{max-width:760px;font-size:clamp(40px,5vw,72px)!important}
#ust p[style*="font-size: 19px"]{max-width:560px!important}
.hg{position:absolute;inset-inline-end:max(0px,calc((100% - 1320px)/2));top:50%;transform:translateY(-50%);width:min(600px,48%);height:auto;z-index:0}
.hg-maske{-webkit-mask-image:radial-gradient(ellipse 72% 72% at 55% 50%,#000 50%,transparent 100%);mask-image:radial-gradient(ellipse 72% 72% at 55% 50%,#000 50%,transparent 100%)}
[dir=rtl] .hg{transform:translateY(-50%) scaleX(-1)}
/* A1: logo geometrisi; çizim 2,4 sn, ışık 1 kez; toplam < 5 sn */
.a1-s{stroke-dasharray:1;stroke-dashoffset:1;animation:ciz 2.2s var(--g) cubic-bezier(.4,0,.2,1) forwards}
.a1-isik{stroke-dasharray:.05 1;stroke-dashoffset:.05;opacity:0;animation:isik 2.2s 2.3s ease-in-out 1 forwards}
@keyframes isik{0%{opacity:0;stroke-dashoffset:.05}10%{opacity:.9}90%{opacity:.9}100%{opacity:0;stroke-dashoffset:-1}}
/* A2: küre; yaylar bir kez çizilir */
.hg-kure{width:min(520px,42%)}
.k-ce{fill:#151A1D;stroke:#2A3237;stroke-width:1}.k-ag{fill:none;stroke:#3DDC97;stroke-opacity:.09;stroke-width:.8}
.k-d{fill:none;stroke-linecap:round;stroke-width:3.4}.k-kara{stroke:#3A4247}.k-pazar{stroke:#1FA86D}.k-merkez{stroke:#3DDC97}
.ky{fill:none;stroke:#3DDC97;stroke-width:1.2;stroke-opacity:.8;stroke-dasharray:1;stroke-dashoffset:1;animation:ciz 1.6s ease-out forwards}
.ky:nth-child(2){animation-delay:.2s}.ky:nth-child(3){animation-delay:.4s}.ky:nth-child(4){animation-delay:.6s}.ky:nth-child(5){animation-delay:.8s}.ky:nth-child(6){animation-delay:1s}.ky:nth-child(7){animation-delay:1.2s}.ky:nth-child(8){animation-delay:1.4s}.ky:nth-child(9){animation-delay:1.6s}
.k-ist{fill:#FFFFFF}
/* A3: veri akışı; çizim 1,6 sn, paketler 2 tur; toplam < 5 sn */
.a3-y{stroke-dasharray:1;stroke-dashoffset:1;animation:ciz 1.6s var(--g) ease-out forwards}
.a3-p{stroke-dasharray:.035 1;stroke-dashoffset:.035;opacity:0;animation:akis 1.5s var(--g) linear 2}
@keyframes akis{0%{opacity:0;stroke-dashoffset:.035}8%{opacity:1}92%{opacity:1}100%{opacity:0;stroke-dashoffset:-1}}
@keyframes ciz{to{stroke-dashoffset:0}}
@media (max-width:900px){.hg{width:110%;opacity:.3;inset-inline-end:-25%;top:auto;bottom:-30px;transform:none}.hg-kure{width:80%;inset-inline-end:-20%;opacity:.4}[dir=rtl] .hg{transform:scaleX(-1)}}
@media (prefers-reduced-motion:reduce){.a1-s,.a3-y,.ky{stroke-dashoffset:0}.a1-isik,.a3-p{display:none}}

/* A1 Plus */
.a1p-ana,.a1p-hale{stroke-dasharray:1;stroke-dashoffset:1;animation:ciz 2.4s .35s cubic-bezier(.4,0,.2,1) forwards}
.a1p-isik{opacity:0;transform:translateX(-260px);animation:zemin 3.6s .2s ease-out forwards}
@keyframes zemin{0%{opacity:0;transform:translateX(-260px)}35%{opacity:1}100%{opacity:.55;transform:translateX(40px)}}
.hg-a1p .a1-isik{animation-delay:2.5s}
@media (prefers-reduced-motion:reduce){.a1p-ana,.a1p-hale{stroke-dashoffset:0}.a1p-isik{opacity:.55;transform:translateX(40px)}}
/* giriş alanı: iki bağlantı */
#ust .ui-cta{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
#ust a.ui-ikinci{border:1.5px solid #3DDC97;color:#E6E9E7!important;border-radius:999px;padding:16px 26px;text-decoration:none!important;font-weight:600;font-size:16px;letter-spacing:.03em;transition:background-color .2s,transform .2s}
#ust a.ui-ikinci:hover{background:rgba(61,220,151,.12);transform:translateY(-2px)}
/* mobil: daha sıkı giriş alanı (metinler aynen korunur) */
@media (max-width:600px){
#ust > div > div{padding:36px 0 40px!important}
#ust p[style*="border-left"]{font-size:11.5px!important;letter-spacing:.18em!important}
#ust h1{margin-top:16px!important;font-size:clamp(32px,9vw,38px)!important;line-height:1.08!important}
#ust p[style*="font-size: 19px"]{margin-top:16px!important;font-size:16px!important;line-height:1.6!important}
#ust .ui-cta{margin-top:22px!important;gap:10px!important}
#ust .ui-cta a{box-sizing:border-box;flex:1 1 calc(50% - 5px);min-width:0;text-align:center;padding:14px 6px!important;font-size:14.5px!important;letter-spacing:0!important}
#ust .ui-cta span{flex:1 1 100%;font-size:14px!important}}
/* gündem: mobilde iki satır başlık + görünür denetimler; yükseklik en uzun başlığa göre (kayma yok) */
.sg-pen{display:grid;height:auto;min-height:22px}.sg-pen li{position:static;grid-area:1/1}
@media (max-width:700px){
.sg-ic{display:grid;grid-template-columns:auto 1fr auto;grid-template-areas:"et . dg" "pen pen pen";padding:8px 12px 10px;row-gap:8px}
.sg-et{grid-area:et;justify-self:start}.sg-dg{grid-area:dg}.sg-dg .sg-b[data-y]{display:inline-grid}
.sg-pen{grid-area:pen}.sg-pen a{white-space:normal;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;line-height:1.35;font-size:14.5px}
.sg-b{width:36px;height:36px}}
/* logo açılışı: şekil aynı, yalnız çizim sırası */
.lg-ilk .fb + header > a svg rect,.lg-ilk .dl-logo svg rect{transform-box:fill-box;animation:lgY .45s cubic-bezier(.2,.7,.2,1) both}
.lg-ilk .fb + header > a svg rect:nth-child(2),.lg-ilk .fb + header > a svg rect:nth-child(4),.lg-ilk .dl-logo svg rect:nth-child(2),.lg-ilk .dl-logo svg rect:nth-child(4){animation-name:lgD}
.lg-ilk svg rect:nth-child(1){transform-origin:left;animation-delay:.05s}.lg-ilk svg rect:nth-child(2){transform-origin:top;animation-delay:.2s}
.lg-ilk svg rect:nth-child(3){transform-origin:left;animation-delay:.35s}.lg-ilk svg rect:nth-child(4){transform-origin:top;animation-delay:.5s}.lg-ilk svg rect:nth-child(5){transform-origin:right;animation-delay:.65s}
@keyframes lgY{from{transform:scaleX(0)}to{transform:none}}@keyframes lgD{from{transform:scaleY(0)}to{transform:none}}
"""

CSS_B = r"""
/* B: açık zemin, ince çizgi grafik; hareket yok */
#ust{background:none!important;position:relative}
.hgb{position:absolute;inset-inline-end:24px;top:50%;transform:translateY(-50%);width:min(520px,44%);height:auto;pointer-events:none}
#ust > div > div{position:relative;z-index:1}
#ust h1{max-width:720px}
@media (max-width:900px){.hgb{display:none}}
"""

CSS_C = r"""
/* C: karanlık mod (A'nın üstüne); satır içi renkler !important ile eziliyor (yalnız fizibilite gösterimi) */
.tema-d{flex:none;display:inline-grid;place-items:center;width:40px;height:40px;border:1px solid #E1E4DE;border-radius:50%;background:transparent;color:#2B2F33;cursor:pointer}
.tema-d svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8}
html[data-tema=koyu]{color-scheme:dark}
html[data-tema=koyu] body{background:#111416!important;color:#E3E7E5!important}
html[data-tema=koyu] .fb + header,html[data-tema=koyu] .sg,html[data-tema=koyu] .fb + header::before,html[data-tema=koyu] .rh-bant,html[data-tema=koyu] .mm-btn,html[data-tema=koyu] .mm-kart{background:#111416!important}
html[data-tema=koyu] .rh-bant{border-color:#2A3034!important}
html[data-tema=koyu] [style*="background: #FFFFFF"],html[data-tema=koyu] [style*="background:#FFFFFF"],html[data-tema=koyu] [style*="background: #fff"],html[data-tema=koyu] .mm-panel,html[data-tema=koyu] .sg-b{background:#1A1E21!important}
html[data-tema=koyu] [style*="background: #F4F4F2"],html[data-tema=koyu] [style*="background:#F4F4F2"]{background:#111416!important}
html[data-tema=koyu] [style*="background: #E1E4DE"]{background:#2A3034!important}
html[data-tema=koyu] [style*="color: #2B2F33"],html[data-tema=koyu] [style*="color:#2B2F33"],html[data-tema=koyu] [style*="color: #2F3437"],html[data-tema=koyu] [style*="color:#2F3437"],html[data-tema=koyu] .sg a,html[data-tema=koyu] a{color:#E3E7E5!important}
html[data-tema=koyu] [style*="color: #4A5056"],html[data-tema=koyu] [style*="color: #5F656B"],html[data-tema=koyu] [style*="color: #666C72"],html[data-tema=koyu] [style*="color:#666C72"]{color:#A9B0B4!important}
html[data-tema=koyu] [style*="#E1E4DE"],html[data-tema=koyu] .sg,html[data-tema=koyu] .sg-b,html[data-tema=koyu] .tema-d{border-color:#2A3034!important}
html[data-tema=koyu] .tema-d,html[data-tema=koyu] .mm-btn,html[data-tema=koyu] .mm-kart *{color:#E3E7E5!important}
html[data-tema=koyu] .sg-k,html[data-tema=koyu] .sg-tum{color:#3DDC97!important}
/* logo: koyu zeminde orta çubuğun açık sürümü gerekir (marka kararı) */
html[data-tema=koyu] .fb + header > a svg rect[fill="#2B2F33"]{fill:#E3E7E5}
"""

JS = r"""<script>
(function(){
 function dug(b,durdu){b.setAttribute('aria-pressed',durdu?'true':'false');b.setAttribute('aria-label',durdu?b.dataset.bas:b.dataset.dur)}
 var fb=document.querySelector('.fb-hareket'),fd=fb&&fb.querySelector('.fb-dur');
 if(fd)fd.addEventListener('click',function(){var d=!fb.classList.contains('durdu');fb.classList.toggle('durdu',d);dug(fd,d)});
 var sg=document.querySelector('.sg:not(.sg-sabit)');if(sg){
  var li=[].slice.call(sg.querySelectorAll('.sg-pen li')),i=0,durdu=false,t=null,az=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function goster(n){li[i].classList.remove('on');i=(n+li.length)%li.length;li[i].classList.add('on')}
  function kur(){clearInterval(t);if(!durdu&&!az)t=setInterval(function(){goster(i+1)},6500)}
  sg.querySelectorAll('[data-y]').forEach(function(b){b.addEventListener('click',function(){goster(i+(+b.dataset.y));kur()})});
  var sd=sg.querySelector('.sg-d');sd.addEventListener('click',function(){durdu=!durdu;dug(sd,durdu);kur()});
  sg.addEventListener('mouseenter',function(){clearInterval(t)});sg.addEventListener('mouseleave',kur);
  sg.addEventListener('focusin',function(){clearInterval(t)});sg.addEventListener('focusout',kur);kur();}
 var hb=document.querySelector('.hb-hareket');if(hb&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(x){if(x[0].isIntersecting){hb.classList.add('gor');io.disconnect()}},{threshold:.35});io.observe(hb)}else if(hb)hb.classList.add('gor');
 var dl=document.documentElement.lang;if(dl==='ar'||dl==='en')document.querySelectorAll('.hs text').forEach(function(t){t.textContent=t.dataset[dl]});
 var td=document.querySelector('.tema-d');if(td){var k=null;try{k=localStorage.getItem('sns-tema')}catch(e){}
  if(k)document.documentElement.dataset.tema=k;
  td.addEventListener('click',function(){var y=document.documentElement.dataset.tema==='koyu'?'acik':'koyu';document.documentElement.dataset.tema=y;td.setAttribute('aria-pressed',y==='koyu');try{localStorage.setItem('sns-tema',y)}catch(e){}})}
})();
</script>"""

LOGO_JS = "<script>try{if(!sessionStorage.getItem('sns-lg')){document.documentElement.classList.add('lg-ilk');sessionStorage.setItem('sns-lg','1')}}catch(e){}</script>"
TEMA_JS = "<script>try{var k=localStorage.getItem('sns-tema');if(k)document.documentElement.dataset.tema=k;else if(matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.dataset.tema='koyu'}catch(e){}</script>"
TEMA_BTN = ('<button class="tema-d" type="button" aria-pressed="false" aria-label="Karanlık mod"><svg viewBox="0 0 24 24" aria-hidden="true">'
            '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button>')


def veri_kopru(t):
    """Yerel/artefakt görünümünde /kurlar.json ve /duyurular.json isteklerini sayfa içi veriyle karşılar."""
    kopru = ("<script>window.__v={'/kurlar.json':%s,'/duyurular.json':%s};window.__f=function(u){return Promise.resolve({ok:true,json:function(){return Promise.resolve(window.__v[u])}})}</script>"
             % (json.dumps(KUR, ensure_ascii=False), json.dumps(DUY, ensure_ascii=False)))
    t = t.replace("fetch('/kurlar.json'", "__f('/kurlar.json'").replace("fetch('/duyurular.json'", "__f('/duyurular.json'")
    t = re.sub(r"navigator\.serviceWorker[^;]*;", "", t)
    t = re.sub(r"<script>(?:(?!</script>).)*(?:tracker\.metricool|cloudflareinsights)(?:(?!</script>).)*</script>", "", t, flags=re.S)  # ölçüm betikleri prototipte yok
    return t.replace("<body>", "<body>" + kopru, 1)


def kurdis_degistir(t, yeni):
    i = t.find('<div class="kurdis"')
    j = t.find("</div>\n</div>", i) + len("</div>\n</div>")
    assert i > 0 and j > i
    return t[:i] + yeni + t[j:]


def header_sonrasi(t, ek):
    i = t.find("</header>") + len("</header>")
    return t[:i] + ek + t[i:]


def ust_ek(t, svg):
    i = t.find('<section id="ust"'); j = t.find(">", i) + 1
    return t[:j] + svg + t[j:]


def ulus_harita(t, blok):
    i = t.find('<section id="ulus-bolum"'); j = t.find("</section>", i)
    return t[:j] + blok + t[j:]


def etiket(t, ad):
    return t.replace("<title>", f"<title>[Prototip {ad}] ", 1).replace("<head>", '<head><meta name="robots" content="noindex,nofollow">', 1)


def yaz(ad, t):
    (CIKTI / ad).write_text(t, encoding="utf-8")
    print(ad, len(t.encode()), "bayt")


tr = veri_kopru(open("index.html", encoding="utf-8").read())
ar = veri_kopru(open("ar/index.html", encoding="utf-8").read())

yaz("mevcut.html", etiket(tr, "Mevcut"))
yaz("mevcut-ar.html", etiket(ar, "Mevcut AR"))

# A1/A2/A3 · fintek akış, üç giriş görseli
def cta_ekle(t, cta):
    eski = '<div style="margin-top: 40px; display: flex; flex-wrap: wrap; gap: 18px; align-items: center">\n<a href="/iletisim/"'
    assert eski in t
    return t.replace(eski, '<div class="ui-cta" style="margin-top: 40px; display: flex; flex-wrap: wrap; gap: 18px; align-items: center">\n'
                     + ('<a class="ui-ikinci" href="/hesaplama-merkezi/">Hesaplama Merkezi</a>\n' if cta else '') + '<a href="/iletisim/"', 1)


def a_yap(anah, ad, cta=False):
    a = cta_ekle(tr, cta)
    a = kurdis_degistir(a, kur_bandi("tr"))
    a = header_sonrasi(a, gundem_bandi("tr"))
    a = ust_ek(a, HERO[anah])
    a = ulus_harita(a, harita_blogu("tr"))
    a = a.replace("</head>", "<style id=\"ui001\">" + CSS_ORTAK + CSS_A + "</style>" + LOGO_JS + "</head>", 1).replace("</body>", JS + "</body>", 1)
    return etiket(a, ad)


for anah, ad in (("a1", "A1 · Logo geometrisi"), ("a2", "A2 · Küresel ticaret ağı"), ("a3", "A3 · Veri akışı")):
    yaz(anah + ".html", a_yap(anah, ad))
yaz("a1p.html", a_yap("a1p", "A1 Plus", cta=True))
a = a_yap("a1", "A1 · Logo geometrisi")

# B · sakin kurumsal
b = kurdis_degistir(tr, kur_bandi("tr", hareketli=False))
b = header_sonrasi(b, gundem_bandi("tr", hareketli=False))
b = ust_ek(b, HERO_B)
b = ulus_harita(b, harita_blogu("tr", hareketli=False))
b = b.replace("</head>", "<style id=\"ui001\">" + CSS_ORTAK + CSS_B + "</style></head>", 1).replace("</body>", JS + "</body>", 1)
yaz("b.html", etiket(b, "B · Sakin kurumsal"))

# C · A + karanlık mod
c = a.replace("<style id=\"ui001\">", TEMA_JS + "<style id=\"ui001\">", 1).replace("</style>" + LOGO_JS, CSS_C + "</style>" + LOGO_JS, 1)
c = c.replace('<a href="/iletisim/" style="border: 1px solid #1FA86D', TEMA_BTN + '<a href="/iletisim/" style="border: 1px solid #1FA86D', 1)
c = c.replace("[Prototip A1 · Logo geometrisi]", "[Prototip C · Karanlık mod (sonraki aşama)]")
yaz("c.html", c)

# A · Arapça (RTL)
x = ar.replace('<header class="dl-ust">', kur_bandi("ar") + '<header class="dl-ust">', 1)
x = header_sonrasi(x, gundem_bandi("ar"))
x = x.replace("</head>", "<style id=\"ui001\">" + CSS_ORTAK + CSS_A.split("/* logo")[0].replace("#ust", "#__yok") + CSS_A[CSS_A.find("/* logo"):] + "</style>" + LOGO_JS + "</head>", 1).replace("</body>", JS + "</body>", 1)
i = x.find("</section>", x.find("<section", x.find("</header>")))
x = x[:i] + harita_blogu("ar") + x[i:]
yaz("a-ar.html", etiket(x, "A · AR (RTL)"))
