// SNS-UI-008 yerel yazı tipi testi (SNS-MASTER-R06, 11.12.2026).
// Her ölçüm yeni tarayıcı bağlamında (boş önbellek) ve ağ yavaşlatmasıyla yapılır:
//   mobil 390 px: 1,6 Mbps, 150 ms gecikme, 4 kat CPU yavaşlatma (Lighthouse mobil profili)
//   masaüstü 1366 px: 10 Mbps, 40 ms gecikme
//   PROFIL=4g ortam değişkeniyle mobil profil 9 Mbps, 85 ms gecikme, 4 kat CPU olur
// Ölçülenler: CLS (kullanıcı girdisi olmayan kaymaların toplamı), LCP, yüklenen yazı tipi dosyaları,
// harici yazı tipi isteği (Google Fonts) olup olmadığı, yüklenen yazı tipi aileleri.
// Kullanım (depo kökünde, yerel sunucu açıkken): NODE_PATH=$(npm root -g) node araclar/yazi_tipi_testi.js [taban] [tekrar] [AR tekrar]
const {chromium} = require('playwright');
const T = process.argv[2] || 'http://localhost:8765'; const N = +(process.argv[3] || 3); const NAR = +(process.argv[4] || 5);
const PROFIL = process.env.PROFIL === '4g'
  ? {390: {down: 9e6 / 8, up: 1.5e6 / 8, lat: 85, cpu: 4, h: 844}, 1366: {down: 10e6 / 8, up: 5e6 / 8, lat: 40, cpu: 1, h: 900}}   // PROFIL=4g: mobil 9 Mbps, 85 ms
  : {390: {down: 1.6e6 / 8, up: 750e3 / 8, lat: 150, cpu: 4, h: 844}, 1366: {down: 10e6 / 8, up: 5e6 / 8, lat: 40, cpu: 1, h: 900}};
(async () => {
  const b = await chromium.launch(); const sonuc = []; let hata = 0;
  for (const yol of ['/', '/en/', '/ar/', '/fa/']) for (const W of [390, 1366]) {
    const tekrar = yol === '/ar/' ? NAR : N;
    for (let i = 0; i < tekrar; i++) {
      const P = PROFIL[W]; const ctx = await b.newContext({viewport: {width: W, height: P.h}}); const p = await ctx.newPage();
      await p.route(/metricool|cloudflareinsights|maps\.google/, r => r.abort());
      const istek = []; p.on('request', r => istek.push(r.url()));
      const cdp = await ctx.newCDPSession(p);
      await cdp.send('Network.enable'); await cdp.send('Network.setCacheDisabled', {cacheDisabled: true});
      await cdp.send('Network.emulateNetworkConditions', {offline: false, latency: P.lat, downloadThroughput: P.down, uploadThroughput: P.up});
      await cdp.send('Emulation.setCPUThrottlingRate', {rate: P.cpu});
      await p.addInitScript(() => { window.__c = 0; window.__l = 0; window.__k = [];
        new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) { window.__c += e.value;
          window.__k.push(+e.value.toFixed(4) + '@' + Math.round(e.startTime) + ':' + (e.sources || []).slice(0, 2).map(s => s.node ? s.node.nodeName + '.' + String(s.node.className && s.node.className.baseVal !== undefined ? s.node.className.baseVal : s.node.className || '').slice(0, 20) : '?').join('+')) } }).observe({type: 'layout-shift', buffered: true});
        new PerformanceObserver(l => { const e = l.getEntries(); window.__l = e[e.length - 1].startTime }).observe({type: 'largest-contentful-paint', buffered: true}); });
      await p.goto(T + yol, {waitUntil: 'load', timeout: 60000}); await p.waitForTimeout(3500);
      const r = await p.evaluate(() => ({c: window.__c, l: window.__l, k: window.__k,
        aile: [...new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g, '')))].sort()}));
      // Ekranda gerçekten kullanılan yazı tipi (tarayıcının çizimde kullandığı platform yazı tipi): başlık, menü, logo, gövde paragrafı
      await cdp.send('DOM.enable'); await cdp.send('CSS.enable'); const kok = (await cdp.send('DOM.getDocument', {depth: -1})).root;
      const kullanilan = {};
      for (const [ad, sec] of [['h1', 'h1'], ['menü', 'header nav a, .dl-menu a'], ['logo', 'header a span, .dl-logo, header .marka'], ['paragraf', 'main p, section p']]) {
        const n = await cdp.send('DOM.querySelector', {nodeId: kok.nodeId, selector: sec}).catch(() => ({nodeId: 0}));
        if (!n.nodeId) continue;
        const f = await cdp.send('CSS.getPlatformFontsForNode', {nodeId: n.nodeId}).catch(() => ({fonts: []}));
        kullanilan[ad] = f.fonts.map(x => x.familyName + (x.isCustomFont ? '*' : '')).join('/');
      }
      const dis = istek.filter(u => /fonts\.(googleapis|gstatic)\.com/.test(u));
      const yt = istek.filter(u => u.includes('/yazi-tipleri/')).map(u => u.split('/').pop().replace('.woff2', ''));
      if (dis.length) hata++;
      sonuc.push({yol, W, i, cls: r.c, lcp: r.l, yt, aile: r.aile, kayma: r.k, dis: dis.length, kullanilan});
      await ctx.close();
    }
  }
  await b.close();
  const med = a => { const s = a.slice().sort((x, y) => x - y); return s[Math.floor(s.length / 2)]; };
  for (const yol of ['/', '/en/', '/ar/', '/fa/']) for (const W of [390, 1366]) {
    const s = sonuc.filter(x => x.yol === yol && x.W === W);
    console.log(`${(yol + ' ' + W).padEnd(10)} CLS [${s.map(x => x.cls.toFixed(3)).join(', ')}] en çok ${Math.max(...s.map(x => x.cls)).toFixed(3)} | LCP medyan ${Math.round(med(s.map(x => x.lcp)))} ms [${s.map(x => Math.round(x.lcp)).join(', ')}] | Google isteği ${s.reduce((a, x) => a + x.dis, 0)}`);
    console.log(`           dosyalar: ${[...new Set(s.flatMap(x => x.yt))].join(', ')}`);
    console.log('           çizimde kullanılan (* = web yazı tipi): ' + s.map(x => Object.entries(x.kullanilan).map(([k, v]) => k + '=' + v).join(' ')).join(' || '));
    const kay = s.filter(x => x.cls > 0.005).map(x => x.kayma.join(' ')); if (kay.length) console.log('           kaymalar: ' + kay.slice(0, 2).join(' || '));
  }
  console.log('Google Fonts isteği olan ölçüm: ' + hata);
  require('fs').writeFileSync('/tmp/yazi_tipi_sonuc.json', JSON.stringify(sonuc, null, 1));
})();
