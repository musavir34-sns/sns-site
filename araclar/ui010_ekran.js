// SNS-UI-010-R03 · karşılaştırma ekranları (A1 Plus ve Signature aynı betikle çekilir)
// Kullanım: node araclar/ui010_ekran.js <kök_url> <çıktı_klasörü> [hizli]
// Ölçüm kodları localhost'ta zaten çalışmaz; yine de istekler engellenir. Animasyonlar ekran için durdurulur.
const { chromium } = require('playwright');
const fs = require('fs');
const KOK = process.argv[2], CIKTI = process.argv[3], HIZLI = process.argv[4] === 'hizli';
fs.mkdirSync(CIKTI, { recursive: true });
// [ad, yol, genişlik listesi, seçenek]
const EKRANLAR = [
  ['01-ana-tr', '/', [1440, 1024, 768, 390, 360], { tam: true }],
  ['02-menu-hesaplama', '/', [1440, 1024], { menu: 'Hesaplama Merkezi' }],
  ['02-menu-hesaplama-mobil', '/', [390], { mobilMenu: 'Hesaplama Merkezi' }],
  ['03-hesaplama-merkezi', '/hesaplama-merkezi/', [1440, 390, 360], { tam: true }],
  ['04-ithalat-maliyeti', '/hesaplama-merkezi/ithalat-maliyeti/', [1440, 390], { tam: true }],
  ['05-kar-marji', '/hesaplama-merkezi/kar-marji/', [1440, 390], { tam: true }],
  ['06-menu-hizmetler', '/', [1440], { menu: 'Hizmetler' }],
  ['07-hizmetler', '/hizmetler/', [1440, 390], { tam: true }],
  ['08-yazi', '/yazilar/hizmet-ihracati-yuzde-100-kazanc-indirimi/', [1440, 390], { tam: true }],
  ['09-hakkimizda', '/hakkimizda/', [1440, 390], { tam: true }],
  ['10-iletisim', '/iletisim/', [1440, 390], { tam: true }],
  ['11-ana-en', '/en/', [1440, 390], { tam: true }],
  ['12-ana-ar', '/ar/', [1440, 390], { tam: true }],
  ['13-ana-fa', '/fa/', [1440, 390], { tam: true }],
  ['14-uluslararasi', '/uluslararasi-ticaret/', [1440, 390], { tam: true }],
];
(async () => {
  const b = await chromium.launch();
  for (const [ad, yol, genislikler, s] of EKRANLAR) {
    for (const w of (HIZLI ? genislikler.slice(0, 1) : genislikler)) {
      const mobil = w < 768;
      const ctx = await b.newContext({ viewport: { width: w, height: mobil ? 844 : 900 }, deviceScaleFactor: mobil ? 2 : 1, isMobile: mobil, hasTouch: mobil, reducedMotion: 'reduce' });
      const p = await ctx.newPage();
      await p.route(/metricool|cloudflareinsights|maps\.google|google\.com\/maps/, r => r.abort());
      await p.goto(KOK + yol, { waitUntil: 'load' });
      await p.evaluate(() => document.fonts.ready);
      await p.addStyleTag({ content: '*{animation-duration:0s!important;animation-delay:0s!important;transition:none!important}.kur-bant{display:none!important}' });
      await p.waitForTimeout(300);
      if (s.menu) {
        const btn = p.locator('header .mm-btn', { hasText: s.menu }).first();
        await btn.hover(); await p.waitForTimeout(350);
        if (!(await p.evaluate(() => !!document.querySelector('.mm-item.acik')))) { await btn.click().catch(() => {}); await p.waitForTimeout(350); }
      }
      if (s.mobilMenu) {
        await p.locator('header button').filter({ hasText: /Menü|Menu/i }).first().click().catch(() => {});
        await p.waitForTimeout(250);
        await p.locator('header .mm-btn', { hasText: s.mobilMenu }).first().click().catch(() => {});
        await p.waitForTimeout(300);
      }
      const dosya = `${CIKTI}/${ad}-${w}.jpg`;
            // gerçek yatay kaydırma denetimi (RTL'de scrollWidth kırpılmış kur bandını da sayar; kullanıcı kaydırabiliyor mu ona bakılır)
      const tasma = await p.evaluate(() => { const e = document.scrollingElement; const once = e.scrollLeft; e.scrollLeft = 99999; const a = e.scrollLeft; e.scrollLeft = -99999; const b = e.scrollLeft; e.scrollLeft = once; return Math.abs(a - b); });
      if (s.tam) { const h = await p.evaluate(() => document.documentElement.scrollHeight); await p.setViewportSize({ width: w, height: Math.min(h, 16000) }); await p.waitForFunction(() => [...document.querySelectorAll('[data-atlas]')].every(h => h.firstChild), null, { timeout: 5000 }).catch(() => console.log('ATLAS YÜKLENMEDİ', ad, w)); await p.waitForTimeout(250); }
      await p.screenshot({ path: dosya, type: 'jpeg', quality: 80 });
      if (tasma > 0) console.log('TAŞMA', ad, w, tasma + 'px');
      await ctx.close();
    }
  }
  await b.close();
  console.log('tamam', CIKTI);
})();
