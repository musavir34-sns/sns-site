"""SNS-UI-008 · Yerel yazı tipleri (SNS-MASTER-R06, 11.12.2026).

Derlenen her sayfada:
1. Google Fonts bağlantıları (preconnect + css2 + noscript) kaldırılır; yerine yazi-tipleri/yazi-tipleri.json'daki
   WOFF2 dosyaları için satır içi @font-face tanımları gelir. Aileler, ağırlık aralıkları ve font-display: swap
   Google Fonts'takiyle aynıdır; görsel tasarım değişmez.
2. Ölçüleri eşitlenmiş yedek yüzler eklenir (SNS ... Yedek): web yazı tipi gelene kadar kullanılan sistem yazı
   tipine web yazı tipinin satır yüksekliği (ascent/descent/line-gap) ve ölçülmüş genişlik oranı (size-adjust) verilir.
   Her sistem yazı tipi (Segoe UI, Arial, Times New Roman, Android'deki Noto Naskh Arabic...) ayrı yüzdür; oranlar
   araclar/yazi_tipi_uret.py içinde ölçüm kaynağıyla birlikte yazılıdır. Yazı tipi gelince satır yükseklikleri değişmez; menü, başlık ve bantlar kaymaz (CLS).
   Yedek yüzlerin unicode-range'i web yazı tipinin içerdiği karakterlerle sınırlıdır; web yazı tipinde olmayan bir
   karakter eskisi gibi genel yedeğe (serif, sans-serif...) düşer. Yazı tipi yüklendikten sonraki görünüm aynıdır.
3. Sayfadaki her font-family listesinde web yazı tipinin hemen arkasına kendi yedeği eklenir.
4. Ön yükleme yalnız AR/FA'da Noto Naskh Arabic arabic (42 KB) ve latin (20 KB; boşluk, rakam, noktalama) dosyaları
   içindir. Ölçüm (11.12.2026, boş önbellek): TR/EN'de ön yükleme kaymayı belirgin azaltmadan LCP'yi 150–250 ms
   geciktiriyordu; AR/FA'da iki dosyanın birlikte erken gelmesi ilk ziyaret CLS hedefini (≤ 0,02) güvenceye alıyor
   (yalnız arabic ön yüklendiğinde boşluk genişliği sonradan değişip FA masaüstünde satır kırılması kayıyordu). Diğer alt kümeler unicode-range sayesinde yalnız gerektiğinde indirilir.
"""
import json
import re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
_VERI = json.loads((KOK / "yazi-tipleri" / "yazi-tipleri.json").read_text(encoding="utf-8"))
_DOSYALAR, _YEDEKLER = _VERI["dosyalar"], _VERI["yedekler"]

GOOGLE = re.compile(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*'
                    r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*'
                    r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*"[^>]*>\s*'
                    r'<noscript><link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*"></noscript>\s*')

ON_YUKLE = {
    "tr": [],
    "en": [],
    "ar": ["noto-naskh-arabic-arabic", "noto-naskh-arabic-latin"],
    "fa": ["noto-naskh-arabic-arabic", "noto-naskh-arabic-latin"],
}


def _css():
    b = []
    for k in _DOSYALAR:
        b.append("@font-face{font-family:'%s';font-style:normal;font-weight:%s;font-display:swap;src:url(%s) format('woff2');unicode-range:%s}"
                 % (k["aile"], k["agirlik"], k["dosya"], k["unicode_range"]))
    for y in _YEDEKLER:
        yerel = ",".join("local('%s')" % ad for ad in y["yerel"])
        b.append("@font-face{font-family:'%s';src:%s;size-adjust:%s%%;ascent-override:%s%%;descent-override:%s%%;line-gap-override:%s%%;unicode-range:%s}"
                 % (y["yedek"], yerel, round(y["size_adjust"] * 100, 2), y["ascent"], y["descent"], y["line_gap"], y["unicode_range"]))
    # TR/EN logo alt satırı (büyük harf, harf aralıklı): yükleme anında daha dar yedek; yazı tipi gelince yine Manrope
    b.append("html[lang=tr] .fb + header > a > span > span:last-child,html[lang=en] .dl-logo small{font-family:Manrope,'SNS Manrope Dar','SNS Manrope Dar 2','SNS Manrope Yedek 3',sans-serif}")
    return '<style id="yazi-tipleri">' + "".join(b) + "</style>\n"


_CSS = _css()
_AILE = {"fraunces": "Fraunces", "manrope": "Manrope", "jetbrains mono": "JetBrains Mono", "noto naskh arabic": "Noto Naskh Arabic"}
_YEDEK_ADI = {}
for _y in _YEDEKLER:
    if not _y.get("ozel"):
        _YEDEK_ADI.setdefault(_y["aile"], []).append(_y["yedek"])
_BILDIRIM = re.compile(r"(font-family\s*:\s*|font\s*:\s*[^;\"}{]*?\d(?:px|em|rem|%)?(?:/[\d.]+\w*)?\s+)([^;\"}{]+)")
_OGE = re.compile(r"""(?P<t>'|")?(?P<ad>Fraunces|Manrope|JetBrains Mono|Noto Naskh Arabic)(?P=t)?""")


def _liste(m):
    on, liste = m.group(1), m.group(2)
    if "Yedek" in liste:
        return m.group(0)

    def ekle(o):
        return o.group(0) + "".join(",'%s'" % y for y in _YEDEK_ADI[_AILE[o.group("ad").lower()]])
    return on + _OGE.sub(ekle, liste)


def _css_duzelt(css):
    # @font-face blokları hariç bütün font-family / font kısaltma bildirimlerine yedek aile eklenir
    parcalar = re.split(r"(@font-face\s*\{[^}]*\})", css)
    return "".join(p if p.startswith("@font-face") else _BILDIRIM.sub(_liste, p) for p in parcalar)


def _html_duzelt(t):
    t = re.sub(r"(<style\b[^>]*>)(.*?)(</style>)", lambda m: m.group(1) + _css_duzelt(m.group(2)) + m.group(3), t, flags=re.S)
    return re.sub(r'(\sstyle=")([^"]*)(")', lambda m: m.group(1) + _css_duzelt(m.group(2)) + m.group(3), t)


def _yedek_ekle(t):
    """Yalnız CSS bağlamları değişir: <style> blokları ve style="..." öznitelikleri. <script> blokları önce ayrılır ve
    hiç dokunulmaz (betik içindeki HTML dizeleri ve yazı tipi tanımları olduğu gibi kalır; tırnak eklemek betiği bozardı)."""
    parcalar = re.split(r"(<script\b[^>]*>.*?</script>)", t, flags=re.S)
    return "".join(p if p.startswith("<script") else _html_duzelt(p) for p in parcalar)


def dil(t):
    m = re.search(r'<html lang="([a-z]{2})', t)
    return m.group(1) if m else "tr"


def on_yukleme(d):
    return "".join('<link rel="preload" href="/yazi-tipleri/%s.woff2" as="font" type="font/woff2" crossorigin>\n' % ad
                   for ad in ON_YUKLE.get(d, ON_YUKLE["tr"]))


def uygula(t):
    """Google Fonts bloğunu yerel yazı tipi bloğuyla değiştirir ve yedek aileleri ekler. Blok yoksa sayfaya dokunmaz."""
    if not GOOGLE.search(t):
        return t
    t = _yedek_ekle(t)
    return GOOGLE.sub(lambda _m: on_yukleme(dil(t)) + _CSS, t, count=1)
