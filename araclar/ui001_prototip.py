"""SNS-UI-001 · dinamik kurumsal tasarım prototipleri (yalnız yerel; canlı siteye uygulanmaz).

Derlenmiş sayfaları (index.html, ar/index.html) okur, üst alanı ve seçili bölümleri değiştirerek
karşılaştırılabilir prototip sayfaları üretir. Hesaplama motorlarına ve kaynak dosyalara dokunmaz.

Kullanım (depo kökünde, site derlenmişken):
  python3 araclar/ui001_prototip.py <onceki_kurlar.json> <harita.svg> <cikti_klasoru>
Üretilenler: mevcut.html, a.html, b.html, c.html, a-ar.html, mevcut-ar.html
"""
import html, json, re, sys
from pathlib import Path

ONCEKI, HARITA, CIKTI = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
CIKTI.mkdir(parents=True, exist_ok=True)
KUR = json.load(open("kurlar.json", encoding="utf-8"))
ESKI = json.load(open(ONCEKI, encoding="utf-8"))
DUY = json.load(open("duyurular.json", encoding="utf-8"))
SVG_HARITA = HARITA.read_text(encoding="utf-8")
e = html.escape


def tr_sayi(x, d=4):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------- veri: kur bandı ----------
def kur_ogeleri(dil):
    kodlar = ["USD", "EUR", "GBP", "CHF", "QAR", "AED", "SAR", "CNY"]
    out = []
    for k in kodlar:
        v, o = float(KUR["kurlar"][k]), float(ESKI["kurlar"][k])
        out.append((k, v, (v - o) / o * 100, 4))
    for k in ["EUR/USD", "GBP/USD", "EUR/GBP", "USD/QAR"]:
        v, o = float(KUR["parite"][k]), float(ESKI["parite"][k])
        out.append((k, v, (v - o) / o * 100, 4))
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
            f'<span class="fb-not">{e(m["kiyas"])}: {ESKI["tarih"]}</span></div></div>')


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
HERO_A = """<svg class="hg" viewBox="0 0 640 420" aria-hidden="true" focusable="false">
<defs><linearGradient id="hgA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3DDC97" stop-opacity=".32"/><stop offset="1" stop-color="#3DDC97" stop-opacity="0"/></linearGradient>
<pattern id="hgK" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0v40" fill="none" stroke="#3DDC97" stroke-opacity=".09"/></pattern>
<radialGradient id="hgR" cx=".7" cy=".35" r=".6"><stop offset="0" stop-color="#1FA86D" stop-opacity=".28"/><stop offset="1" stop-color="#1FA86D" stop-opacity="0"/></radialGradient></defs>
<rect width="640" height="420" fill="url(#hgR)"/><rect width="640" height="420" fill="url(#hgK)"/>
<g class="hg-mum" fill="#3DDC97">%s</g>
<path class="hg-alan" d="M0 330 L60 312 L120 318 L180 286 L240 292 L300 250 L360 262 L420 214 L480 226 L540 170 L600 150 L640 132 V420 H0Z" fill="url(#hgA)"/>
<path class="hg-cizgi" d="M0 330 L60 312 L120 318 L180 286 L240 292 L300 250 L360 262 L420 214 L480 226 L540 170 L600 150 L640 132" fill="none" stroke="#3DDC97" stroke-width="2.2" pathLength="1"/>
<g class="hg-nokta" fill="#121517" stroke="#3DDC97" stroke-width="2"><circle cx="300" cy="250" r="5"/><circle cx="420" cy="214" r="5"/><circle cx="540" cy="170" r="5"/><circle cx="640" cy="132" r="6" fill="#3DDC97"/></g>
<g stroke="#E6E9E7" stroke-opacity=".14"><path d="M40 382H600"/><path d="M40 382v-6M160 382v-6M280 382v-6M400 382v-6M520 382v-6"/></g>
</svg>"""


