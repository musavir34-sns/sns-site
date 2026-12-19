// SNS-UI-010-R03 · etkileşim ve erişilebilirlik davranış testi (prototip)
// Kullanım: node araclar/ui010_etkilesim_testi.js http://localhost:8765
// Denetlenen: JS hatası yok; üçüncü taraf istek yok (yerelde ölçüm kodları zaten çalışmaz); mega menü klavyeyle açılır,
// Escape kapatır ve odağı düğmeye döndürür; menüde araç araması gerçek sonuç verir ve Enter ilk sonuca gider;
// hareket azaltmada geometri hareketsiz ve metin ilk anda görünür; %200 büyütmede (640 px eşdeğeri) yatay kaydırma yok;
// 360/390/768/1024/1440 px'de yatay kaydırma yok; Atlas listesi 9 pazar; ikon dosyası yükleniyor; WhatsApp düğmesi var.
const { chromium } = require('playwright');
const K = process.argv[2] || 'http://localhost:8765';
let n = 0, h = 0; const log = [];
const ok = (c, m) => { n++; if (!c) { h++; log.push('HATA ' + m); } };
const SAYFA = ['/', '/en/', '/ar/', '/fa/', '/hesaplama-merkezi/', '/hesaplama-merkezi/ithalat-maliyeti/', '/hesaplama-merkezi/kar-marji/', '/hizmetler/',
  '/yazilar/hizmet-ihracati-yuzde-100-kazanc-indirimi/', '/hakkimizda/', '/iletisim/', '/uluslararasi-ticaret/'];
