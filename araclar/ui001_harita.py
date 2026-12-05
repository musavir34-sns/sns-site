"""SNS-UI-001 prototipi: hedef pazar haritası ve dünya küresi (noktalı SVG, kütüphanesiz).

Veri: Natural Earth 1:110m ülke sınırları (kamu malı), ne_110m_admin_0_countries.geojson.
Kullanım (depo kökünde): python3 araclar/ui001_harita.py <geojson> <cikti_klasoru>
Çıktı: harita.svg (bölge haritası, hedef pazarlar) ve kure.svg (A2 giriş görseli için küre).

Harita hedef pazarları gösterir; ofis, şube veya müşteri varlığı anlamı taşımaz.
Ülke rehberi bağlantıları derlemede eklenir (araclar/ui_a1plus.py, REHBER).
"""
import json, math, sys
from pathlib import Path

ISTANBUL = (28.98, 41.01)
# kod, TR ad, AR ad, EN ad, FA ad, etiket noktası (lon, lat), etiket yönü (dx, dy, hizalama)
PAZAR = [
    ("LBY", "Libya", "ليبيا", "Libya", "لیبی", (17.0, 28.5), (0, 20, "middle")),
    ("EGY", "Mısır", "مصر", "Egypt", "مصر", (30.5, 26.5), (0, 20, "middle")),
    ("LBN", "Lübnan", "لبنان", "Lebanon", "لبنان", (35.6, 33.9), (-10, 4, "end")),
    ("IRQ", "Irak", "العراق", "Iraq", "عراق", (43.5, 33.0), (0, 20, "middle")),
    ("IRN", "İran", "إيران", "Iran", "ایران", (54.0, 32.5), (0, -12, "middle")),
    ("SAU", "Suudi Arabistan", "السعودية", "Saudi Arabia", "عربستان سعودی", (44.5, 23.5), (0, 20, "middle")),
    ("QAT", "Katar", "قطر", "Qatar", "قطر", (51.2, 25.3), (-10, -8, "end")),
    ("ARE", "BAE", "الإمارات", "UAE", "امارات", (54.5, 24.0), (10, 14, "start")),
    ("GBR", "İngiltere", "المملكة المتحدة", "United Kingdom", "بریتانیا", (-1.5, 52.5), (0, -14, "middle")),
]
MERKEZ = ("TUR", "Türkiye", "تركيا", "Türkiye")
# ülke rehberi hazırlandıkça buraya eklenir; sayfa depoda yoksa bağlantı verilmez
REHBER = {"LBY": "/yazilar/libyaya-ihracatta-akreditif-ve-tahsilat/"}


def icinde(lon, lat, halka):
    ic = False; j = len(halka) - 1
    for i in range(len(halka)):
        xi, yi = halka[i]; xj, yj = halka[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi + 1e-12) + xi:
            ic = not ic
        j = i
    return ic


def ulkeler(kaynak):
    out = []
    for f in json.load(open(kaynak, encoding="utf-8"))["features"]:
        kod = f["properties"].get("ADM0_A3") or f["properties"].get("ISO_A3")
        g = f["geometry"]
        for p in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            xs = [c[0] for c in p[0]]; ys = [c[1] for c in p[0]]
            out.append((kod, p, (min(xs), max(xs), min(ys), max(ys))))
    return out


def ulke_bul(U, lon, lat):
    for kod, p, (a, b, c, d) in U:
        if a <= lon <= b and c <= lat <= d and icinde(lon, lat, p[0]) and not any(icinde(lon, lat, h) for h in p[1:]):
            return kod
    return None


def bag(kod, ic, etiket):
    url = REHBER.get(kod)
    if url and Path("." + url + "index.html").exists():
        return '<a class="hs-a" href="%s" aria-label="%s: rehber">%s</a>' % (url, etiket, ic)
    return ic


