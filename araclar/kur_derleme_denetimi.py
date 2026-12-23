"""Kur botu derleme denetimi (SNS-MASTER-R04 madde 2, 11.12.2026).

Kur botu yeni TCMB bülteninden sonra sayfaları yeniden üretir. Bu betik, yeniden üretimin
yalnızca kur bandını (ve günü dolan gündem öğelerini) değiştirdiğini doğrular:

- Değişebilecek dosyalar: kurlar.json ve *.html.
- HTML'de değişebilecek bölümler: kur bandı (<div class="fb fb-hareket" ...>) ve SNS Gündem bandı (<nav class="sg" ...>);
  bantlar satırın neresinde olursa olsun dengeli etiket eşlemesiyle çıkarılır, kalan metin aynı olmalıdır.
- Başlık, açıklama, canonical, hreflang, JSON-LD (Article dateModified dahil), H1, ana metin ve
  sitemap.xml lastmod değerleri değişmemelidir.
- Kur bandındaki tarih kurlar.json'daki TCMB bülten tarihiyle aynı olmalıdır.

Çıkış kodu 0: denetim geçti, sayfalar kaydedilebilir. 1: denetim geçmedi; iş akışı sayfaları geri alır,
yalnız kurlar.json'ı kaydeder (sitedeki JavaScript güncel kuru yine gösterir).
Kullanım (depo kökünde, sayfala.py çalıştıktan sonra): python3 araclar/kur_derleme_denetimi.py
"""
import json
import re
import subprocess
import sys

IZINLI_SATIR = (re.compile(r'^\s*<div class="fb fb-hareket"'), re.compile(r'^\s*(</header>)?<nav class="sg[ "]'))


# SNS-MASTER-R09 madde 9 (23.12.2026): R05 katmanında ana sayfa ve Hesaplama Merkezi'nde SNS Gündem bandı
# satır başında değil, başka bir öğeyle aynı satırda yer alıyor. Satır başı kuralı bu iki sayfada gündem
# değiştiğinde denetimi yanlışlıkla düşürüyordu. Denetim artık bantları dengeli etiket eşlemesiyle çıkarıp
# geri kalan sayfa metnini karşılaştırır; bant dışındaki her değişiklik yine hata sayılır.
BANT_BASLARI = (re.compile(r'<div class="fb fb-hareket"'), re.compile(r'<nav class="sg[ "]'))


def _ogeyi_cikar(metin, bas):
    """bas konumunda başlayan öğeyi (aynı adlı iç içe etiketleri sayarak) kapanışıyla birlikte çıkarır."""
    ad = re.match(r"<([a-z0-9]+)", metin[bas:]).group(1)
    desen = re.compile(r"<(/?)%s\b[^>]*>" % ad)
    derinlik = 0
    for m in desen.finditer(metin, bas):
        derinlik += -1 if m.group(1) else 1
        if derinlik == 0:
            return metin[:bas] + "\x00BANT\x00" + metin[m.end():], metin[bas:m.end()]
    raise ValueError("kapanmayan bant öğesi")


def bantsiz(metin):
    """Kur ve gündem bantları çıkarılmış metni ve kur bantlarının listesini döndürür."""
    kur_bantlari = []
    for i, desen in enumerate(BANT_BASLARI):
        while True:
            m = desen.search(metin)
            if not m:
                break
            metin, oge = _ogeyi_cikar(metin, m.start())
            if i == 0:
                kur_bantlari.append(oge)
    return metin, kur_bantlari


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def main():
    hatalar = []
    degisen = [s for s in git("diff", "--name-only").splitlines() if s]
    for f in degisen:
        if f != "kurlar.json" and not f.endswith(".html"):
            hatalar.append("izin dışı dosya değişti: " + f)
    tarih = json.load(open("kurlar.json", encoding="utf-8")).get("tarih", "")
    if not re.fullmatch(r"\d{2}\.\d{2}\.\d{4}", tarih or ""):
        hatalar.append("kurlar.json bülten tarihi geçersiz: %r" % tarih)
    html_sayisi = 0
    for f in degisen:
        if not f.endswith(".html"):
            continue
        html_sayisi += 1
        try:
            onceki, _ = bantsiz(git("show", "HEAD:" + f))
            simdiki, kur_bantlari = bantsiz(open(f, encoding="utf-8").read())
        except (ValueError, subprocess.CalledProcessError) as e:
            hatalar.append("%s: bantlar ayrıştırılamadı (%s)" % (f, e))
            continue
        if onceki != simdiki:
            n = min(len(onceki), len(simdiki))
            i = next((k for k in range(n) if onceki[k] != simdiki[k]), n)
            hatalar.append("%s: kur/gündem bandı dışında değişiklik: %s" % (f, simdiki[max(0, i - 40):i + 80].replace("\n", " ")))
            continue
        if any('data-tarih="%s"' % tarih not in b for b in kur_bantlari):
            hatalar.append("%s: kur bandı tarihi bülten tarihiyle (%s) aynı değil" % (f, tarih))
    if hatalar:
        print("KUR DERLEME DENETİMİ GEÇMEDİ (%d sorun):" % len(hatalar))
        for h in hatalar[:20]:
            print(" -", h)
        sys.exit(1)
    print("Kur derleme denetimi geçti: bülten %s, %d sayfada yalnız kur/gündem bandı değişti." % (tarih, html_sayisi))


if __name__ == "__main__":
    main()
