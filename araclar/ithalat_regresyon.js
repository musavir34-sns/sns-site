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
  // R-06 ve R-07 aktarım yolundan bağımsızdır (R02: bilinen hata kilitlenmez). Bugün URL ile, 2.0'da sekme içi aktarımla aynı sonucu vermeli.
  // R-06: FOB/CIF aracından ithalata aktarım → ithalat aracında mal bedeli alanı CIF tutarını gösterir
  { const p = await b.newPage(); await p.route(/metricool|cloudflareinsights/, r => r.abort());
    await p.goto(TABAN + '/hesaplama-merkezi/fob-cif/', {waitUntil: 'networkidle'}); await p.click('#v-ornek'); await p.waitForTimeout(150);
    const cif = (await p.textContent('#r-cif')).trim().split(' ')[0]; // FOB/CIF aracının ekranda gösterdiği CIF
    await Promise.all([p.waitForURL(/ithalat-maliyeti/), p.click('#v-ithalat')]); await p.waitForLoadState('networkidle');
    const fob = await p.inputValue('#i-fob'); const nav = await p.inputValue('#i-nav');
    yaz('R-06', 'FOB/CIF → ithalat aktarımı', fob === cif && nav === '', 'i-fob ' + fob + ' · i-nav "' + nav + '" (beklenen ' + cif + ' ve boş)'); await p.close(); }
  // R-07: ithalattan kâr marjına aktarım → kâr marjı aracında maliyet alanı birim maliyeti gösterir
  { const p = await sayfa(); await doldur(p, V.taban);
    await Promise.all([p.waitForURL(/kar-marji/), p.click('#i-kar')]); await p.waitForLoadState('networkidle');
    const m = await p.inputValue('#k-mal'); yaz('R-07', 'ithalat → kâr marjı aktarımı', m === '6.251,84', 'k-mal ' + m + ' (beklenen 6.251,84)'); await p.close(); }
  await b.close(); console.log(hata ? hata + ' fark' : 'Tümü tamam'); process.exit(hata ? 1 : 0);
})();