def harita(U, cikti):
    LON0, LON1, LAT0, LAT1, ADIM = -12.0, 66.0, 12.0, 58.0, 1.0
    KX, OL = math.cos(math.radians(34)), 11.0
    W, H = round((LON1 - LON0) * KX * OL), round((LAT1 - LAT0) * OL)
    xy = lambda lo, la: (round((lo - LON0) * KX * OL, 1), round((LAT1 - la) * OL, 1))
    kodlar = {k for k, *_ in PAZAR}
    yol = {"kara": [], "merkez": [], "pazar": []}
    la = LAT1
    while la >= LAT0:
        lo = LON0
        while lo <= LON1:
            k = ulke_bul(U, lo, la)
            if k:
                x, y = xy(lo, la)
                yol["merkez" if k == "TUR" else "pazar" if k in kodlar else "kara"].append("M%s %sh0" % (x, y))
            lo += ADIM
        la -= ADIM
    ix, iy = xy(*ISTANBUL)
    yay, isaret = [], []
    for kod, tr, ar, en, fa, (lo, la), (dx, dy, hz) in PAZAR:
        x, y = xy(lo, la)
        mx, my = (ix + x) / 2, (iy + y) / 2 - math.hypot(x - ix, y - iy) * 0.18
        yay.append('<path class="hy" d="M%s %sQ%.1f %.1f %s %s" pathLength="1"/>' % (ix, iy, mx, my, x, y))
        # bağlantı derlemede eklenir (araclar/ui_a1plus.py, REHBER); burada yalnız ülke kodu işaretlenir
        isaret.append('<g class="hs" data-k="%s" transform="translate(%s %s)"><circle r="4"/><text x="%d" y="%d" text-anchor="%s" data-tr="%s" data-ar="%s" data-en="%s" data-fa="%s">%s</text></g>'
                      % (kod, x, y, dx, dy, hz, tr, ar, en, fa, tr))
    merkez = ('<g class="hs hs-merkez" transform="translate(%s %s)"><circle class="hs-n" r="10"/><circle r="5"/><text x="0" y="-14" text-anchor="middle" data-tr="Türkiye" data-ar="تركيا" data-en="Türkiye" data-fa="ترکیه">Türkiye</text></g>' % (ix, iy))
    svg = ('<svg class="harita" viewBox="0 0 %d %d" role="img" aria-labelledby="harita-b harita-a" xmlns="http://www.w3.org/2000/svg">'
           '<title id="harita-b">Türkiye merkezli hedef pazarlar</title>'
           '<desc id="harita-a">Türkiye merkezde; hedef pazarlar Libya, Mısır, Lübnan, Irak, İran, Suudi Arabistan, Katar, Birleşik Arap Emirlikleri ve İngiltere. Harita ofis veya şube konumu göstermez.</desc>'
           '<path class="hd hd-kara" d="%s"/><path class="hd hd-pazar" d="%s"/><path class="hd hd-merkez" d="%s"/><g class="hyl">%s</g>%s%s</svg>'
           % (W, H, "".join(yol["kara"]), "".join(yol["pazar"]), "".join(yol["merkez"]), "".join(yay), "".join(isaret), merkez))
    Path(cikti).write_text(svg, encoding="utf-8")
    print("harita.svg", len(svg), "bayt", {k: len(v) for k, v in yol.items()})