def mumlar():
    import random
    r = random.Random(7); out = []; y = 300
    for i in range(16):
        x = 22 + i * 38; y += r.uniform(-26, 18); y = max(120, min(330, y))
        h = r.uniform(18, 54); g = r.uniform(30, 80)
        out.append(f'<rect x="{x}" y="{y - g / 2:.0f}" width="1.5" height="{g:.0f}" opacity=".22"/><rect x="{x - 5}" y="{y - h / 2:.0f}" width="11" height="{h:.0f}" rx="1.5" opacity="{0.1 + 0.12 * (i % 3):.2f}"/>')
    return "".join(out)


HERO_A = HERO_A % mumlar()

HERO_B = """<svg class="hgb" viewBox="0 0 560 420" aria-hidden="true" focusable="false"><g fill="none" stroke="#1FA86D">
<path d="M20 360H540" stroke-opacity=".25"/><path d="M20 300H540M20 240H540M20 180H540M20 120H540" stroke-opacity=".08"/>
<path d="M20 330C90 320 120 300 170 296S260 250 300 246 380 210 420 196 500 150 540 128" stroke-width="2"/>
<path d="M20 350C90 345 140 338 190 330S290 312 330 300 430 282 540 260" stroke-opacity=".35" stroke-width="1.5" stroke-dasharray="4 6"/></g>
<g fill="#1FA86D"><circle cx="300" cy="246" r="4"/><circle cx="420" cy="196" r="4"/><circle cx="540" cy="128" r="5"/></g>
<g fill="#2B2F33" opacity=".9"><rect x="60" y="372" width="64" height="4" rx="2"/><rect x="190" y="372" width="64" height="4" rx="2" opacity=".4"/><rect x="320" y="372" width="64" height="4" rx="2" opacity=".25"/></g></svg>"""


def harita_blogu(dil, hareketli=True):
    if dil == "ar":
        bas, a1, a2, not_ = "منطقة الخدمة", "ليبيا · قطر · العراق: التصدير ومعاملات التجارة الخارجية", "إيران · مصر · لبنان: شركاء الشركات ذات رأس المال الأجنبي", "تُنفّذ المعاملات في الجانب التركي من المكتب في إسطنبول."
    else:
        bas = "Hizmet bölgesi"
        a1 = '<a href="/yazilar/libyaya-ihracatta-akreditif-ve-tahsilat/">Libya</a> · Katar · Irak: ihracat ve dış ticaret işlemleri'
        a2 = "İran · Mısır · Lübnan: yabancı sermayeli şirket ortakları"
        not_ = "Türkiye tarafındaki işlemler İstanbul'daki bürodan yürütülür; yerel işlemler ülkelerindeki iş ortaklarıyla koordine edilir."
    return (f'<figure class="hb{" hb-hareket" if hareketli else ""}"><div class="hb-sv">{SVG_HARITA}</div>'
            f'<figcaption><b>{bas}</b><ul><li class="l-ana">{a1}</li><li class="l-iki">{a2}</li></ul><small>{e(not_)}</small></figcaption></figure>')


