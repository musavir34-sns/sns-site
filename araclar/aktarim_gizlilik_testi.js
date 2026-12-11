// Araçlar arası aktarım gizlilik testi (SNS-D007-28 · İthalat 2.0 adım 1 · SNS-MASTER-R04 madde 3, 11.12.2026).
// Üç zincir (FOB/CIF → ithalat, ithalat → kâr marjı, packing list → taşıma) ve eski #tutar bağlantıları için:
//  - hedef araçta değer doğru aktarılıyor mu,
//  - tutar adres satırında, tarayıcı geçmişinde, ağ isteklerinin adresinde veya gövdesinde görünüyor mu,
//  - yerel sunucu dışında bir adrese istek gidiyor mu (analitik dahil),
//  - aktarım verisi okunduktan sonra siliniyor mu; eski ya da başka sayfaya ait veri kabul ediliyor mu.
// Kullanım (depo kökünde, yerel sunucu 8765 açıkken): NODE_PATH=$(npm root -g) node araclar/aktarim_gizlilik_testi.js
const {chromium} = require('playwright');
const T = process.argv[2] || 'http://localhost:8765';
const H = T + '/hesaplama-merkezi/';
(async () => {
  const b = await chromium.launch(); let hata = 0;
  const ok = (ad, k, ek) => { hata += !k; console.log((k ? 'TAMAM ' : 'HATA  ') + ad + (ek ? ' · ' + ek : '')); };
  const rakam = s => String(s).replace(/[^0-9]/g, '');
  async function zincir(ad, kaynak, ornek, sonuc, link, hedefRe, alanlar) {
    const c = await b.newContext(); const p = await c.newPage(); const istek = [];
    p.on('request', r => istek.push({u: r.url(), g: r.postData() || ''}));
    await p.goto(H + kaynak, {waitUntil: 'networkidle'}); await p.click(ornek); await p.waitForTimeout(200);
    const goster = (await p.textContent(sonuc)).trim().split(' ')[0];
    const href = await p.getAttribute(link, 'href');
    ok(ad + ': bağlantıda tutar yok', !href.includes('#') && !/[0-9]{3}/.test(href), href);
    await Promise.all([p.waitForURL(hedefRe), p.click(link)]); await p.waitForLoadState('networkidle'); await p.waitForTimeout(200);
    const deger = []; for (const a of alanlar) deger.push(await p.inputValue(a));
    ok(ad + ': hedef araçta değer aktarıldı', deger[0] !== '' && rakam(deger[0]).length > 0, alanlar[0] + '=' + deger.join(' / '));
    ok(ad + ': hedef adreste tutar yok', !p.url().includes('#') && !p.url().includes(rakam(deger[0]).slice(0, 4)), p.url());
    ok(ad + ': aktarım verisi okunduktan sonra silindi', await p.evaluate(() => sessionStorage.getItem('hm-aktar')) === null);
    await p.goBack({waitUntil: 'networkidle'});
    ok(ad + ': geçmişteki kaynak adreste tutar yok', !p.url().includes('#'), p.url());
    const iz = [rakam(goster), rakam(deger[0])].filter(x => x.length >= 4);
    const sizan = istek.filter(r => iz.some(x => rakam(r.u).includes(x) || r.g.includes(x)));
    // Yazı tipleri (fonts.googleapis.com / fonts.gstatic.com) sitenin sabit stil dosyalarıdır; adreslerinde kullanıcı verisi
    // yoktur ve yukarıdaki tutar denetiminden geçer. Bunların dışında hiçbir dış adrese (analitik dahil) istek gitmemelidir.
    const dis = istek.filter(r => !r.u.startsWith(T) && !r.u.startsWith('data:') && !/^https:\/\/fonts\.(googleapis|gstatic)\.com\//.test(r.u));
    ok(ad + ': hiçbir istekte tutar yok (' + istek.length + ' istek)', sizan.length === 0, sizan.map(r => r.u).join(' '));
    ok(ad + ': yerel sunucu ve yazı tipi dışında istek yok', dis.length === 0, dis.map(r => r.u).join(' '));
    await c.close(); return goster;
  }
  const cif = await zincir('FOB/CIF → ithalat', 'fob-cif/', '#v-ornek', '#r-cif', '#v-ithalat', /ithalat-maliyeti/, ['#i-fob', '#i-pb']);
  await zincir('İthalat → kâr marjı', 'ithalat-maliyeti/', '#i-ornek', '#r-birim', '#i-kar', /kar-marji/, ['#k-mal', '#k-pb']);
  await zincir('Packing list → taşıma', 'packing-list/', '#pl-ornek', '#h-g', '#pl-tas', /tasima-karsilastirma/, ['#y-kg', '#y-m3']);
  // Eski bağlantı (geçiş süresi): değer okunur, adres satırı temizlenir, istekte tutar görünmez
  { const c = await b.newContext(); const p = await c.newPage(); const istek = []; p.on('request', r => istek.push(r.url()));
    await p.goto(H + 'ithalat-maliyeti/#cif=123456.78&pb=EUR', {waitUntil: 'networkidle'}); await p.waitForTimeout(200);
    ok('Eski #cif bağlantısı: değer okundu', await p.inputValue('#i-fob') === '123.456,78' && await p.inputValue('#i-pb') === 'EUR', await p.inputValue('#i-fob'));
    ok('Eski #cif bağlantısı: adres satırından temizlendi', !p.url().includes('#'), p.url());
    ok('Eski #cif bağlantısı: istekte tutar yok', !istek.some(u => u.includes('123456')));
    await p.goto(H + 'kar-marji/#maliyet=6251.84&pb=TL', {waitUntil: 'networkidle'});
    ok('Eski #maliyet bağlantısı: okundu ve temizlendi', await p.inputValue('#k-mal') === '6.251,84' && !p.url().includes('#'), p.url());
    await p.goto(H + 'tasima-karsilastirma/#kg=1250&m3=7.5', {waitUntil: 'networkidle'});
    ok('Eski #kg/#m3 bağlantısı: okundu ve temizlendi', (await p.inputValue('#y-kg')) !== '' && !p.url().includes('#'), p.url());
    await c.close(); }
  // Güvenlik sınırları: başka sayfaya ait veya 10 dakikadan eski veri kabul edilmez
  { const c = await b.newContext(); const p = await c.newPage();
    await p.goto(H + 'fob-cif/', {waitUntil: 'networkidle'});
    await p.evaluate(() => sessionStorage.setItem('hm-aktar', JSON.stringify({yol: '/hesaplama-merkezi/kar-marji/', v: {cif: '999999'}, t: Date.now()})));
    await p.goto(H + 'ithalat-maliyeti/', {waitUntil: 'networkidle'});
    ok('Başka araca ait aktarım verisi kabul edilmez ve silinir', await p.inputValue('#i-fob') === '' && await p.evaluate(() => sessionStorage.getItem('hm-aktar')) === null);
    await p.evaluate(() => sessionStorage.setItem('hm-aktar', JSON.stringify({yol: '/hesaplama-merkezi/ithalat-maliyeti/', v: {cif: '999999'}, t: Date.now() - 11 * 60000})));
    await p.reload({waitUntil: 'networkidle'});
    ok('10 dakikadan eski aktarım verisi kabul edilmez', await p.inputValue('#i-fob') === '');
    await c.close(); }
  await b.close(); console.log('HATA SAYISI ' + hata); process.exit(hata ? 1 : 0);
})();