def kure(U, cikti):
    """Ortografik küre: merkez Doğu Akdeniz; noktalı kara, ince ağ, İstanbul'dan büyük daire yayları."""
    L0, F0, R, C = math.radians(28), math.radians(34), 196.0, 230.0
    def pr(lo, la, r=R):
        l, f = math.radians(lo), math.radians(la)
        cosc = math.sin(F0) * math.sin(f) + math.cos(F0) * math.cos(f) * math.cos(l - L0)
        x = r * math.cos(f) * math.sin(l - L0)
        y = r * (math.cos(F0) * math.sin(f) - math.sin(F0) * math.cos(f) * math.cos(l - L0))
        return C + x, C - y, cosc
    kodlar = {k for k, *_ in PAZAR}
    yol = {"kara": [], "pazar": [], "merkez": []}
    la = -60.0
    while la <= 80:
        adim = 2.4 / max(0.35, math.cos(math.radians(la)))
        lo = -180.0
        while lo < 180:
            x, y, c = pr(lo, la)
            if c > 0.08:
                k = ulke_bul(U, lo, la)
                if k:
                    yol["merkez" if k == "TUR" else "pazar" if k in kodlar else "kara"].append("M%.1f %.1fh0" % (x, y))
            lo += adim
        la += 2.4
    ag = []
    for lo in range(-180, 180, 20):
        pts = [pr(lo, f) for f in range(-80, 81, 4)]
        ag.append(" ".join(("M" if i == 0 or pts[i - 1][2] <= 0 else "L") + "%.1f %.1f" % (x, y) for i, (x, y, c) in enumerate(pts) if c > 0))
    for f in range(-60, 81, 20):
        pts = [pr(l, f) for l in range(-180, 181, 4)]
        ag.append(" ".join(("M" if i == 0 or pts[i - 1][2] <= 0 else "L") + "%.1f %.1f" % (x, y) for i, (x, y, c) in enumerate(pts) if c > 0))
    def gc(a, b, n=40):
        (l1, f1), (l2, f2) = [(math.radians(p[0]), math.radians(p[1])) for p in (a, b)]
        v1 = (math.cos(f1) * math.cos(l1), math.cos(f1) * math.sin(l1), math.sin(f1))
        v2 = (math.cos(f2) * math.cos(l2), math.cos(f2) * math.sin(l2), math.sin(f2))
        om = math.acos(max(-1, min(1, sum(p * q for p, q in zip(v1, v2)))))
        out = []
        for i in range(n + 1):
            t = i / n
            s1, s2 = math.sin((1 - t) * om) / math.sin(om), math.sin(t * om) / math.sin(om)
            v = [s1 * p + s2 * q for p, q in zip(v1, v2)]
            lo, la = math.degrees(math.atan2(v[1], v[0])), math.degrees(math.asin(v[2]))
            x, y, c = pr(lo, la, R * (1 + 0.42 * math.sin(math.pi * t)))
            out.append("%s%.1f %.1f" % ("M" if i == 0 else "L", x, y))
        return "".join(out)
    yay = "".join('<path class="ky" d="%s" pathLength="1"/>' % gc(ISTANBUL, p[5]) for p in PAZAR)
    ix, iy, _ = pr(*ISTANBUL)
    svg = ('<svg class="hg hg-kure" viewBox="0 0 460 460" aria-hidden="true" focusable="false">'
           '<defs><radialGradient id="kG" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#1FA86D" stop-opacity=".22"/><stop offset=".7" stop-color="#1FA86D" stop-opacity=".05"/><stop offset="1" stop-color="#1FA86D" stop-opacity="0"/></radialGradient></defs>'
           '<circle cx="230" cy="230" r="224" fill="url(#kG)"/><circle class="k-ce" cx="230" cy="230" r="200"/>'
           '<path class="k-ag" d="%s"/><path class="k-d k-kara" d="%s"/><path class="k-d k-pazar" d="%s"/><path class="k-d k-merkez" d="%s"/>'
           '<g class="k-yay">%s</g><circle class="k-ist" cx="%.1f" cy="%.1f" r="4.5"/></svg>'
           % (" ".join(ag), "".join(yol["kara"]), "".join(yol["pazar"]), "".join(yol["merkez"]), yay, ix, iy))
    Path(cikti).write_text(svg, encoding="utf-8")
    print("kure.svg", len(svg), "bayt", {k: len(v) for k, v in yol.items()})


if __name__ == "__main__":
    U = ulkeler(sys.argv[1]); d = Path(sys.argv[2]); d.mkdir(parents=True, exist_ok=True)
    harita(U, d / "harita.svg"); kure(U, d / "kure.svg")
