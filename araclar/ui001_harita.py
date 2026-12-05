"""SNS-UI-001 prototipi: Türkiye merkezli bölge haritası (noktalı SVG, kütüphanesiz).

Veri: Natural Earth 1:110m ülke sınırları (kamu malı), ne_110m_admin_0_countries.geojson.
Kullanım: python3 araclar/ui001_harita.py <geojson> <cikti.svg>
Çıktı tek bir SVG: gri kara noktaları, vurgulu ülke noktaları, İstanbul'dan yaylar ve etiketler.
"""
import json, math, sys

LON0, LON1, LAT0, LAT1 = -12.0, 66.0, 12.0, 50.0      # bölge (Kuzey Afrika, Avrupa'nın güneyi, Orta Doğu, Körfez)
ADIM = 1.0                                             # nokta aralığı (derece)
KX = math.cos(math.radians(31))                         # eşdikdörtgen, orta enlem düzeltmesi
OLCEK = 12.0                                           # px / derece
W = round((LON1 - LON0) * KX * OLCEK); H = round((LAT1 - LAT0) * OLCEK)

def xy(lon, lat):
    return round((lon - LON0) * KX * OLCEK, 1), round((LAT1 - lat) * OLCEK, 1)

ANA = {"TUR": "merkez", "LBY": "ana", "QAT": "ana", "IRQ": "ana", "IRN": "ikinci", "EGY": "ikinci", "LBN": "ikinci"}
SEHIR = [  # (ad_tr, ad_en, ad_ar, lon, lat, sinif)
    ("İstanbul", "Istanbul", "إسطنبول", 28.98, 41.01, "merkez"),
    ("Trablus", "Tripoli", "طرابلس", 13.19, 32.89, "ana"),
    ("Doha", "Doha", "الدوحة", 51.53, 25.29, "ana"),
    ("Bağdat", "Baghdad", "بغداد", 44.37, 33.31, "ana"),
    ("Tahran", "Tehran", "طهران", 51.39, 35.69, "ikinci"),
    ("Kahire", "Cairo", "القاهرة", 31.24, 30.04, "ikinci"),
    ("Beyrut", "Beirut", "بيروت", 35.50, 33.89, "ikinci"),
]

def icinde(lon, lat, halka):
    ic = False; j = len(halka) - 1
    for i in range(len(halka)):
        xi, yi = halka[i]; xj, yj = halka[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi + 1e-12) + xi:
            ic = not ic
        j = i
    return ic

def poligonlar(g):
    if g["type"] == "Polygon": return [g["coordinates"]]
    if g["type"] == "MultiPolygon": return g["coordinates"]
    return []

def main(kaynak, cikti):
    ulke = []
    for f in json.load(open(kaynak, encoding="utf-8"))["features"]:
        kod = f["properties"].get("ADM0_A3") or f["properties"].get("ISO_A3")
        for p in poligonlar(f["geometry"]):
            xs = [c[0] for c in p[0]]; ys = [c[1] for c in p[0]]
            if max(xs) < LON0 - 2 or min(xs) > LON1 + 2 or max(ys) < LAT0 - 2 or min(ys) > LAT1 + 2: continue
            ulke.append((kod, p, (min(xs), max(xs), min(ys), max(ys))))
    yol = {"kara": [], "merkez": [], "ana": [], "ikinci": []}
    lat = LAT1
    while lat >= LAT0:
        lon = LON0
        while lon <= LON1:
            for kod, p, (a, b, c, d) in ulke:
                if a <= lon <= b and c <= lat <= d and icinde(lon, lat, p[0]) and not any(icinde(lon, lat, h) for h in p[1:]):
                    x, y = xy(lon, lat); yol[ANA.get(kod, "kara")].append("M%s %sh0" % (x, y)); break
            lon += ADIM
        lat -= ADIM
    ist = xy(28.98, 41.01)
    yaylar = []
    for ad, en, ar, lo, la, s in SEHIR[1:]:
        x, y = xy(lo, la); mx, my = (ist[0] + x) / 2, (ist[1] + y) / 2 - abs(x - ist[0]) * 0.22 - 18
        yaylar.append('<path class="hy hy-%s" d="M%s %sQ%.1f %.1f %s %s" pathLength="1"/>' % (s, ist[0], ist[1], mx, my, x, y))
    noktalar = "".join('<g class="hs hs-%s" transform="translate(%s %s)"><circle r="5"/><circle class="hs-n" r="11"/><text x="9" y="-9" data-en="%s" data-ar="%s">%s</text></g>'
                       % (s, *xy(lo, la), en, ar, ad) for ad, en, ar, lo, la, s in SEHIR)
    svg = ('<svg class="harita" viewBox="0 0 %d %d" role="img" aria-labelledby="harita-b harita-a" xmlns="http://www.w3.org/2000/svg">'
           '<title id="harita-b">Türkiye merkezli hizmet bölgesi</title><desc id="harita-a">İstanbul\'dan Libya, Katar ve Irak\'a (ihracat ve dış ticaret işlemleri) ile İran, Mısır ve Lübnan\'a (yabancı sermayeli şirket ortakları) bağlantılar.</desc>'
           '<path class="hd hd-kara" d="%s"/><path class="hd hd-ikinci" d="%s"/><path class="hd hd-ana" d="%s"/><path class="hd hd-merkez" d="%s"/>%s%s</svg>'
           % (W, H, "".join(yol["kara"]), "".join(yol["ikinci"]), "".join(yol["ana"]), "".join(yol["merkez"]), "".join(yaylar), noktalar))
    open(cikti, "w", encoding="utf-8").write(svg)
    print(cikti, len(svg), "bayt;", {k: len(v) for k, v in yol.items()}, "nokta")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
