// İhracat belgeleri: isteğe bağlı taslak saklama ve tüm taslağı temizleme (SNS-MASTER-R11 madde 6).
// Kullanım: python3 -m http.server 8765 &  →  node araclar/ihracat_taslak_testi.js
const { chromium } = require('playwright');
const ADRES = (process.argv[2] || 'http://localhost:8765') + '/hesaplama-merkezi/ihracat-belgeleri/';
const K = 'sns-ihracat-belge-v1';
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext(); const pg = await ctx.newPage();
  await pg.route(/metricool|cloudflareinsights/, r => r.abort());
  const hata = []; let say = 0; const ok = (k, m) => { say++; if (!k) hata.push(m); };
  const kayit = () => pg.evaluate(k => localStorage.getItem(k), K);
  pg.on('dialog', d => { hata.push('tarayıcı penceresi açıldı: ' + d.message()); d.dismiss(); });
  await pg.goto(ADRES);
  ok(!(await pg.isChecked('#ib-sakla')), 'Yeni kullanıcıda saklama kapalı olmalı');
  await pg.fill('[data-b="seller.name"]', 'Deneme İhracat A.Ş.'); await pg.waitForTimeout(700);
  ok((await kayit()) === null, 'Saklama kapalıyken localStorage yazıldı');
  await pg.check('#ib-sakla'); await pg.waitForTimeout(100);
  ok(((await kayit()) || '').includes('Deneme İhracat'), 'Saklama açılınca taslak kaydedilmedi');
  await pg.fill('[data-b="buyer.name"]', 'Buyer LLC'); await pg.waitForTimeout(700);
  ok(((await kayit()) || '').includes('Buyer LLC'), 'Açıkken değişiklik kaydedilmedi');
  await pg.reload();
  ok(await pg.isChecked('#ib-sakla'), 'Yeniden yüklemede saklama durumu korunmadı');
  ok((await pg.inputValue('[data-b="seller.name"]')) === 'Deneme İhracat A.Ş.', 'Taslak geri yüklenmedi');
  await pg.click('#ib-temizle');
  ok((await kayit()) !== null && /tekrar/.test(await pg.textContent('#ib-temizle')), 'İlk tıklamada silinmemeli, onay istenmeli');
  await pg.click('#ib-temizle'); await pg.waitForTimeout(100);
  ok((await kayit()) === null || !(await kayit()).includes('Deneme'), 'İkinci tıklamada taslak silinmedi');
  ok((await pg.inputValue('[data-b="seller.name"]')) === '', 'Form temizlenmedi');
  ok((await pg.textContent('#ib-temizle')) === 'Tüm taslağı temizle', 'Düğme metni eski hâline dönmedi');
  await pg.fill('[data-b="seller.name"]', 'Yeni Firma'); await pg.waitForTimeout(700);
  await pg.uncheck('#ib-sakla');
  ok((await kayit()) === null, 'Saklama kapatılınca kayıt silinmedi');
  await pg.reload();
  ok(!(await pg.isChecked('#ib-sakla')) && (await pg.inputValue('[data-b="seller.name"]')) === '', 'Kapalıyken yeniden yüklemede veri kalmamalı');
  const not = await pg.textContent('#ib-sakla-not'); ok(/saklanmıyor/.test(not), 'Bilgi notu yok');
  await br.close();
  console.log(`İhracat taslak testi: ${say} kontrol`); hata.forEach(h => console.log('HATA', h));
  console.log('HATA SAYISI', hata.length); process.exit(hata.length ? 1 : 0);
})();
