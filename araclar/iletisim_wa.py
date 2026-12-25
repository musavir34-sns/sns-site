"""SNS-ILETISIM-001 · Kurumsal WhatsApp iletişimi (19.12.2026)

Sitedeki bütün WhatsApp bağlantıları ve sağ alttaki sabit WhatsApp düğmesi buradan üretilir.
- SNS-ILETISIM-002 (19.12.2026, Serdar Bey kararı): sitede tek numara 0538 515 44 54; hem telefon hem WhatsApp.
  0212 444 88 87 (TVS hattı) ve eski cep numarası sitede yer almaz.
- Harici widget, takip kodu veya çerez yoktur; düğme düz bir bağlantıdır.
- Mesaj, ziyaretçinin diline göre önceden doldurulur; gönderimi ziyaretçi yapar.
"""
from urllib.parse import quote

NUMARA = "905385154454"  # Turkcell eSIM, WhatsApp Business (kurumsal hat)
TEMEL = "https://wa.me/" + NUMARA

MESAJ = {
    "tr": "Merhaba, SNS Danışmanlık hakkında bilgi almak istiyorum.",
    "en": "Hello, I would like to get information about SNS Danışmanlık.",
    "ar": "مرحباً، أود الاستفسار عن خدمات SNS للاستشارات.",
    "fa": "سلام، مایل هستم درباره خدمات مشاوره SNS اطلاعات بیشتری کسب کنم.",
}
# görünen kısa etiket (masaüstü) ve ekran okuyucu etiketi
ETIKET = {"tr": "WhatsApp", "en": "WhatsApp", "ar": "واتساب", "fa": "واتس‌اپ"}
ARIA = {
    "tr": "WhatsApp ile iletişim (yeni sekmede açılır)",
    "en": "Contact us on WhatsApp (opens in a new tab)",
    "ar": "تواصل معنا عبر واتساب (يُفتح في علامة تبويب جديدة)",
    "fa": "تماس با ما از طریق واتس‌اپ (در زبانه جدید باز می‌شود)",
}


def baglanti(dil="tr"):
    """Dile göre önceden doldurulmuş mesajlı wa.me adresi (HTML içinde &amp; gerekmez; tek parametre)."""
    return TEMEL + "?text=" + quote(MESAJ.get(dil, MESAJ["tr"]), safe="")


# WhatsApp simgesi (Simple Icons, CC0)
SIMGE = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>')

# A1 Plus paleti: koyu #2B2F33, yeşil #3DDC97. z-index 24: mobil menü perdesinin (25) ve uygulama bandının (60) altında.
# Masaüstünde içerik en çok 1248 px genişlikte ortalanır; düğme içerik kenarına taşmasın diye
# 1520 px altında yalnız simge (50 px daire), üstünde simge + "WhatsApp" etiketi gösterilir.
CSS = (".sns-wa{position:fixed;right:calc(20px + env(safe-area-inset-right,0px));bottom:calc(20px + env(safe-area-inset-bottom,0px));z-index:24;"
       "display:inline-flex;align-items:center;justify-content:center;gap:10px;width:50px;height:50px;padding:0;border-radius:999px;background:#2B2F33;color:#FFFFFF;"
       "border:1px solid #3DDC97;box-shadow:0 6px 18px rgba(20,24,28,.22);font:600 15px/1 Manrope,system-ui,sans-serif;letter-spacing:.01em;text-decoration:none}"
       ".sns-wa svg{width:24px;height:24px;flex:none;fill:#3DDC97}"
       ".sns-wa span{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}"
       ".sns-wa:hover{background:#1F2326;color:#FFFFFF}"
       ".sns-wa:focus-visible{outline:3px solid #157A4F;outline-offset:3px}"
       "@media (min-width:1520px){.sns-wa{width:auto;padding:0 20px 0 15px}.sns-wa span{position:static;width:auto;height:auto;margin:0;overflow:visible;clip:auto}}"
       "@media (max-width:760px){.sns-wa{right:calc(14px + env(safe-area-inset-right,0px));bottom:calc(14px + env(safe-area-inset-bottom,0px))}"
       "footer{padding-bottom:calc(72px + env(safe-area-inset-bottom,0px))!important}}"
       # Hesaplama Merkezi "ana ekrana ekle" bandı açıkken düğme bandın üstüne çıkar; mobil menü açıkken gizlenir
       "body:has(#kur-bant:not([hidden])) .sns-wa{bottom:calc(118px + env(safe-area-inset-bottom,0px))}"
       "body:has(header.acik) .sns-wa{display:none}"
       "@media print{.sns-wa{display:none!important}}")


def dugme(dil="tr"):
    return ('<a class="sns-wa" href="%s" target="_blank" rel="noopener" aria-label="%s" title="%s" lang="%s">%s<span>%s</span></a>\n'
            % (baglanti(dil), ARIA[dil], ARIA[dil].split(" (")[0], dil, SIMGE, ETIKET[dil]))


def uygula(t, hedef):
    """Üretilen her normal sayfaya sabit WhatsApp düğmesini ekler (bir kez)."""
    if 'class="sns-wa"' in t or "</body>" not in t:
        return t
    dil = next((d for d in ("en", "ar", "fa") if hedef.startswith(d + "/")), "tr")
    t = t.replace("</head>", "<style>" + CSS + "</style>\n</head>", 1)
    return t.replace("</body>", dugme(dil) + "</body>", 1)
