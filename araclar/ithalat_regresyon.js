// İthalat Maliyeti regresyon testi (plan 18 §9.1, R-01…R-07). Sayfayı değiştirmez; araclar/ithalat_vektorler.json
// içindeki vektörleri sitedeki araca girip ekrandaki sonuçları karşılaştırır. Python ikiziyle aynı vektörleri kullanır.
// Kullanım (depo kökünde): python3 araclar/sayfala.py && python3 -m http.server 8765 &  →  NODE_PATH=$(npm root -g) node araclar/ithalat_regresyon.js
const {chromium} = require('playwright'); const fs = require('fs');
const TABAN = process.argv[2] || 'http://localhost:8765';
const URL = TABAN + '/hesaplama-merkezi/ithalat-maliyeti/';
const V = JSON.parse(fs.readFileSync(__dirname + '/ithalat_vektorler.json', 'utf8'));
(async () => {
  const b = await chromium.launch(); let hata = 0;
  async function sayfa(hash) { const p = await b.newPage(); await p.route(/metricool|cloudflareinsights/, r => r.abort());
    await p.goto(URL + (hash || ''), {waitUntil: 'networkidle'}); return p; }
  async function doldur(p, g) { for (const [k, v] of Object.entries(g)) {
      if (k === 'i-kdv' || k === 'i-indir') await p.selectOption('#' + k, v); else await p.fill('#' + k, v); } await p.waitForTimeout(100); }
  const sonuc = p => p.evaluate(() => { const t = i => document.getElementById(i).textContent.trim(); return {vergi: t('r-vergi'), mal: t('r-mal'), birim: t('r-birim')}; });
  function yaz(kod, ad, ok, ek) { hata += !ok; console.log(kod + ' ' + (ok ? 'TAMAM' : 'FARK') + '  ' + ad + (ok ? '' : '\n   ' + ek)); }
  for (const t of V.regresyon) { const p = await sayfa(); await doldur(p, Object.assign({}, V.taban, t.degisen)); const s = await sonuc(p);
    yaz(t.kod, t.ad, JSON.stringify(s) === JSON.stringify(t.beklenen), 'beklenen ' + JSON.stringify(t.beklenen) + '\n   bulunan  ' + JSON.stringify(s)); await p.close(); }
  // R-06: #cif aktarımı, navlun girilmeden → maliyet = CIF × kur
  { const p = await sayfa('#cif=1000&pb=USD'); await doldur(p, {'i-kur': '50,0000', 'i-mik': '1', 'i-gv': '0', 'i-igv': '0', 'i-otv': '0', 'i-harc': '0', 'i-once': '0', 'i-sonra': '0'});
    const s = await sonuc(p); yaz('R-06', '#cif aktarımı (navlun yok)', s.mal === '50.000,00 TL', 'bulunan ' + s.mal); await p.close(); }
  // R-07: kâr marjı bağlantısı birim maliyeti taşır (2.0'da URL yerine sessionStorage olacak, bkz. N-21)
  { const p = await sayfa(); await doldur(p, V.taban); const h = await p.getAttribute('#i-kar', 'href');
    yaz('R-07', 'kâr marjı aktarımı', /#maliyet=6251\.84&pb=TL$/.test(h || ''), 'bulunan ' + h); await p.close(); }
  await b.close(); console.log(hata ? hata + ' fark' : 'Tümü tamam'); process.exit(hata ? 1 : 0);
})();