const kaydir = p => p.evaluate(() => { const e = document.scrollingElement, o = e.scrollLeft; e.scrollLeft = 99999; const a = e.scrollLeft; e.scrollLeft = -99999; const b = e.scrollLeft; e.scrollLeft = o; return Math.abs(a - b); });
(async () => {
  const b = await chromium.launch();
  // 1) her sayfa × genişlik: JS hatası, dış istek, yatay kaydırma
  for (const w of [360, 390, 768, 1024, 1440]) {
    const c = await b.newContext({ viewport: { width: w, height: 860 }, isMobile: w < 768, hasTouch: w < 768 });
    for (const y of SAYFA) {
      const p = await c.newPage(); const hata = [], dis = [];
      p.on('pageerror', e => hata.push(e.message));
      p.on('request', r => { const u = new URL(r.url()); if (!/^(localhost|127\.0\.0\.1|maps\.google\.com)$/.test(u.hostname) && u.protocol.startsWith('http')) dis.push(u.hostname); }); // maps.google.com: iletişim sayfasındaki mevcut harita gömmesi (A1 Plus'ta da var)
      await p.route(/maps\.google|google\.com\/maps/, r => r.abort());
      await p.goto(K + y, { waitUntil: 'load' }); await p.waitForTimeout(400);
      ok(!hata.length, `${w} ${y}: JS hatası ${hata.join(' | ')}`);
      ok(!dis.length, `${w} ${y}: dış istek ${[...new Set(dis)].join(', ')}`);
      ok((await kaydir(p)) === 0, `${w} ${y}: yatay kaydırma var`);
      ok(await p.evaluate(() => !!document.querySelector('a.sns-wa')), `${w} ${y}: WhatsApp düğmesi yok`);
      await p.close();
    }
    await c.close();
  }
  // 2) mega menü klavye + arama
  {
    const c = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await c.newPage();
    await p.goto(K + '/'); await p.waitForTimeout(400);
    const btn = p.locator('header .mm-vurgu .mm-btn').first();
    await btn.focus(); await p.keyboard.press('Enter'); await p.waitForTimeout(200);
    ok(await btn.getAttribute('aria-expanded') === 'true', 'menü Enter ile açılmadı');
    ok(await p.locator('.mm-vurgu .mm-kart .ss-ik').count() === 9, 'menüde 9 özgün ikon yok');
    const ara = p.locator('.mm-vurgu .ss-ara input');
    ok(await ara.count() === 1, 'menüde araç arama yok');
    ok(await p.evaluate(() => { const i = document.querySelector('.mm-vurgu .ss-ara input'); const l = i && document.querySelector('label[for="' + i.id + '"]'); return !!l; }), 'arama kutusunun etiketi yok');
    await ara.focus(); await p.keyboard.type('ithalat'); await p.waitForTimeout(150);
    const s = await p.locator('.mm-vurgu .ss-ara-s a').allTextContents();
    ok(s.length > 0 && s.some(t => /İthalat maliyet/i.test(t)), 'arama "ithalat" için İthalat maliyet aracını bulmadı: ' + s.join(' | '));
    ok(/sonuç/.test(await p.locator('.mm-vurgu .ss-ara-d').textContent()), 'sonuç sayısı duyurusu yok');
    await p.mouse.move(5, 880); await p.waitForTimeout(400);
    ok(await btn.getAttribute('aria-expanded') === 'true', 'aramaya yazarken fare çıkınca menü kapandı');
    await ara.fill('kıdem'); await p.waitForTimeout(150);
    ok((await p.locator('.mm-vurgu .ss-ara-s a').count()) > 0, '"kıdem" (Türkçe karakter) araması sonuç vermedi');
    await ara.fill('zzzqqq'); await p.waitForTimeout(150);
    ok(/Sonuç yok/.test(await p.locator('.mm-vurgu .ss-ara-d').textContent()), 'sonuçsuz arama mesajı yok');
    await p.keyboard.press('Escape'); await p.waitForTimeout(200);
    ok(await btn.getAttribute('aria-expanded') === 'false', 'Escape menüyü kapatmadı');
    ok(await p.evaluate(() => document.activeElement && document.activeElement.classList.contains('mm-btn')), 'Escape sonrası odak düğmeye dönmedi');
    await btn.focus(); await p.keyboard.press('Enter'); await p.waitForTimeout(150);
    await ara.fill('ithalat maliyet'); await p.keyboard.press('Enter'); await p.waitForURL(/ithalat-maliyeti/, { timeout: 10000 }).catch(() => {});
    ok(/ithalat-maliyeti/.test(p.url()), 'Enter ilk sonuca gitmedi: ' + p.url());
    await c.close();
  }
  // 2b) R04 ana sayfa: Finansal Dizin bölümü, arama, 9 kategori, deneyim bandı, bölüm sırası
  {
    const c = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await c.newPage();
    await p.goto(K + '/'); await p.waitForTimeout(400);
    ok(await p.locator('#ss-hm .ss-kart').count() === 9, 'ana sayfa Finansal Dizin 9 kategori değil');
    ok(await p.locator('#ss-hm .ss-kart .ss-ik').count() === 9, 'ana sayfa dizin ikonları eksik');
    const gi = p.locator('#ss-hm .ss-ara input'); ok(await gi.count() === 1, 'ana sayfa araç araması yok');
    await gi.fill('kur farkı'); await p.waitForTimeout(150);
    ok((await p.locator('#ss-hm .ss-ara-s a').allTextContents()).some(t => /Kur farkı/i.test(t)), 'ana sayfa araması "kur farkı" bulmadı');
    const sira = await p.evaluate(() => ['ust', 'canli', 'hizmetler', 'ss-hm', 'ulus-bolum', 'yazilar', 'hakkimizda', 'iletisim', 'erisim-bolum'].map(i => { const e = document.getElementById(i); return e ? e.getBoundingClientRect().top + scrollY : -1; }));
    ok(sira.every((v, i) => v >= 0 && (i === 0 || v > sira[i - 1])), 'R04 bölüm sırası bozuk: ' + sira.join(','));
    ok(await p.locator('.ss-bant a[href="/hakkimizda/#hak-deneyim"]').count() === 1, 'Serdar Saraç, SMMM bandı / deneyim bağlantısı yok');
    ok(await p.locator('#ust a[href="/hakkimizda/#hak-deneyim"]').count() >= 1, 'giriş alanında mesleki deneyim bağlantısı yok');
    ok(await p.evaluate(() => [...document.querySelectorAll('#yazilar article .ss-yz-g')].length === 3), 'yazı dizininde temsili işaretler eksik');
    const kucuk = await p.evaluate(() => [...document.querySelectorAll('#ust a, #ss-hm a, .ss-bant a')].filter(a => { const r = a.getBoundingClientRect(); return r.width && r.height < 24; }).map(a => a.textContent.trim().slice(0, 30)));
    ok(kucuk.length === 0, 'dokunma alanı 24 px altında: ' + kucuk.join(' | '));
    await c.close();
  }
  // 2c) dört dilde giriş alanı ve altbilgi aynı; bağlantılar geometrinin krem alanına taşmıyor; iletişim başlığı okunur
  {
    for (const w of [1024, 1280, 1440, 1920]) {
      const c = await b.newContext({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' }); const p = await c.newPage();
      for (const y of ['/', '/en/', '/ar/', '/fa/']) {
        await p.goto(K + y); await p.evaluate(() => document.fonts.ready);
        const v = await p.evaluate(() => {
          const h = document.querySelector('.ss-hero'), g = h.querySelector('.ss-geo').getBoundingClientRect(), rtl = document.dir === 'rtl' || getComputedStyle(h).direction === 'rtl';
          const tas = [], yur = document.createTreeWalker(h, NodeFilter.SHOW_TEXT); // blok kutusu değil, yalnız metnin kendisi ölçülür
          for (let n; (n = yur.nextNode());) { if (!n.data.trim()) continue; const r = document.createRange(); r.selectNodeContents(n); if ([...r.getClientRects()].some(q => rtl ? q.left < g.right : q.right > g.left)) tas.push(n.data.trim().slice(0, 30)); }
          return { zemin: getComputedStyle(h).backgroundColor, once: getComputedStyle(h, '::before').content, tas, alt: getComputedStyle(document.querySelector('footer')).backgroundColor };
        });
        ok(v.zemin === 'rgb(14, 75, 54)' && v.once === 'none', `${w} ${y}: giriş zemini orman yeşili değil (${v.zemin}, ::before ${v.once})`);
        ok(v.tas.length === 0, `${w} ${y}: giriş metni geometriye taşıyor: ${v.tas.join(' | ')}`);
        ok(v.alt === 'rgba(0, 0, 0, 0)', `${w} ${y}: altbilgi zemini diğer dillerden farklı (${v.alt})`);
        if (y === '/') ok(await p.evaluate(() => getComputedStyle(document.querySelector('#iletisim h2')).color === 'rgb(255, 255, 255)'), `${w}: iletişim başlığı koyu zeminde okunmuyor`);
      }
      await c.close();
    }
  }
  // 3) hareket azaltma: geometri animasyonsuz, metin görünür
  {
    const c = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' }); const p = await c.newPage();
    await p.goto(K + '/'); await p.waitForTimeout(50);
    const an = await p.evaluate(() => [...document.querySelectorAll('.ss-geo .ss-c')].map(e => getComputedStyle(e).animationName));
    ok(an.length >= 5 && an.length % 5 === 0 && an.every(x => x === 'none'), 'hareket azaltmada geometri animasyonu çalışıyor: ' + an.join(','));
    ok(await p.evaluate(() => { const h = document.querySelector('.ss-hero h1'); const s = getComputedStyle(h); return s.opacity === '1' && s.visibility === 'visible'; }), 'H1 ilk anda görünür değil');
    await c.close();
    const c2 = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p2 = await c2.newPage();
    await p2.goto(K + '/');
    const sure = await p2.evaluate(() => Math.max(...[...document.querySelectorAll('.ss-geo .ss-c')].map(e => { const s = getComputedStyle(e); return parseFloat(s.animationDuration) + parseFloat(s.animationDelay); })));
    ok(sure > 0 && sure <= 1.2, 'geometri hareketi 1,2 sn sınırını aşıyor: ' + sure);
    ok(await p2.evaluate(() => [...document.querySelectorAll('.ss-geo .ss-c')].every(e => getComputedStyle(e).animationIterationCount === '1')), 'geometri hareketi tekrarlı');
    await c2.close();
  }
  // 4) %200 büyütme (1280 px ekranda %200 = 640 CSS px)
  {
    const c = await b.newContext({ viewport: { width: 640, height: 800 }, deviceScaleFactor: 2 }); const p = await c.newPage();
    for (const y of ['/', '/hesaplama-merkezi/', '/hesaplama-merkezi/ithalat-maliyeti/', '/ar/']) { await p.goto(K + y); await p.waitForTimeout(300); ok((await kaydir(p)) === 0, `%200 ${y}: yatay kaydırma`); }
    await c.close();
  }
  // 5) Atlas ve ikonlar
  {
    const c = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await c.newPage();
    for (const y of ['/', '/en/', '/ar/', '/fa/']) {
      await p.goto(K + y); await p.locator('.ss-atlas').scrollIntoViewIfNeeded(); await p.waitForSelector('.ss-atlas svg.atlas', { timeout: 5000 }).catch(() => {});
      ok(await p.locator('.ss-atlas ol li').count() === 9, y + ': Atlas listesi 9 pazar değil');
      ok(await p.locator('.ss-atlas svg.atlas path.at-p').count() >= 9, y + ': Atlas hedef ülke şekli eksik');
      ok(await p.locator('.ss-atlas svg.atlas path.at-tr').count() === 1, y + ': Türkiye şekli yok');
      ok(await p.evaluate(() => getComputedStyle(document.querySelector('.ss-atlas-h')).direction === 'ltr'), y + ': harita coğrafyası yön değiştirdi');
    }
    const r = await p.request.get(K + '/tasarim/ikonlar.svg'); ok(r.ok() && (await r.text()).split('<symbol').length - 1 === 9, 'ikon dosyası 9 sembol değil');
    await p.goto(K + '/hesaplama-merkezi/'); ok(await p.locator('.ss-dizin .hk-kart .ss-ik').count() === 9, 'HM dizininde 9 ikon yok');
    ok(await p.locator('#hk-ara').count() === 1, 'HM sayfa araması kayboldu');
    await p.fill('#hk-ara', 'kira'); await p.waitForTimeout(300);
    ok(await p.evaluate(() => !document.getElementById('hk-sonuc').hidden), 'HM sayfa araması çalışmıyor');
    await c.close();
  }
  await b.close();
  console.log(log.join('\n'));
  console.log(`UI-010 etkileşim testi: ${n} kontrol, ${h} hata`);
  process.exit(h ? 1 : 0);
})();
