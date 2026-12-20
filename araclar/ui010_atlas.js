// SNS-UI-010-R03 · "SNS Atlas" hedef pazar haritası üreticisi
// Veri: Natural Earth 1:50m ülke sınırları (kamu malı) · world-atlas@2.0.2 TopoJSON dağıtımı (ISC lisansı)
//       https://www.naturalearthdata.com/  ·  https://github.com/topojson/world-atlas
// Sadeleştirme: topojson-simplify (ESIK=0.02 steradyan×1e-4 civarı; çıktı ~40–60 KB)
// Projeksiyon: konik eşit alanlı (d3-geo geoConicEqualArea, standart paraleller 25° ve 50°K, merkez meridyen 30°D)
// Kullanım: NODE_PATH=<world-atlas, topojson-client, d3-geo kurulu klasör>/node_modules node araclar/ui010_atlas.js
// Çıktı: kaynak/ui/atlas-r03.svg (yalnız şekiller; etiketler ve dil, ui_signature.py tarafından eklenir)
//        kaynak/ui/atlas-r03.json (pazar numara noktaları, piksel)
// Harita ofis, şube, temsilcilik, iş hacmi veya rota göstermez.
const fs = require('fs');
const topo = require('topojson-client');
const d3 = require('d3-geo');
const ts = require('topojson-simplify');
// Sadeleştirme (Visvalingam, küresel alan eşiği): küçük pazarlar (Lübnan, Katar) tanınır kalır, dosya küçülür
const world = ts.simplify(ts.presimplify(require('world-atlas/countries-50m.json')), Number(process.env.ESIK || 0.02));
const W = 720, H = 560;
const ulkeler = topo.feature(world, world.objects.countries);
// ISO 3166-1 sayısal kod → kısa kod
const PAZAR = { '434': 'LBY', '818': 'EGY', '422': 'LBN', '368': 'IRQ', '364': 'IRN', '682': 'SAU', '634': 'QAT', '784': 'ARE', '826': 'GBR' };
const MERKEZ = '792'; // Türkiye
// Numara işaretlerinin konumu (boylam, enlem): ülke içinde, küçük ülkelerde kıyı dışına taşmayacak biçimde
const NOKTA = { LBY: [17.5, 27.0], EGY: [29.8, 26.2], LBN: [35.9, 33.9], IRQ: [43.6, 33.0], IRN: [54.5, 32.4], SAU: [44.8, 23.8], QAT: [51.2, 25.3], ARE: [54.3, 23.6], GBR: [-1.8, 52.6], TUR: [32.8, 39.2] };
const kutu = { type: 'Feature', geometry: { type: 'Polygon', coordinates: [[[-11, 36], [-11, 59], [25, 61], [64, 44], [64, 13], [34, 12], [-11, 36]]] } };
const proj = d3.geoConicEqualArea().parallels([25, 50]).rotate([-30, 0]).fitExtent([[18, 18], [W - 18, H - 18]], kutu).clipExtent([[-2, -2], [W + 2, H + 2]]);
const yol = d3.geoPath(proj).digits(0);
const cerceve = [[0, 0], [W, H]];
let govde = '';
for (const f of ulkeler.features) {
  const b = yol.bounds(f);
  if (!isFinite(b[0][0]) || b[1][0] < -40 || b[0][0] > W + 40 || b[1][1] < -40 || b[0][1] > H + 40) continue;
  const d = yol(f); if (!d) continue;
  const kod = f.id === MERKEZ ? 'TUR' : PAZAR[f.id];
  const sinif = kod === 'TUR' ? 'at-tr' : kod ? 'at-p' : 'at-u';
  govde += `<path class="${sinif}"${kod ? ` data-k="${kod}"` : ''} d="${d}"/>`;
}
// graticule: 10° aralıklı ince meridyen/paralel
const ag = d3.geoGraticule().step([10, 10]).extent([[-20, 0], [70, 70]]);
const agd = yol(ag());
const svg = `<svg class="atlas" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="at-kes"><rect width="${W}" height="${H}"/></clipPath></defs>` +
  `<g clip-path="url(#at-kes)"><rect class="at-deniz" width="${W}" height="${H}"/><path class="at-ag" d="${agd}"/>${govde}</g></svg>`;
const noktalar = {};
for (const [k, ll] of Object.entries(NOKTA)) { const p = proj(ll); noktalar[k] = [Math.round(p[0] * 10) / 10, Math.round(p[1] * 10) / 10]; }
fs.writeFileSync('kaynak/ui/atlas-r03.svg', svg);
fs.writeFileSync('kaynak/ui/atlas-r03.json', JSON.stringify({ kaynak: 'Natural Earth 1:50m (kamu malı), world-atlas@2.0.2', W, H, noktalar }, null, 1));
console.log('atlas', svg.length, 'bayt', Object.keys(noktalar).length, 'nokta');
