// Gecikme zammı testi (SNS-MASTER-R10 madde 1, R11 madde 1).
// Kural (Tahsilat Genel Tebliği Seri: A Sıra No: 1): vade günü hariç, ödeme günü dahil; tam aylık dönem içinde oran değişirse
// dönemin tamamına eski (dönem başındaki) oran; ay kesrinde günlük oran = aylık / 30, 6 haneye yukarı tamamlanır, değişiklik
// günü dahil yeni oran; 30 günlük ay kesri tam ay.
// Resmî örnek: Tebliğin Örnek 9'u (120 TL KDV, vade 26.12.2004, ödeme 15.05.2005, oran %4 → %3) = 20,28 TL.
// Kullanım (depo kökünde): python3 -m http.server 8765 &  →  node araclar/gecikme_zammi_oran_testi.js
const { chromium } = require('playwright');
const ADRES = (process.argv[2] || 'http://localhost:8765') + '/hesaplama-merkezi/gecikme-zammi-faizi/';
const ORAN = [['2010-10-19', 1.4], ['2018-09-05', 2], ['2019-07-01', 2.5], ['2019-10-02', 2], ['2019-12-30', 1.6],
  ['2022-07-21', 2.5], ['2023-11-14', 3.5], ['2024-05-21', 4.5], ['2025-11-13', 3.7], ['2026-11-27', 3.2]];
const gun = s => Date.UTC(+s.slice(0, 4), +s.slice(5, 7) - 1, +s.slice(8, 10)) / 864e5;
const iso = d => new Date(d * 864e5).toISOString().slice(0, 10);
// Bağımsız hesap (aracın kodundan ayrı yazıldı)
const g6 = r => { const x = Math.round(r / 3000 * 1e12) / 1e12; return Math.ceil(x * 1e6 - 1e-7) / 1e6; };
const oranOf = (T, d) => { let o = T[0][1]; for (const [s, r] of T) if (gun(s) <= d) o = r; return o; };
function ayEkle(v, n) { const t = new Date(v * 864e5), y = t.getUTCFullYear(), m = t.getUTCMonth() + n, g = t.getUTCDate(),
  son = new Date(Date.UTC(y, m + 1, 0)).getUTCDate(); return Date.UTC(y, m, Math.min(g, son)) / 864e5; }
function bagimsiz(T, a, vs, os) {
  const v = gun(vs), o = gun(os); let top = 0, n = 0, bas = v;
  while (ayEkle(v, n + 1) <= o) { top += a * oranOf(T, bas + 1) / 100; bas = ayEkle(v, ++n); }
  const kg = o - bas;
  if (kg === 30) top += a * oranOf(T, bas + 1) / 100;
  else for (let d = bas + 1; d <= o; d++) top += a * g6(oranOf(T, d));
  return top;
}
const sayi = t => +String(t).replace(/\./g, '').replace(',', '.').replace(/[^\d.-]/g, '');
const yuv = x => Math.round(x * 100) / 100;

(async () => {
  const br = await chromium.launch(); const pg = await br.newPage();
  await pg.route(/metricool|cloudflareinsights/, r => r.abort());
  await pg.goto(ADRES); const hata = []; let say = 0;
  const ok = (k, m) => { say++; if (!k) hata.push(m); };
  async function hesap(a, v, o) {
    await pg.selectOption('#g-t', 'gz');
    await pg.fill('#g-a', String(a).replace('.', ','));
    await pg.fill('#g-v', v); await pg.fill('#g-o', o);
    await pg.dispatchEvent('#g-o', 'input');
    return sayi(await pg.textContent('#r-z'));
  }
  // 1. Resmî Örnek 9 (araç motoru, tebliğdeki oranlarla)
  const o9 = await pg.evaluate(() => HM.gzMotor.hesap([['2004-01-01', 4], ['2005-03-02', 3]], 120, '2004-12-26', '2005-05-15'));
  ok(yuv(o9.top) === 20.28, `Örnek 9 toplam ${o9.top} (20,28 beklenir)`);
  ok(JSON.stringify(o9.ay) === '[4,4,4,3]', `Örnek 9 aylık oranlar ${JSON.stringify(o9.ay)} ([4,4,4,3] beklenir)`);
  ok(o9.kg === 19 && yuv(o9.kesir) === 2.28, `Örnek 9 kesir ${o9.kg} gün / ${o9.kesir} (19 gün / 2,28 beklenir)`);
  // 2. Günlük oranın 6 haneye yukarı tamamlanması
  const g6Beklenen = { 1.4: 0.000467, 1.6: 0.000534, 2: 0.000667, 2.5: 0.000834, 3: 0.001, 3.2: 0.001067, 3.5: 0.001167, 3.7: 0.001234, 4: 0.001334, 4.5: 0.0015 };
  const g6Arac = await pg.evaluate(k => k.map(r => HM.gzMotor.g6(+r)), Object.keys(g6Beklenen));
  Object.values(g6Beklenen).forEach((b, i) => ok(g6Arac[i] === b, `g6(${Object.keys(g6Beklenen)[i]}) = ${g6Arac[i]}, ${b} beklenir`));
  // 3. Sınır günleri: her değişiklik için önceki gün, değişiklik günü, sonraki gün (birer günlük kesir)
  for (let i = 1; i < ORAN.length; i++) {
    const d = gun(ORAN[i][0]);
    for (const [g, bek] of [[d - 1, ORAN[i - 1][1]], [d, ORAN[i][1]], [d + 1, ORAN[i][1]]]) {
      const z = await hesap(100000, iso(g - 1), iso(g)); const b = yuv(100000 * g6(bek));
      ok(Math.abs(z - b) < 0.006, `${iso(g)} günü: araç ${z} beklenen ${b} (%${bek})`);
    }
  }
  // 4. Tam ay içinde oran değişikliği → eski oran; dönem değişiklik günü başlıyorsa yeni oran
  ok(await hesap(100000, '2026-11-20', '2026-12-20') === 3700, 'Ay içinde değişiklik (21.11–20.12): %3,7 eski oran beklenir');
  ok(await hesap(100000, '2026-11-26', '2026-12-26') === 3200, 'Dönem 27.11 başlıyor: %3,2 beklenir');
  ok(await hesap(100000, '2019-06-15', '2019-07-15') === 2000, 'Ay içinde 01.07.2019 değişikliği: %2 eski oran beklenir');
  // 5. 30 günlük ay kesri tam ay
  ok(await hesap(100000, '2026-07-01', '2026-08-31') === 7400, '30 günlük kesir tam ay: 2 × 3.700 beklenir');
  // 6. Çok aylık örnekler (bağımsız hesapla)
  for (const [v, o] of [['2018-08-15', '2019-01-15'], ['2018-09-05', '2019-12-30'], ['2019-06-10', '2019-10-20'],
                        ['2017-03-31', '2020-03-31'], ['2025-10-01', '2026-12-15'], ['2026-10-30', '2026-12-19']]) {
    const z = await hesap(250000, v, o); const b = yuv(bagimsiz(ORAN, 250000, v, o));
    ok(Math.abs(z - b) < 0.011, `${v}→${o}: araç ${z} bağımsız ${b}`);
  }
  // 7. Oran tablosu satırları
  const satir = await pg.$$eval('#g-oran tr', t => t.length);
  ok(satir === ORAN.length, `oran tablosu ${satir} satır, ${ORAN.length} beklenir`);
  await br.close();
  console.log(`Gecikme zammı testi: ${say} kontrol`); hata.forEach(h => console.log('HATA', h));
  console.log('HATA SAYISI', hata.length); process.exit(hata.length ? 1 : 0);
})();
