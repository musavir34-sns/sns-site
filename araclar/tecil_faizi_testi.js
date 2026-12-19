// Gün esaslı tecil faizi testi (SNS-MASTER-R11 madde 2).
// Formül: taksit × yıllık oran × gün ÷ 36.000; gün = başlangıç günü dahil, ödeme günü dahil.
// Resmî örnek: Tahsilat Genel Tebliği (Seri: A Sıra No: 1) I.A Örnek 1 — 5 × 2.000 TL, %24, faiz başlangıcı 01.05.2007,
// ödemeler 30.05 / 28.06 / 31.07 / 27.08 / 28.09.2007 → 30 / 59 / 92 / 119 / 151 gün; 40,00 / 78,67 / 122,67 / 158,67 / 201,33; toplam 601,34.
// Kullanım (depo kökünde): python3 -m http.server 8765 &  →  node araclar/tecil_faizi_testi.js
const { chromium } = require('playwright');
const ADRES = (process.argv[2] || 'http://localhost:8765') + '/hesaplama-merkezi/vergi-borcu-taksitlendirme/';
const sayi = t => +String(t).replace(/\./g, '').replace(',', '.').replace(/[^\d.-]/g, '');
(async () => {
  const br = await chromium.launch(); const pg = await br.newPage();
  await pg.route(/metricool|cloudflareinsights/, r => r.abort());
  await pg.goto(ADRES); const hata = []; let say = 0;
  const ok = (k, m) => { say++; if (!k) hata.push(m); };
  // 1. Seri A/1 Örnek 1
  const o1 = await pg.evaluate(() => { const M = HM.tecilMotor, R = [['2000-01-01', 24]], b = M.gun('2007-05-01');
    return ['2007-05-30', '2007-06-28', '2007-07-31', '2007-08-27', '2007-09-28'].map(d => ({ gun: M.gun(d) - b + 1, faiz: M.faiz(2000, b, M.gun(d), R) })); });
  ok(JSON.stringify(o1.map(x => x.gun)) === '[30,59,92,119,151]', 'Örnek 1 gün sayıları ' + JSON.stringify(o1.map(x => x.gun)));
  ok(JSON.stringify(o1.map(x => x.faiz)) === '[40,78.67,122.67,158.67,201.33]', 'Örnek 1 faizler ' + JSON.stringify(o1.map(x => x.faiz)));
  ok(Math.round(o1.reduce((s, x) => s + x.faiz, 0) * 100) / 100 === 601.34, 'Örnek 1 toplam 601,34');
  // 2. B/21 planı: başvuru 15.12.2026, 120.000 TL, 12 taksit, %18 → 1. taksit 28.02.2027, 76 gün, 380 TL
  const p = await pg.evaluate(() => HM.tecilMotor.plan(120000, 12, '2026-12-15', [['2000-01-01', 18]], [2027, 2]));
  ok(p[0].vade === '2027-02-28' && p[0].gun === 76 && p[0].faiz === 380, '1. taksit ' + JSON.stringify(p[0]));
  ok(p[11].vade === '2028-01-31' && p[11].gun === 413 && p[11].faiz === Math.round(10000 * 18 * 413 / 36000 * 100) / 100, '12. taksit ' + JSON.stringify(p[11]));
  ok(p.every(x => x.tutar === 10000), 'eşit taksit');
  // 3. Lira kesirleri ilk taksite
  const t = await pg.evaluate(() => HM.tecilMotor.taksitler(300000, 36));
  ok(t[0] === 8345 && t[1] === 8333 && Math.round(t.reduce((s, x) => s + x, 0)) === 300000, 'kesir ilk taksite ' + t.slice(0, 2));
  const t2 = await pg.evaluate(() => HM.tecilMotor.taksitler(1000.55, 3));
  ok(t2[0] === 334.55 && t2[1] === 333, 'kuruşlu borç ' + t2);
  // 4. Erken ödeme: fiilî ödeme günü
  const e = await pg.evaluate(() => HM.tecilMotor.plan(120000, 12, '2026-12-15', [['2000-01-01', 18]], [2027, 2], ['2027-01-31']));
  ok(e[0].odeme === '2027-01-31' && e[0].gun === 48 && e[0].faiz === 240, 'erken ödeme ' + JSON.stringify(e[0]));
  // 5. Mevcut tecil, oran dönemleri (md. 10): 28.11–02.12 %29, 03.12'den %18 → 10.000 × (5×29 + 60×18) / 36.000
  const m = await pg.evaluate(() => { const M = HM.tecilMotor; return M.faiz(10000, M.gun('2026-11-28'), M.gun('2027-01-31'), [['2000-01-01', 29], ['2026-12-03', 18]]); });
  ok(m === 340.28, 'oran dönemleri ' + m);
  // 6. Arayüz: örnek veri (başvuru 15.12.2026) — 1. taksit satırı tarih ve gün sayısı, ilk taksit tutarı
  await pg.click('#l-ornek');
  const satir = await pg.textContent('#l-plan tr:first-child td:first-child');
  ok(/28\.02\.2027 \(76 gün\)/.test(satir), 'arayüz 1. satır: ' + satir);
  const ilk = sayi(await pg.textContent('#r-ilk'));
  const pk = await pg.evaluate(() => [HM.tecilMotor.plan(300000, 36, '2026-12-15', [['2000-01-01', 18]], [2027, 2])[0], HM.tecilMotor.plan(700000, 60, '2026-12-15', [['2000-01-01', 18]], [2027, 2])[0]]);
  ok(Math.abs(ilk - (pk[0].tutar + pk[0].faiz + pk[1].tutar + pk[1].faiz)) < 0.011, `ilk taksit ${ilk}`);
  ok((await pg.inputValue('#l-fz')) === '18', '%18 varsayılan korunuyor');
  await br.close();
  console.log(`Tecil faizi testi: ${say} kontrol`); hata.forEach(h => console.log('HATA', h));
  console.log('HATA SAYISI', hata.length); process.exit(hata.length ? 1 : 0);
})();
