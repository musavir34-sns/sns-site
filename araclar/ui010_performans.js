// SNS-UI-010-R04 · yerel LCP/CLS karşılaştırması (A1 Plus ↔ Signature)
// Kullanım: node araclar/ui010_performans.js <a1plus_url> <signature_url> [tekrar=5]
// Her ölçüm yeni bir tarayıcı bağlamında (boş önbellek) yapılır; iki sürüm dönüşümlü ölçülür, ortanca yazılır.
// Mobil profil R03 ile aynı: 1,6 Mbps, 150 ms gecikme, 4 kat CPU yavaşlatma. Masaüstü kısıtsızdır.
// Yerel ölçümdür, saha verisi değildir. Ölçüm sırasında makinede başka test çalıştırılmamalıdır.
const { chromium } = require('playwright');
const SURUM = { a1: process.argv[2], r04: process.argv[3] }, N = +(process.argv[4] || 5);
const SAYFA = ['/', '/en/', '/ar/', '/fa/', '/hesaplama-merkezi/', '/hesaplama-merkezi/ithalat-maliyeti/', '/yazilar/hizmet-ihracati-yuzde-100-kazanc-indirimi/'];
const ort = a => [...a].sort((x, y) => x - y)[a.length >> 1];
(async () => {
  const b = await chromium.launch(); let kotu = 0; const cikti = [];
  for (const mobil of [true, false]) for (const y of SAYFA) {
    const o = { a1: [], r04: [] };
    for (let i = 0; i < N; i++) for (const s of i % 2 ? ['r04', 'a1'] : ['a1', 'r04']) {
      const c = await b.newContext({ viewport: mobil ? { width: 390, height: 844 } : { width: 1440, height: 900 }, isMobile: mobil, hasTouch: mobil, deviceScaleFactor: mobil ? 2 : 1 });
      const p = await c.newPage(); await p.route(/metricool|cloudflareinsights|google\.com/, r => r.abort());
      const cdp = await c.newCDPSession(p); let bayt = 0;
      await cdp.send('Network.enable'); cdp.on('Network.loadingFinished', e => { bayt += e.encodedDataLength; });
      if (mobil) {
        await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8, uploadThroughput: 750e3 / 8 });
        await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      }
      await p.addInitScript(() => {
        window.__l = 0; window.__c = 0;
        new PerformanceObserver(l => { for (const e of l.getEntries()) window.__l = e.startTime; }).observe({ type: 'largest-contentful-paint', buffered: true });
        new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__c += e.value; }).observe({ type: 'layout-shift', buffered: true });
      });
      await p.goto(SURUM[s] + y, { waitUntil: 'networkidle' }); await p.waitForTimeout(1200); // geometri hareketi ≤1,02 sn
      const v = await p.evaluate(() => [window.__l, window.__c]);
      // gecikmeli yüklenen Atlas dahil bütün sayfadaki kayma
      await p.evaluate(async () => { for (let k = 0; k < document.documentElement.scrollHeight; k += 600) { scrollTo(0, k); await new Promise(r => setTimeout(r, 60)); } });
      await p.waitForLoadState('networkidle'); await p.waitForTimeout(200);
      o[s].push([v[0], v[1], await p.evaluate(() => window.__c), bayt]);
      await c.close();
    }
    const m = (s, k) => ort(o[s].map(x => x[k]));
    if (m('r04', 0) > 2500 || m('r04', 2) > 0.1) kotu++;
    cikti.push(`| ${mobil ? 'mobil' : 'masaüstü'} | ${y} | ${(m('a1', 0) / 1000).toFixed(2)} | ${(m('r04', 0) / 1000).toFixed(2)} | ${m('a1', 1).toFixed(3)} | ${m('r04', 1).toFixed(3)} | ${m('a1', 2).toFixed(3)} | ${m('r04', 2).toFixed(3)} | ${Math.round(m('a1', 3) / 1024)} | ${Math.round(m('r04', 3) / 1024)} |`);
  }
  await b.close();
  console.log(`Ortanca, ${N} tekrar\n| Profil | Sayfa | LCP A1 (sn) | LCP R04 (sn) | CLS A1 | CLS R04 | CLS kaydırma A1 | CLS kaydırma R04 | KB A1 | KB R04 |\n|---|---|---|---|---|---|---|---|---|---|\n` + cikti.join('\n'));
  console.log(`Sınır aşımı (LCP > 2,5 sn veya CLS > 0,1): ${kotu}`);
  process.exit(kotu ? 1 : 0);
})();
