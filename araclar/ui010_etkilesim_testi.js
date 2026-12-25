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
    ok(await p.locator('.mm-vurgu .mm-kart .r5-ik').count() === 9, 'menüde 9 özgün ikon yok');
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
  // 2b) R05 ana sayfa: Finansal Dizin bölümü, arama, 9 kategori, mesleki bant, bölüm sırası
  {
    const c = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await c.newPage();
    await p.goto(K + '/'); await p.waitForTimeout(400);
    ok(await p.locator('#ss-hm a.r5-h').count() === 9, 'ana sayfa Finansal Dizin 9 kategori değil');
    ok(await p.locator('#ss-hm a.r5-h .r5-ik').count() === 9, 'ana sayfa dizin ikonları eksik');
    const gi = p.locator('#ss-hm .ss-ara input'); ok(await gi.count() === 1, 'ana sayfa araç araması yok');
    await gi.fill('kur farkı'); await p.waitForTimeout(150);
    ok((await p.locator('#ss-hm .ss-ara-s a').allTextContents()).some(t => /Kur farkı/i.test(t)), 'ana sayfa araması "kur farkı" bulmadı');
    const sira = await p.evaluate(() => ['ust', 'canli', 'hizmetler', 'ss-hm', 'ulus-bolum', 'yazilar', 'hakkimizda', 'iletisim', 'erisim-bolum'].map(i => { const e = document.getElementById(i); return e ? e.getBoundingClientRect().top + scrollY : -1; }));
    ok(sira.every((v, i) => v >= 0 && (i === 0 || v > sira[i - 1])), 'R05 bölüm sırası bozuk: ' + sira.join(','));
    ok(await p.locator('#hakkimizda a[href="/hakkimizda/#hak-deneyim"]').count() >= 1, 'Serdar Saraç, SMMM bandı / deneyim bağlantısı yok');
    ok(await p.locator('#ust a[href="/hizmetler/"], #ust a[href="/hesaplama-merkezi/"]').count() === 2, 'giriş alanında Hizmetler ve Hesaplama Merkezi bağlantısı yok');
    ok(await p.evaluate(async () => { const g = [...document.querySelectorAll('#yazilar article img')]; g.forEach(i => { i.loading = 'eager'; }); await Promise.all(g.map(i => i.decode().catch(() => 0))); return g.length >= 2 && g.every(i => i.naturalWidth > 0); }), 'yazı fotoğrafları yüklenmedi');
    const kucuk = await p.evaluate(() => [...document.querySelectorAll('#ust a, #ss-hm a, #hakkimizda a')].filter(a => { const r = a.getBoundingClientRect(); return r.width && r.height < 24; }).map(a => a.textContent.trim().slice(0, 30)));
    ok(kucuk.length === 0, 'dokunma alanı 24 px altında: ' + kucuk.join(' | '));
    await c.close();
  }
  // 2c) dört dilde giriş alanı ve altbilgi aynı; bağlantılar geometrinin krem alanına taşmıyor; iletişim başlığı okunur
  {
    for (const w of [360, 390, 768, 1024, 1280, 1440, 1920]) {
      const c = await b.newContext({ viewport: { width: w, height: 900 }, reducedMotion: 'reduce' }); const p = await c.newPage();
      for (const y of ['/', '/en/', '/ar/', '/fa/']) {
        await p.goto(K + y); await p.evaluate(() => document.fonts.ready);
        const v = await p.evaluate(() => {
          const h = document.querySelector('.r5-hero'), sekil = [...h.querySelectorAll('.r5-geo svg')].filter(s => s.getBoundingClientRect().width).flatMap(s => [...s.querySelectorAll('polygon,path,rect')]);
          const icinde = (x, y) => sekil.some(e => { const s = e.ownerSVGElement.getBoundingClientRect(); if (x < s.left || x > s.right || y < s.top || y > s.bottom) return false; const m = e.getScreenCTM().inverse(), q = e.ownerSVGElement.createSVGPoint(); q.x = x; q.y = y; return e.isPointInFill(q.matrixTransform(m)); }); // metin yalnız yeşil zeminde durur; krem, siyah ve yeşil şekillere değmez
          const tas = [], yur = document.createTreeWalker(h, NodeFilter.SHOW_TEXT); // blok kutusu değil, yalnız metnin kendisi ölçülür
          for (let n; (n = yur.nextNode());) { if (!n.data.trim()) continue; const r = document.createRange(); r.selectNodeContents(n); if ([...r.getClientRects()].some(q => [q.left, (q.left + q.right) / 2, q.right].some(x => [q.top, q.bottom].some(y => icinde(x, y))))) tas.push(n.data.trim().slice(0, 30)); }
          return { zemin: getComputedStyle(h).backgroundColor, sekil: sekil.length, tas, alt: getComputedStyle(document.querySelector('footer')).backgroundColor };
        });
        ok(v.zemin === 'rgb(7, 64, 44)' && v.sekil > 0, `${w} ${y}: giriş zemini orman yeşili değil ya da geometri yok (${v.zemin}, ${v.sekil})`);
        ok(v.tas.length === 0, `${w} ${y}: giriş metni geometriye taşıyor: ${v.tas.join(' | ')}`);
        ok(v.alt === 'rgba(0, 0, 0, 0)', `${w} ${y}: altbilgi zemini diğer dillerden farklı (${v.alt})`);
      }
      await c.close();
    }
  }
  // 3) hareket azaltma: geometri animasyonsuz, metin görünür
  {
    const c = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' }); const p = await c.newPage();
    await p.goto(K + '/'); await p.waitForTimeout(50);
    const an = await p.evaluate(() => [...document.querySelectorAll('.r5-geo, .r5-geo *')].map(e => getComputedStyle(e).animationName));
    ok(an.length >= 5 && an.every(x => x === 'none'), 'giriş geometrisi hareketsiz olmalı: ' + an.join(','));
    ok(await p.evaluate(() => { const h = document.querySelector('.r5-hero h1'); const s = getComputedStyle(h); return s.opacity === '1' && s.visibility === 'visible'; }), 'H1 ilk anda görünür değil');
    await c.close();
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
    const r = await p.request.get(K + '/tasarim/ikonlar.svg'); ok(r.ok() && (await r.text()).split('<symbol id="r5-').length - 1 === 9, 'ikon dosyasında 9 R05 sembolü yok');
    await p.goto(K + '/hesaplama-merkezi/'); ok(await p.locator('a.r5-h .r5-ik').count() === 9, 'HM dizininde 9 ikon yok');
    ok(await p.locator('#hk-ara').count() === 1, 'HM sayfa araması kayboldu');
    await p.fill('#hk-ara', 'kira'); await p.waitForTimeout(300);
    ok(await p.evaluate(() => !document.getElementById('hk-sonuc').hidden), 'HM sayfa araması çalışmıyor');
    await c.close();
  }
  // 6) R05: mobil menü ve üst çubuk, ana ekrana ekle bildirimi, kompakt gündem, harita yedeği
  for (const w of [320, 360, 390]) {
    const c = await b.newContext({ viewport: { width: w, height: 844 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce' }); const p = await c.newPage();
    for (const y of ['/', '/en/', '/ar/', '/fa/', '/hesaplama-merkezi/kredi-hesaplama/', '/uluslararasi-ticaret/']) {
      await p.goto(K + y); await p.evaluate(() => document.fonts.ready);
      const v = await p.evaluate(() => { const a = document.querySelector('header .sns-wa').getBoundingClientRect(), m = document.querySelector('.menu-btn,.dl-mbtn').getBoundingClientRect(), g = document.querySelector('header > a'), yr = document.createRange(); yr.selectNodeContents(g); const z = [...yr.getClientRects()]; const kes = (p, q) => p.right > q.left + 1 && p.left < q.right - 1 && p.bottom > q.top + 1 && p.top < q.bottom - 1; return { kes: z.some(q => kes(q, a) || kes(q, m)) || kes(a, m), boy: Math.min(a.width, a.height, m.width, m.height) }; });
      ok(!v.kes, `${w} ${y}: logo, WhatsApp ve menü düğmesi çakışıyor`); ok(v.boy >= 44, `${w} ${y}: üst çubuk dokunma alanı ${v.boy}`);
    }
    await p.goto(K + '/'); await p.locator('.menu-btn').click(); await p.locator('header .mm-vurgu .mm-btn').click(); await p.waitForTimeout(250);
    ok(await p.evaluate(() => getComputedStyle(document.querySelector('.mm-vurgu .mm-panel')).boxShadow === 'none'), `${w}: alt menü gölgesi üst öğeleri kapatıyor`);
    ok(await p.locator('.mm-vurgu .mm-kart').last().isVisible(), `${w}: son kategori görünmüyor`);
    await p.goto(K + '/'); await p.waitForTimeout(400);
    ok(await p.locator('#canli a:visible').filter({ hasText: /Tüm|tamamı/ }).count() >= 4, `${w}: gündemin tamamına giden bağlantılar eksik`);
    await c.close();
  }
  {
    const c = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await c.newPage();
    await p.route(/maps\.google|google\.com\/maps/, r => r.abort());
    for (const y of ['/', '/iletisim/']) {
      // SNS-3568-R04: harita tıklayınca yüklenir. Önce: iframe yok, adres ve tek bağlantı görünür, düğme klavyeyle erişilebilir.
      await p.goto(K + y); await p.locator('.r5-harita-k').scrollIntoViewIfNeeded(); await p.waitForTimeout(600);
      ok(await p.evaluate(() => !document.querySelector('.r5-harita-k iframe') && !!document.querySelector('.r5-harita-k .harita-ac')), y + ': harita etkinleştirilmeden yüklenmiş');
      ok(await p.evaluate(() => [...document.querySelectorAll('a')].filter(a => /Google Haritalar/.test(a.textContent) && a.checkVisibility({ visibilityProperty: true })).length === 1 && /Girne Cad/.test(document.querySelector('.r5-harita-y').textContent)), y + ': etkinleştirme öncesi adres veya tek harita bağlantısı yok');
      await p.locator('.r5-harita-k .harita-ac').focus(); await p.keyboard.press('Enter');
      await p.waitForSelector('.r5-harita-k.r5-hy', { timeout: 5000 }).catch(() => {});
      ok(await p.evaluate(() => { const f = document.querySelector('.r5-harita-k iframe'), a = document.querySelector('.r5-harita-y a'), r = a.getBoundingClientRect(), e = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return getComputedStyle(f).visibility === 'hidden' && /google\.com\/maps|maps\.app\.goo\.gl/.test(a.href) && e === a && /Girne Cad/.test(document.querySelector('.r5-harita-y').textContent); }), y + ': harita açılmayınca adres ve bağlantı kullanılamıyor');
      ok(await p.evaluate(() => [...document.querySelectorAll('a')].filter(a => /Google Haritalar/.test(a.textContent) && a.checkVisibility({ visibilityProperty: true })).length === 1), y + ': harita bağlantısı tam bir kez görünmeli');
      ok(await p.evaluate(() => [...document.querySelectorAll('p a[href^="/erisilebilirlik/"], p a[href^="/kvkk-ve-cerezler/"]')].every(a => a.checkVisibility({ visibilityProperty: true }))), y + ': harita yedeği başka bağlantıyı gizledi');
    }
    await c.close();
  }
  await b.close();
  console.log(log.join('\n'));
  console.log(`UI-010 etkileşim testi: ${n} kontrol, ${h} hata`);
  process.exit(h ? 1 : 0);
})();
