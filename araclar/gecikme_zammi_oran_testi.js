// Gecikme zammı oran tablosu testi (SNS-MASTER-R10 madde 1).
// Her oran değişikliği için: değişiklikten önceki gün, değişiklik günü ve sonraki gün birer günlük gecikme zammı
// (100.000 TL × aylık oran ÷ 30) ve 2018–2019 dönemini kapsayan çok aylık örnekler bağımsız hesapla karşılaştırılır.
// Kullanım (depo kökünde): python3 -m http.server 8765 &  →  node araclar/gecikme_zammi_oran_testi.js
const { chromium } = require('playwright');
const ADRES = (process.argv[2] || 'http://localhost:8765') + '/hesaplama-merkezi/gecikme-zammi-faizi/';
// GİB / kamu kurumu tabloları ve Cumhurbaşkanı kararları (R10): başlangıç tarihi, aylık %
const ORAN = [['2010-10-19', 1.4], ['2018-09-05', 2], ['2019-07-01', 2.5], ['2019-10-02', 2], ['2019-12-30', 1.6],
  ['2022-07-21', 2.5], ['2023-11-14', 3.5], ['2024-05-21', 4.5], ['2025-11-13', 3.7], ['2026-11-27', 3.2]];
const gun = s => Date.UTC(+s.slice(0, 4), +s.slice(5, 7) - 1, +s.slice(8, 10)) / 864e5;
const iso = d => new Date(d * 864e5).toISOString().slice(0, 10);
const oran = d => { let o = ORAN[0][1]; for (const [s, r] of ORAN) if (gun(s) <= d) o = r; return o; };
// Bağımsız hesap: 6183 md. 51 — tam aylar için ay içindeki günlerin ağırlıklı oranı; ay kesri günlük (oran/30)
function ayEkle(v, n) { const t = new Date(v * 864e5), y = t.getUTCFullYear(), m = t.getUTCMonth() + n, g = t.getUTCDate(),
  son = new Date(Date.UTC(y, m + 1, 0)).getUTCDate(); return Date.UTC(y, m, Math.min(g, son)) / 864e5; }
function bagimsiz(a, vs, os) {
  const v = gun(vs), o = gun(os); let top = 0, n = 0, bas = v;
  while (ayEkle(v, n + 1) <= o) { const b = ayEkle(v, n + 1); let s = 0; for (let d = bas; d < b; d++) s += oran(d); top += a * (s / (b - bas)) / 100; n++; bas = b; }
  for (let d = bas; d < o; d++) top += a * oran(d) / 30 / 100;
  return top;
}
const sayi = t => +String(t).replace(/\./g, '').replace(',', '.').replace(/[^\d.-]/g, '');

(async () => {
  const br = await chromium.launch(); const pg = await br.newPage();
  await pg.route(/metricool|cloudflareinsights/, r => r.abort());
  await pg.goto(ADRES); const hata = []; let say = 0;
  async function hesap(a, v, o) {
    await pg.selectOption('#g-t', 'gz');
    await pg.fill('#g-a', String(a).replace('.', ','));
    await pg.fill('#g-v', v); await pg.fill('#g-o', o);
    await pg.dispatchEvent('#g-o', 'input');
    return sayi(await pg.textContent('#r-z'));
  }
  // 1. Sınır günleri (her değişiklik × 3)
  for (let i = 1; i < ORAN.length; i++) {
    const d = gun(ORAN[i][0]);
    for (const [g, bek] of [[d - 1, ORAN[i - 1][1]], [d, ORAN[i][1]], [d + 1, ORAN[i][1]]]) {
      const z = await hesap(100000, iso(g), iso(g + 1)); const b = Math.round(100000 * bek / 30) / 100;
      say++; if (Math.abs(z - b) > 0.011) hata.push(`${iso(g)} günü: araç ${z} beklenen ${b} (%${bek})`);
    }
  }
  // 2. Çok aylık örnekler (2018–2019 dönemi ve geçişler)
  for (const [v, o] of [['2018-08-15', '2019-01-15'], ['2018-09-05', '2019-12-30'], ['2019-06-10', '2019-10-20'],
                        ['2017-03-31', '2020-03-31'], ['2025-10-01', '2026-12-15']]) {
    const z = await hesap(250000, v, o); const b = Math.round(bagimsiz(250000, v, o) * 100) / 100;
    say++; if (Math.abs(z - b) > 0.02) hata.push(`${v}→${o}: araç ${z} bağımsız ${b}`);
  }
  // 3. Oran tablosu satırları
  const satir = await pg.$$eval('#g-oran tr', t => t.length); say++;
  if (satir !== ORAN.length) hata.push(`oran tablosu ${satir} satır, ${ORAN.length} beklenir`);
  await br.close();
  console.log(`Gecikme zammı oran testi: ${say} kontrol`); hata.forEach(h => console.log('HATA', h));
  console.log('HATA SAYISI', hata.length); process.exit(hata.length ? 1 : 0);
})();
