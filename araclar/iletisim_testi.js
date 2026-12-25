// SNS-ILETISIM-001/002 iletişim testi (19.12.2026; R05: 1400 px altında düğme üst çubukta durur, içerik ve formların üstüne binmez)
// Kullanım (depo kökünde, site yerelde sunulurken): node araclar/iletisim_testi.js http://localhost:8765 [ekran_klasoru]
// Denetlenenler: sabit WhatsApp düğmesi (varlık, dil, hazır mesaj, boyut, etiket), eski numaraların (eski cep, 0212 444 88 87) DOM'da olmaması,
// tel: bağlantılarının yalnız 0538 515 44 54'e gitmesi, bütün wa.me bağlantılarının yeni hatta gitmesi,
// harici WhatsApp isteği / çerez olmaması, düğmenin menü ve etkileşimli öğeleri kapatmaması.
const { chromium } = require('playwright');
const fs = require('fs');
const KOK = process.argv[2] || 'http://localhost:8765';
const EKRAN = process.argv[3] || '';
const YENI = '905385154454';
const ESKI = /532\D{0,3}624\D{0,3}99\D{0,3}33|5326249933|444\D{0,3}88\D{0,3}87|444\D{0,3}8\D{0,3}887|4448887/;  // SNS-ILETISIM-002: 0212 444 88 87 de yasak
const MESAJ = {
  tr: 'Merhaba, SNS Danışmanlık hakkında bilgi almak istiyorum.',
  en: 'Hello, I would like to get information about SNS Danışmanlık.',
  ar: 'مرحباً، أود الاستفسار عن خدمات SNS للاستشارات.',
  fa: 'سلام، مایل هستم درباره خدمات مشاوره SNS اطلاعات بیشتری کسب کنم.',
};
const SAYFALAR = [
  ['tr', '/'], ['tr', '/iletisim/'], ['tr', '/hakkimizda/'], ['tr', '/hesaplama-merkezi/kredi-hesaplama/'], ['tr', '/hesaplama-merkezi/'],
  ['tr', '/yazilar/kurgan-vergi-denetimi/'], ['tr', '/bulten/'],
  ['en', '/en/'], ['en', '/en/contact/'], ['en', '/en/international/'],
  ['ar', '/ar/'], ['ar', '/ar/contact/'], ['ar', '/ar/international/'],
  ['fa', '/fa/'], ['fa', '/fa/contact/'], ['fa', '/fa/international/'],
];
const GORUNUM = { masaustu: { width: 1366, height: 900 }, genis: { width: 1600, height: 900 }, mobil: { width: 390, height: 844, isMobile: true, hasTouch: true } };
let hata = 0, kontrol = 0; const bilgi = [];
const sonuc = [];
function ok(kosul, mesaj) { kontrol++; if (!kosul) { hata++; sonuc.push('HATA  ' + mesaj); } }

