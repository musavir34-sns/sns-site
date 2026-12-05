// Aylık bülten PDF'leri: araclar/bulten-baski/<yyyy-aa>.html (sayfala.py üretir) → bulten/pdf/SNS-Bulten-<Ay>-<Yıl>.pdf
// Kullanım (depo kökünde): node araclar/bulten_pdf.js [yyyy-aa ...]   — ay verilmezse tümü
// Gerekenler: playwright ve yerel Fraunces + Manrope yazı tipleri (~/.fonts)
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const AY = {'01':'Ocak','02':'Subat','03':'Mart','04':'Nisan','05':'Mayis','06':'Haziran','07':'Temmuz','08':'Agustos','09':'Eylul','10':'Ekim','11':'Kasim','12':'Aralik'};
(async () => {
  const dir = 'araclar/bulten-baski'; const secim = process.argv.slice(2);
  const aylar = fs.readdirSync(dir).filter(f => /^\d{4}-\d{2}\.html$/.test(f)).map(f => f.slice(0, 7)).filter(a => !secim.length || secim.includes(a));
  fs.mkdirSync('bulten/pdf', {recursive: true});
  const b = await chromium.launch(); const p = await b.newPage(); await p.route(/metricool|cloudflareinsights/, r => r.abort()); // istatistiğe gitmesin
  for (const a of aylar) {
    await p.goto('file://' + path.resolve(dir, a + '.html')); await p.evaluate(() => document.fonts.ready);
    const tasma = await p.evaluate(() => [...document.querySelectorAll('.s')].map((s, i) => { const ic = s.querySelector('.ic'), alt = s.querySelector('.alt'); return ic.getBoundingClientRect().bottom > alt.getBoundingClientRect().top + 1 ? i + 1 : 0 }).filter(Boolean));
    const [y, m] = a.split('-'); const hedef = `bulten/pdf/SNS-Bulten-${AY[m]}-${y}.pdf`;
    await p.pdf({path: hedef, preferCSSPageSize: true, printBackground: true});
    console.log(hedef, tasma.length ? 'UYARI: altbilgiyle çakışan sayfa ' + tasma.join(',') : 'tamam');
  }
  await b.close();
})();
