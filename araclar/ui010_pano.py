"""SNS-UI-010-R03 · önizleme panosu (index.html): A1 Plus ↔ Signature canlı karşılaştırma, ikon panosu, kararlar ve testler.
Kullanım: python3 araclar/ui010_pano.py <önizleme_klasörü> <test_özeti.json>
"""
import html, json, sys
sys.path.insert(0, "araclar")
import ui_signature_ikon as I

C, TJ = sys.argv[1], sys.argv[2]
T = json.load(open(TJ, encoding="utf-8"))
e = html.escape
SAYFA = [("index.html", "Ana sayfa (TR) · C giriş + Atlas"), ("hesaplama-merkezi/index.html", "Hesaplama Merkezi dizini"),
         ("hesaplama-merkezi/ithalat-maliyeti/index.html", "Araç: İthalat maliyeti"), ("hesaplama-merkezi/kar-marji/index.html", "Araç: Kâr marjı"),
         ("hizmetler/index.html", "Hizmetler"), ("uluslararasi-ticaret/index.html", "Uluslararası ticaret"),
         ("yazilar/hizmet-ihracati-yuzde-100-kazanc-indirimi/index.html", "Yazı: %100 kazanç indirimi"),
         ("hakkimizda/index.html", "Hakkımızda"), ("iletisim/index.html", "İletişim"),
         ("en/index.html", "Ana sayfa (EN)"), ("ar/index.html", "Ana sayfa (AR · RTL)"), ("fa/index.html", "Ana sayfa (FA · RTL)")]
RENK = [("#171B1A", "Ana koyu zemin", "giriş alanı, kur bandı, WhatsApp"), ("#0E4B36", "Orman yeşili", "yapısal panel: dizin, vurgu sonucu"),
        ("#1FA86D", "SNS yeşili", "vurgu, aktif durum, birincil düğme zemini"), ("#2B2F33", "Logonun koyu çubuğu", "ince ayırıcı çizgiler"),
        ("#F6F4EF", "Açık zemin", "okuma alanları, Atlas"), ("#A6A39A", "Nötr taş", "yalnız süs çizgileri")]

ikon_satir = ""
for k, (ad, _) in I.IKON.items():
    hucre = "".join('<td>%s</td>' % I.satir_ici(k, b) for b in (16, 24, 32, 40))
    koyu = '<td class="k" style="--i1:#F6F4EF;--i2:#8FD3B3;--i3:#1FA86D;--i0:#0E4B36">%s</td>' % I.satir_ici(k, 40, "#0E4B36")
    yk = '<td class="yk" style="--i1:#000;--i2:#000;--i3:#000;--i0:#fff">%s</td>' % I.satir_ici(k, 40, "#fff")
    ikon_satir += '<tr><th scope="row">%s</th>%s%s%s</tr>' % (e(ad), hucre, koyu, yk)

test = "".join('<tr><td>%s</td><td>%s</td><td class="%s">%s</td></tr>' % (e(a), e(b), "iy" if c else "uy", "geçti" if c else "bakınız") for a, b, c in T["testler"])
renk = "".join('<li><span style="background:%s"></span><b>%s</b><code>%s</code><small>%s</small></li>' % (h, e(a), h, e(n)) for h, a, n in RENK)
secenek = "".join('<option value="%s">%s</option>' % (y, e(a)) for y, a in SAYFA)
acik = "".join("<li>%s</li>" % e(x) for x in T["acik"])