# ---------- CSS ----------
CSS_ORTAK = r"""
.sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}
/* finans bandı */
.fb{background:#1C2023;color:#BFC5C8;font:500 13.5px/1 Manrope,system-ui,sans-serif;border-bottom:1px solid #2C3236}
.fb-ic{max-width:1248px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:16px;height:40px}
.fb-et{color:#3DDC97;font-weight:600;white-space:nowrap;flex:none;letter-spacing:.02em}.fb-et time{color:#8F969B;font-weight:500}
.fb-pen{flex:1;min-width:0;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 28px,#000 calc(100% - 28px),transparent);mask-image:linear-gradient(90deg,transparent,#000 28px,#000 calc(100% - 28px),transparent);border-radius:4px}
.fb-pen:focus-visible{outline:2px solid #3DDC97;outline-offset:4px}
.fb-akis{display:flex;width:max-content}
.fb-seri{display:flex;gap:30px;padding:0 15px;margin:0;list-style:none}
.fb-hareket .fb-seri{padding:0 15px 0 45px}[dir=rtl] .fb-hareket .fb-seri{padding:0 45px 0 15px}
.fb-seri li{white-space:nowrap;font-variant-numeric:tabular-nums;direction:ltr}
.fb-seri b{color:#FFFFFF;font-weight:600;margin-inline-start:7px}
.fb-d{font-size:12px;margin-inline-start:7px;font-weight:600}.fb-d.y{color:#3DDC97}.fb-d.a{color:#FF8A80}.fb-d.s{color:#8F969B}
.fb-not{flex:none;color:#7E858A;font-size:12px;white-space:nowrap}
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
.sg-ic{max-width:1248px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:14px;min-height:44px}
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
.fb + header{padding-top:16px!important;padding-bottom:16px!important;row-gap:12px!important}
.fb + header nav[aria-label="Ana menü"]{gap:10px 26px!important}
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
.hb{margin:40px 0 0;display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:28px;align-items:center;background:#171B1E;border-radius:16px;padding:22px;color:#C9CDD0}
.hb-sv{min-width:0}.harita{display:block;width:100%;height:auto}
.hd{fill:none;stroke-linecap:round;stroke-width:5.4}.hd-kara{stroke:#30373B;stroke-width:4.4}.hd-ikinci{stroke:#6FAF94;stroke-opacity:.75}.hd-ana{stroke:#1FA86D}.hd-merkez{stroke:#3DDC97}
.hy{fill:none;stroke:#3DDC97;stroke-width:1.6;stroke-linecap:round}.hy-ikinci{stroke:#8FD1B5;stroke-dasharray:.012 .012;stroke-opacity:.8}
.hs circle{fill:#3DDC97}.hs-ikinci circle{fill:#8FD1B5}.hs-merkez circle{fill:#FFFFFF}
.hs .hs-n{fill:none;stroke:#3DDC97;stroke-opacity:.5;stroke-width:1.5}
.hs text{font:600 13px Manrope,system-ui,sans-serif;fill:#E6E9E7;paint-order:stroke;stroke:#171B1E;stroke-width:4px}
.hb figcaption b{display:block;color:#3DDC97;font-size:12px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:12px}
.hb ul{margin:0 0 14px;padding:0;list-style:none;display:grid;gap:10px;font-size:15px;line-height:1.5;color:#E6E9E7}
.hb li{padding-inline-start:18px;position:relative}.hb li::before{content:"";position:absolute;inset-inline-start:0;top:.5em;width:9px;height:9px;border-radius:50%;background:#1FA86D}.hb li.l-iki::before{background:#6FAF94;opacity:.75}
.hb li a{color:#3DDC97}.hb small{color:#8F969B;font-size:13px;line-height:1.5}
.hb-hareket .hy{stroke-dashoffset:1;stroke-dasharray:1 1;transition:stroke-dashoffset 1.6s ease}.hb-hareket .hy-ikinci{stroke-dasharray:1 1}
.hb-hareket.gor .hy{stroke-dashoffset:0}.hb-hareket.gor .hy-ikinci{transition-delay:.5s}
.hb-hareket.gor .hs-merkez .hs-n{animation:nabiz 2.4s ease-out 3}
@keyframes nabiz{from{r:6;stroke-opacity:.7}to{r:22;stroke-opacity:0}}
@media (max-width:800px){.hb{grid-template-columns:1fr;padding:14px}.hb-sv{overflow:hidden;border-radius:10px;direction:ltr}.harita{width:175%;max-width:none;margin-left:-49%}.hs text{font-size:18px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}
.fb-hareket .fb-pen{overflow-x:auto}.fb-seri[aria-hidden]{display:none}.fb-dur,.sg-d{display:none}.hb-hareket .hy{stroke-dashoffset:0}}
"""