(async () => {
  const b = await chromium.launch();
  for (const [gad, vp] of Object.entries(GORUNUM)) {
    const ctx = await b.newContext({ viewport: { width: vp.width, height: vp.height }, isMobile: !!vp.isMobile, hasTouch: !!vp.hasTouch, deviceScaleFactor: vp.isMobile ? 2 : 1 });
    for (const [dil, yol] of SAYFALAR) {
      const p = await ctx.newPage();
      const dis = [];
      p.on('request', r => { if (/whatsapp|wa\.me|elfsight|getbutton|tidio|crisp|tawk/i.test(r.url())) dis.push(r.url()); });
      await p.route(/metricool|cloudflareinsights/, r => r.abort());
      await p.goto(KOK + yol, { waitUntil: 'load' });
      await p.waitForTimeout(150);
      const ad = `${gad} ${dil} ${yol}`;
      const v = await p.evaluate(() => {
        const a = document.querySelector('a.sns-wa');
        const r = a && a.getBoundingClientRect();
        const cs = a && getComputedStyle(a);
        const span = a && a.querySelector('span');
        const spanR = span && span.getBoundingClientRect();
        const hepsi = [...document.querySelectorAll('a[href*="wa.me"], a[href*="whatsapp"]')].map(x => x.href);
        const tel = [...document.querySelectorAll('a[href^="tel:"]')].map(x => x.getAttribute('href'));
        // düğmenin altında kalan etkileşimli öğe (ilk görünümde)
        let ortu = [];
        if (r) {
          const nokta = [[r.left + 4, r.top + r.height / 2], [r.right - 4, r.top + r.height / 2], [r.left + r.width / 2, r.top + 4], [r.left + r.width / 2, r.bottom - 4]];
          for (const el of document.querySelectorAll('a,button,input,select,textarea,[role="button"]')) {
            if (el === a || a.contains(el)) continue;
            const q = el.getBoundingClientRect();
            if (!q.width || !q.height) continue;
            const st = getComputedStyle(el); if (st.visibility === 'hidden' || st.display === 'none') continue;
            if (q.right > r.left && q.left < r.right && q.bottom > r.top && q.top < r.bottom) ortu.push((el.tagName + ' ' + (el.textContent || el.value || el.name || '').trim()).slice(0, 50));
          }
        }
        // içerik sütununun sağ kenarı (A1 Plus: en çok 1248 px, 24 px iç boşluk)
        const icerikKenar = innerWidth > 1296 ? (innerWidth + 1248) / 2 - 24 : null;
        const bant = document.getElementById('kur-bant');
        const bantR = bant && !bant.hidden ? bant.getBoundingClientRect() : null;
        const header = document.querySelector('header');
        const hR = header && header.getBoundingClientRect();
        return {
          basta: !!(a && a.closest('header')), bantVar: !!bant, bantPos: bant && getComputedStyle(bant).position, var: !!a, href: a && a.href, aria: a && a.getAttribute('aria-label'), target: a && a.target, rel: a && a.rel,
          w: r && r.width, h: r && r.height, sag: r && (innerWidth - r.right), alt: r && (innerHeight - r.bottom), pos: cs && cs.position,
          etiketGorunur: !!(spanR && spanR.width > 2), etiket: span && span.textContent,
          dom: document.documentElement.outerHTML, metin: document.body.innerText, hepsi, tel, ortu,
          headerCakisma: !!(hR && r && hR.bottom > r.top && hR.top < r.bottom && hR.right > r.left),
          cerez: document.cookie, icerikKenar, solKenar: r && r.left, altKenar: r && r.bottom, bantUst: bantR && bantR.height ? bantR.top : null,
        };
      });
      ok(v.var, `${ad}: sabit düğme yok`);
      if (v.var) {
        const u = new URL(v.href);
        ok(u.origin + u.pathname === 'https://wa.me/' + YENI, `${ad}: düğme yanlış numara ${v.href}`);
        ok(u.searchParams.get('text') === MESAJ[dil], `${ad}: hazır mesaj dil uyumsuz: ${u.searchParams.get('text')}`);
        if (gad !== 'genis') ok(v.basta && v.pos !== 'fixed', `${ad}: dar ekranda düğme üst çubukta değil (${v.pos})`);
        else ok(v.pos === 'fixed' && v.sag <= 24 && v.alt <= 24, `${ad}: sağ altta sabit değil (sağ ${v.sag}, alt ${v.alt})`);
        ok(!v.bantVar || v.bantPos === 'static', `${ad}: uygulama bildirimi sayfanın üstüne sabitlenmiş (${v.bantPos})`);
        ok(v.ortu.length === 0, `${ad}: düğme etkileşimli öğenin üstünde: ${v.ortu.join(' | ')}`);
        ok(v.aria && /WhatsApp|واتساب|واتس‌اپ/.test(v.aria), `${ad}: erişilebilirlik etiketi yok`);
        ok(v.aria && v.aria.includes(v.etiket), `${ad}: görünen ad etiket içinde değil (label-in-name)`);
        ok(v.target === '_blank' && /noopener/.test(v.rel), `${ad}: yeni sekme/noopener eksik`);
        ok(v.w >= 44 && v.h >= 44, `${ad}: dokunma alanı küçük ${v.w}x${v.h}`);
        if (gad === 'genis') ok(v.etiketGorunur, `${ad}: geniş ekranda etiket görünmüyor`);
        else ok(!v.etiketGorunur && v.w <= 56, `${ad}: kompakt değil (${v.w}px)`);
        if (gad === 'genis') ok(v.icerikKenar === null || v.solKenar >= v.icerikKenar, `${ad}: düğme içerik sütununa taşıyor (düğme sol ${v.solKenar}, içerik sağ ${v.icerikKenar})`);
        ok(v.bantUst === null || v.bantPos === 'static' || v.bantUst >= v.altKenar, `${ad}: düğme uygulama bandıyla çakışıyor`);
        if (gad === 'genis') ok(!v.headerCakisma, `${ad}: düğme menüyle çakışıyor`);
      }
      ok(!ESKI.test(v.dom), `${ad}: eski numara sayfa kaynağında`);
      ok(v.hepsi.every(h => h.startsWith('https://wa.me/' + YENI)), `${ad}: eski/yanlış WhatsApp bağlantısı: ${v.hepsi.filter(h => !h.startsWith('https://wa.me/' + YENI)).join(' ')}`);
      ok(v.tel.every(t => t === 'tel:+905385154454'), `${ad}: tel: bağlantısı kurumsal hatta gitmiyor: ${v.tel.join(' ')}`);  // SNS-ILETISIM-002
      ok(dis.length === 0, `${ad}: harici WhatsApp/widget isteği: ${dis.join(' ')}`);
      ok(!v.cerez, `${ad}: çerez yazıldı: ${v.cerez}`);
      // sayfa sonunda altbilginin son satırı düğmenin altında kalmasın
      const sonKapali = await p.evaluate(async () => {
        scrollTo(0, document.documentElement.scrollHeight); await new Promise(r => setTimeout(r, 120));
        const a = document.querySelector('a.sns-wa'); if (!a) return [];
        const r = a.getBoundingClientRect(); const f = document.querySelector('footer'); if (!f) return [];
        return [...f.querySelectorAll('a,p,span,div')].filter(el => !el.children.length && el.textContent.trim()).filter(el => { const q = el.getBoundingClientRect(); return q.width && q.right > r.left && q.left < r.right && q.bottom > r.top && q.top < r.bottom; }).map(el => el.textContent.trim().slice(0, 40));
      });
      ok(sonKapali.length === 0, `${ad}: sayfa sonunda altbilgi metni düğmenin altında: ${sonKapali.join(' | ')}`);
      if (EKRAN) {
        await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(100);
        const dosya = `${EKRAN}/${gad}-${dil}-${yol.replace(/\//g, '_').replace(/^_|_$/g, '') || 'ana'}.jpg`;
        await p.screenshot({ path: dosya, type: 'jpeg', quality: 82 });
      }
      await p.close();
    }
    // mobil menü açıkken düğme üst çubukta kalır ve menü öğelerini kapatmaz
    if (gad === 'mobil') {
      const p = await ctx.newPage(); await p.route(/metricool|cloudflareinsights/, r => r.abort());
      await p.goto(KOK + '/', { waitUntil: 'load' });
      const btn = await p.$('header button[aria-expanded], header .mm-dugme, header button');
      if (btn) {
        await btn.click(); await p.waitForTimeout(250);
        const kapali = await p.evaluate(() => { const r = document.querySelector('a.sns-wa').getBoundingClientRect(); return [...document.querySelectorAll('header nav a, header nav button, header .menu-btn')].filter(e => { const q = e.getBoundingClientRect(); return q.width && q.right > r.left && q.left < r.right && q.bottom > r.top && q.top < r.bottom; }).length; });
        const menuAcik = await p.evaluate(() => !!document.querySelector('header.acik'));
        ok(menuAcik && kapali === 0, 'mobil: menü açıkken düğme menü öğesini kapatıyor');
        if (EKRAN) await p.screenshot({ path: `${EKRAN}/mobil-tr-menu-acik.jpg`, type: 'jpeg', quality: 82 });
      }
      await p.close();
    }
    await ctx.close();
  }
  await b.close();
  console.log(bilgi.join('\n'));
  console.log(sonuc.join('\n'));
  console.log(`İletişim testi: ${kontrol} kontrol, ${hata} hata (${SAYFALAR.length} sayfa × 3 görünüm)`);
  process.exit(hata ? 1 : 0);
})();