H = f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SNS Signature prototipi (R03)</title>
<meta name="claude:search" content="SNS Danışmanlık web sitesi için Signature tasarım prototipinin önizleme panosu. Mevcut A1 Plus tasarımı ile yeni tasarımı aynı sayfada, masaüstü ve mobil genişliklerde yan yana açarak karşılaştırma; özgün ikon panosu, renk sistemi, test sonuçları ve açık kararlar. Koyu antrasit ve orman yeşili, keskin kenarlı, serif başlıklı kurumsal görünüm.">
<style>
@font-face{{font-family:Fraunces;src:url(signature/yazi-tipleri/fraunces-latin-ext.woff2) format("woff2");font-weight:100 900;font-display:swap}}
@font-face{{font-family:Fraunces;src:url(signature/yazi-tipleri/fraunces-latin.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:U+0000-00FF}}
@font-face{{font-family:Manrope;src:url(signature/yazi-tipleri/manrope-latin-ext.woff2) format("woff2");font-weight:200 800;font-display:swap}}
@font-face{{font-family:Manrope;src:url(signature/yazi-tipleri/manrope-latin.woff2) format("woff2");font-weight:200 800;font-display:swap;unicode-range:U+0000-00FF}}
:root{{color-scheme:light;--z:#171B1A;--o:#0E4B36;--y:#1FA86D;--ym:#157A4F;--a:#F6F4EF;--c:#DDD8CC;--m:#1E2321;--i:#575C59}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--a);color:var(--m);font:16px/1.55 Manrope,system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3{{font-family:Fraunces,Georgia,serif;font-weight:400;line-height:1.08;margin:0}}a{{color:var(--ym)}}
.ic{{max-width:1320px;margin:0 auto;padding:0 20px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body>
<style>
.ust{{background:var(--z);color:#E9ECE8;padding:34px 0 26px}}.ust h1{{font-size:clamp(30px,4vw,46px);color:#fff;font-weight:300}}
.ust p{{margin:10px 0 0;max-width:820px;color:#B4BBB6}}.dur{{display:inline-block;margin-bottom:14px;border-inline-start:3px solid var(--y);padding:2px 10px;color:#47D49A;font-weight:600;font-size:14px}}
.ust b{{color:#fff}}
</style>
<header class="ust"><div class="ic"><span class="dur">Yalnız önizleme · canlı sitede değil</span>
<h1>SNS Signature — C + A + Finansal Dizin</h1>
<p>Aşağıdaki çerçevede gerçek sayfalar çalışır hâlde açılır: menüler, araç araması, hesap araçları ve WhatsApp bağlantısı. <b>Bir sayfa ve genişlik seçin; “Yan yana” ile mevcut A1 Plus tasarımıyla karşılaştırın.</b> Pakette olmayan bağlantılar canlı siteye (A1 Plus) gider. Dal: <code>taslak/ui010-signature-r03</code> · {e(T["commit"])}</p></div></header>
<style>
.arac{{position:sticky;top:0;z-index:5;background:var(--a);border-bottom:1px solid var(--m)}}
.arac .ic{{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:end;padding-block:12px}}
.arac label{{display:flex;flex-direction:column;gap:4px;font-size:12px;font-weight:600;letter-spacing:.08em;color:var(--i)}}
select,.sek button{{height:44px;font:500 15px Manrope,sans-serif;border:1px solid #8A877F;background:#fff;color:var(--m);border-radius:0;padding:0 10px}}
.sek{{display:flex}}.sek button{{cursor:pointer;margin-inline-end:-1px}}.sek button[aria-pressed=true]{{background:var(--o);border-color:var(--o);color:#fff}}
:focus-visible{{outline:2px solid var(--ym);outline-offset:2px}}
.sahne{{padding:18px 0 34px}}.sahne .ic{{display:grid;gap:16px}}.sahne.iki .ic{{grid-template-columns:1fr 1fr}}
.cer{{background:#fff;border:1px solid var(--c);overflow:hidden;position:relative}}.cer h3{{font:600 13px Manrope,sans-serif;letter-spacing:.1em;padding:8px 12px;margin:0;border-bottom:1px solid var(--c);display:flex;justify-content:space-between}}
.cer h3 a{{font-weight:500;letter-spacing:0}}.kap{{position:relative;overflow:hidden;margin:0 auto}}
.kap iframe{{border:0;display:block;transform-origin:0 0;background:#fff}}
@media (max-width:800px){{.sahne.iki .ic{{grid-template-columns:1fr}}}}
</style>
<nav class="arac" aria-label="Önizleme ayarları"><div class="ic">
<label>Sayfa<select id="sy">{secenek}</select></label>
<label>Görünüm<span class="sek" id="gr"><button type="button" data-v="signature" aria-pressed="true">Signature</button><button type="button" data-v="a1plus" aria-pressed="false">A1 Plus</button><button type="button" data-v="iki" aria-pressed="false">Yan yana</button></span></label>
<label>Genişlik<span class="sek" id="gn"><button type="button" data-w="1440" aria-pressed="true">1440</button><button type="button" data-w="1024" aria-pressed="false">1024</button><button type="button" data-w="768" aria-pressed="false">768</button><button type="button" data-w="390" aria-pressed="false">390</button><button type="button" data-w="360" aria-pressed="false">360</button></span></label>
</div></nav>
<main class="sahne" id="sahne"><div class="ic" id="cerceveler"></div></main>
<style>
.bol{{padding:44px 0;border-top:1px solid var(--m)}}.bol h2{{font-size:clamp(26px,3vw,36px);margin-bottom:8px}}.bol>.ic>p{{max-width:760px;color:var(--i);margin:0 0 20px}}
.pano{{width:100%;border-collapse:collapse;background:#fff}}.pano th,.pano td{{border-bottom:1px solid var(--c);padding:10px 12px;text-align:start;vertical-align:middle}}
.pano thead th{{font-size:12px;letter-spacing:.08em;color:var(--i);font-weight:600}}.pano td.k{{background:#0E4B36}}.pano td.yk{{background:#fff;outline:1px solid #000;outline-offset:-1px}}
.scroll{{overflow-x:auto}}
.renk{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));border-top:1px solid var(--c)}}
.renk li{{padding:14px 12px;border-bottom:1px solid var(--c);display:grid;grid-template-columns:44px 1fr;column-gap:12px}}.renk span{{grid-row:span 3;width:44px;height:44px;border:1px solid #0002}}
.renk code{{font-size:13px;color:var(--i)}}.renk small{{color:var(--i)}}
.tt{{width:100%;border-collapse:collapse;background:#fff;font-size:15px}}.tt td{{border-bottom:1px solid var(--c);padding:9px 12px}}.iy{{color:var(--ym);font-weight:700}}.uy{{color:#8A5A00;font-weight:700}}
.acik li{{margin:0 0 8px}}
</style>
<section class="bol" aria-labelledby="b-ikon"><div class="ic"><h2 id="b-ikon">SNS özgün ikon ailesi</h2>
<p>Dokuz Hesaplama Merkezi kategorisi için 48 birimlik tek ızgarada, yalnız dikdörtgen ve çubuklarla çizildi (logodaki beş çubuklu S'nin dili). Hazır ikon kütüphanesi veya dış CDN yok; tek dosya: <code>/tasarim/ikonlar.svg</code>. Bitişik metin olduğu için ekran okuyucuya süs olarak bildirilir.</p>
<div class="scroll"><table class="pano"><thead><tr><th>Kategori</th><th>16 px</th><th>24 px</th><th>32 px</th><th>40 px</th><th>Orman zemin</th><th>Yüksek kontrast</th></tr></thead><tbody>{ikon_satir}</tbody></table></div>
<p style="margin-top:12px">Gözlem: 16 px'de “Dış ticaret” konteyner olukları ve “Belge” satırları seçilemiyor; bu boyutta işaret yalnız bitişik metinle kullanılmalı (sitede en küçük kullanım 26 px).</p></div></section>
<section class="bol" aria-labelledby="b-renk"><div class="ic"><h2 id="b-renk">Renk sistemi</h2>
<p>Önerilen palet aynen kullanıldı. Metin için iki erişilebilir yardımcı ton eklendi: açık zeminde yeşil bağlantı #157A4F (4,86:1), koyu zeminde yeşil metin #47D49A (9,23:1). SNS yeşili #1FA86D açık zeminde 2,78:1 olduğu için yalnız süs ve düğme zemini olarak kullanılıyor.</p>
<ul class="renk">{renk}</ul></div></section>
<section class="bol" aria-labelledby="b-test"><div class="ic"><h2 id="b-test">Testler</h2>
<p>Yerel ölçümler, aynı koşullarda A1 Plus (ana dal) ile Signature (taslak dal) karşılaştırmasıdır; saha verisi değildir.</p>
<table class="tt"><tbody>{test}</tbody></table></div></section>
<section class="bol" aria-labelledby="b-acik"><div class="ic"><h2 id="b-acik">Kararınızı bekleyen konular</h2><ol class="acik">{acik}</ol>
<p style="color:var(--i)">Bu prototip yayın onayı değildir. Canlıya alma için ayrı uygulama/yayın emri gerekir.</p></div></section>
<script>
{{
const sy=document.getElementById('sy'),cer=document.getElementById('cerceveler'),sahne=document.getElementById('sahne');
let v='signature',w=1440;
const ad={{signature:'SIGNATURE (önerilen)',a1plus:'A1 PLUS (yayındaki)'}};
function ciz(){{
  const sur=v==='iki'?['a1plus','signature']:[v];sahne.classList.toggle('iki',v==='iki');
  cer.innerHTML=sur.map(s=>'<div class="cer"><h3><span>'+ad[s]+' · '+w+' px</span><a href="'+s+'/'+sy.value+'" target="_blank" rel="noopener">Tam ekran aç ↗</a></h3><div class="kap"><iframe title="'+ad[s]+' önizlemesi" loading="lazy" src="'+s+'/'+sy.value+'"></iframe></div></div>').join('');
  olc();
}}
function olc(){{
  cer.querySelectorAll('.kap').forEach(k=>{{const f=k.querySelector('iframe');const g=k.parentElement.clientWidth;const o=Math.min(1,g/w);const h=w<768?844:900;
    f.style.width=w+'px';f.style.height=(h*1.6)+'px';f.style.transform='scale('+o+')';k.style.width=(w*o)+'px';k.style.height=(h*1.6*o)+'px';}});
}}
function sec(id,fn){{document.getElementById(id).addEventListener('click',ev=>{{const b=ev.target.closest('button');if(!b)return;
  b.parentElement.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));fn(b);ciz();}})}}
sec('gr',b=>v=b.dataset.v);sec('gn',b=>w=+b.dataset.w);sy.addEventListener('change',ciz);
const ro=new ResizeObserver(olc);ro.observe(cer);ciz();
}}
</script></body></html>
"""
open(C + "/index.html", "w", encoding="utf-8").write(H)
print("pano yazıldı", len(H))
