// TR/EN/AR/FA sayı biçimi testi (plan 18 iş 3). Bugünkü ortak HM.sayi (kaynak/hesap/_ortak.js) her vektörü nasıl okuyor,
// kullanıcının kastettiği değerle karşılaştırır. Sayfayı değiştirmez. Kullanım (depo kökünde): node araclar/sayi_bicim_testi.js
const fs = require('fs'), vm = require('vm');
const ctx = {window: {}, document: {querySelectorAll: () => []}}; vm.createContext(ctx);
vm.runInContext(fs.readFileSync('kaynak/hesap/_ortak.js', 'utf8') + ';this.HM=HM;', ctx);
const V = JSON.parse(fs.readFileSync(__dirname + '/sayi_bicim_vektorleri.json', 'utf8')).vektorler;
let dogru = 0, yanlis = 0, satir = ['| Dil | Girdi | Kasıt | Bugün HM.sayi | Bugün | 2.0 beklenen |', '|---|---|---|---|---|---|'];
for (const t of V) { const b = ctx.HM.sayi(t.girdi); const sonuc = Number.isNaN(b) ? 'okunamadı' : String(b);
  const ok = t.kasit === null ? Number.isNaN(b) : b === t.kasit; ok ? dogru++ : yanlis++;
  satir.push(`| ${t.dil} | \`${t.girdi}\` | ${t.kasit === null ? 'belirsiz/hatalı' : t.kasit} | ${sonuc} | ${ok ? 'doğru' : '**yanlış**'} | ${t.beklenen_2_0} |`); }
console.log(satir.join('\n')); console.log(`\nBugün: ${dogru} doğru, ${yanlis} yanlış / ${V.length}`);