CSS_A = r"""
/* A: koyu fintek kahraman alanı */
#ust{max-width:none!important;padding:0 max(24px,calc((100% - 1200px)/2))!important;background:#121517!important;position:relative;overflow:hidden}
#ust > div > div{position:relative;z-index:1;padding:64px 0 60px!important}
#ust p,#ust h1{color:#E6E9E7!important}#ust p[style*="font-size: 19px"],#ust p[style*="font-size:19px"]{color:#AEB5B9!important}
#ust p[style*="border-left"]{border-color:#3DDC97!important;color:#3DDC97!important}
#ust a{color:#3DDC97!important;text-decoration-color:#3DDC97!important}
#ust a[style*="border-radius"]{color:#0E2A1E!important}
#ust span,#ust div[style*="color"]{color:#AEB5B9!important}
#ust h1{max-width:760px;font-size:clamp(40px,5vw,72px)!important}
#ust p[style*="font-size: 19px"]{max-width:560px!important}
.hg{-webkit-mask-image:radial-gradient(ellipse 70% 70% at 60% 50%,#000 55%,transparent 100%);mask-image:radial-gradient(ellipse 70% 70% at 60% 50%,#000 55%,transparent 100%);position:absolute;inset-inline-end:max(0px,calc((100% - 1320px)/2));top:50%;transform:translateY(-50%);width:min(640px,52%);height:auto;z-index:0}
[dir=rtl] .hg{transform:translateY(-50%) scaleX(-1)}
.hg-cizgi{stroke-dasharray:1;stroke-dashoffset:1;animation:ciz 1.8s .2s ease-out forwards}
.hg-alan{opacity:0;animation:belir 1.2s 1s ease-out forwards}.hg-nokta circle{opacity:0;animation:belir .5s ease-out forwards}
.hg-nokta circle:nth-child(1){animation-delay:.9s}.hg-nokta circle:nth-child(2){animation-delay:1.2s}.hg-nokta circle:nth-child(3){animation-delay:1.5s}.hg-nokta circle:nth-child(4){animation-delay:1.8s}
@keyframes ciz{to{stroke-dashoffset:0}}@keyframes belir{to{opacity:1}}
@media (max-width:900px){.hg{width:120%;opacity:.35;inset-inline-end:-30%;top:auto;bottom:-20px;transform:none}[dir=rtl] .hg{transform:scaleX(-1)}}
@media (prefers-reduced-motion:reduce){.hg-cizgi{stroke-dashoffset:0}.hg-alan,.hg-nokta circle{opacity:1}}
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
 if(document.documentElement.lang==='ar')document.querySelectorAll('.hs text').forEach(function(t){t.textContent=t.dataset.ar});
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

# A · fintek akış (önerilen)
a = kurdis_degistir(tr, kur_bandi("tr"))
a = header_sonrasi(a, gundem_bandi("tr"))
a = ust_ek(a, HERO_A)
a = ulus_harita(a, harita_blogu("tr"))
a = a.replace("</head>", "<style id=\"ui001\">" + CSS_ORTAK + CSS_A + "</style>" + LOGO_JS + "</head>", 1).replace("</body>", JS + "</body>", 1)
yaz("a.html", etiket(a, "A · Fintek akış"))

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
c = c.replace("[Prototip A · Fintek akış]", "[Prototip C · Karanlık mod]")
yaz("c.html", c)

# A · Arapça (RTL)
x = ar.replace('<header class="dl-ust">', kur_bandi("ar") + '<header class="dl-ust">', 1)
x = header_sonrasi(x, gundem_bandi("ar"))
x = x.replace("</head>", "<style id=\"ui001\">" + CSS_ORTAK + CSS_A.split("/* logo")[0].replace("#ust", "#__yok") + CSS_A[CSS_A.find("/* logo"):] + "</style>" + LOGO_JS + "</head>", 1).replace("</body>", JS + "</body>", 1)
i = x.find("</section>", x.find("<section", x.find("</header>")))
x = x[:i] + harita_blogu("ar") + x[i:]
yaz("a-ar.html", etiket(x, "A · AR (RTL)"))
