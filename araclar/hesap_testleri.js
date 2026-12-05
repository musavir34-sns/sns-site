// Hesaplama araçlarının çalışan sonuç dökümü: her araçta "Örnek veriyle doldur" çalıştırılır, girdiler ve sonuçlar
// _belgeler/HESAPLAMA-TESTLERI.md dosyasına yazılır. Bağımsız denetimde beklenen sonuçla karşılaştırmak içindir.
// Kullanım (depo kökünde, yerel sunucu açıkken): python3 -m http.server 8765 &  →  node araclar/hesap_testleri.js [http://localhost:8765]
// Not: kurlar.json o günkü TCMB kurlarıdır; dövizli sonuçlar güne göre değişir.
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const TABAN = process.argv[2] || 'http://localhost:8765';
(async () => {
  const dizin = 'hesaplama-merkezi';
  const araclar = fs.readdirSync(dizin).filter(d => {
    const f = path.join(dizin, d, 'index.html');
    return fs.existsSync(f) && !/http-equiv="refresh"/.test(fs.readFileSync(f, 'utf8').slice(0, 3000));
  }).sort();
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1280, height: 900}}); await p.route(/metricool|cloudflareinsights/, r => r.abort()); // test ziyaretleri istatistiğe gitmesin
  const kurlar = JSON.parse(fs.readFileSync('kurlar.json', 'utf8'));
  const c = ['# Hesaplama araçları: örnek girdi ve sonuç dökümü', '',
    '> `araclar/hesap_testleri.js` ile üretildi (' + new Date().toISOString().slice(0, 10) + '). Her araçta sayfadaki **Örnek veriyle doldur** düğmesi çalıştırılmış, ekrandaki girdiler ve sonuçlar olduğu gibi yazılmıştır.',
    '> Bağımsız denetimde: aynı girdilerle beklenen sonucu elle/mevzuattan hesaplayıp bu sonuçlarla karşılaştırın. Farkları araç adresi, girdi ve beklenen değerle bildirin.',
    '> Kullanılan TCMB kurları: ' + (kurlar.tarih || '') + ' · USD ' + ((kurlar.kurlar || {}).USD || '') + ' · EUR ' + ((kurlar.kurlar || {}).EUR || ''), ''];
  const ozet = [];
  for (const a of araclar) {
    const hatalar = []; const dinle = e => hatalar.push(e.message); p.on('pageerror', dinle);
    await p.goto(`${TABAN}/${dizin}/${a}/`); await p.waitForTimeout(700);
    const baslik = await p.evaluate(() => (document.querySelector('h1') || {}).textContent || '');
    await p.waitForTimeout(300);
    const dugme = await p.$('xpath=//button[contains(., "Örnek") or contains(., "örnek") or @id="k-ornek"]');
    if (!dugme) { ozet.push([a, baslik, 'örnek veri yok']); p.off('pageerror', dinle); continue; }
    await dugme.click(); await p.waitForTimeout(900);
    const veri = await p.evaluate(() => {
      const temiz = t => (t || '').replace(/\s+/g, ' ').trim();
      const kok = document.querySelector('section.hm') || document.body;
      const girdi = [];
      kok.querySelectorAll('label').forEach(l => {
        const el = l.querySelector('input,select,textarea') || (l.htmlFor && document.getElementById(l.htmlFor));
        if (!el || el.type === 'file' || el.type === 'hidden' || el.offsetParent === null) return;
        let v = el.tagName === 'SELECT' ? (el.options[el.selectedIndex] || {}).text : (el.type === 'checkbox' ? (el.checked ? 'evet' : 'hayır') : el.value);
        if (!v) return;
        const ad = temiz(Array.from(l.childNodes).filter(n => n.nodeType === 3 || (n.tagName && !/INPUT|SELECT|TEXTAREA/.test(n.tagName))).map(n => n.textContent).join(' '));
        girdi.push([ad || el.id, temiz(v)]);
      });
      // Etiketsiz satır girdileri (ör. ortak listesi): aynı satırdaki alanlar tek satırda
      const satirlar = new Map();
      kok.querySelectorAll('input,select').forEach(el => {
        if (el.closest('label') || el.closest('table') || el.type === 'file' || el.type === 'hidden' || el.type === 'button' || el.offsetParent === null) return;
        const v = el.tagName === 'SELECT' ? (el.options[el.selectedIndex] || {}).text : (el.type === 'checkbox' ? (el.checked ? 'evet' : 'hayır') : el.value);
        if (!v) return;
        const ad = el.getAttribute('aria-label') || el.placeholder || el.id;
        const k = el.parentElement; if (!satirlar.has(k)) satirlar.set(k, []);
        satirlar.get(k).push(temiz(ad) + ': ' + temiz(v));
      });
      satirlar.forEach(r => girdi.push(['(satır)', r.join(' · ')]));
      const sonuc = [];
      kok.querySelectorAll('.hm-kutu').forEach(k => { const s = k.querySelector('small'), bb = k.querySelector('b'), sp = k.querySelector('span'); if (bb && temiz(bb.textContent) && temiz(bb.textContent) !== '–') sonuc.push([temiz(s && s.textContent), temiz(bb.textContent), temiz(sp && sp.textContent)]) });
      const tablolar = [];
      kok.querySelectorAll('table').forEach(t => {
        if (t.offsetParent === null) return;
        const hucre = x => { const g = Array.from(x.querySelectorAll('input,select')).filter(e => e.type !== 'button' && e.type !== 'file').map(e => e.tagName === 'SELECT' ? (e.options[e.selectedIndex] || {}).text : (e.type === 'checkbox' ? (e.checked ? '✓' : '') : e.value)); return temiz([x.textContent].concat(g).join(' ')) };
        const sat = Array.from(t.rows).slice(0, 14).map(r => Array.from(r.cells).map(hucre));
        if (sat.length > 1 && sat.some(r => r.some(Boolean))) tablolar.push({ad: temiz((t.caption || {}).textContent), sat, toplam: t.rows.length});
      });
      return {girdi, sonuc, tablolar};
    });
    p.off('pageerror', dinle);
    ozet.push([a, baslik, hatalar.length ? 'sayfa hatası: ' + hatalar[0] : 'çalıştı']);
    c.push('---', '', '## ' + baslik, '', '`/' + dizin + '/' + a + '/`', '', '### Girdiler', '', '| Alan | Değer |', '| --- | --- |');
    veri.girdi.forEach(([k, v]) => c.push('| ' + k.replace(/\|/g, '/') + ' | ' + v.replace(/\|/g, '/') + ' |'));
    c.push('', '### Sonuçlar', '');
    if (veri.sonuc.length) { c.push('| Sonuç | Değer | Açıklama |', '| --- | --- | --- |'); veri.sonuc.forEach(r => c.push('| ' + r.map(x => x.replace(/\|/g, '/')).join(' | ') + ' |')); }
    veri.tablolar.forEach(t => {
      c.push('', '**' + (t.ad || 'Tablo') + '**' + (t.toplam > 14 ? ' (ilk 14 satır / ' + t.toplam + ')' : ''), '');
      const gen = Math.max(...t.sat.map(r => r.length));
      t.sat.forEach((r, i) => { while (r.length < gen) r.push(''); c.push('| ' + r.map(x => x.replace(/\|/g, '/')).join(' | ') + ' |'); if (i === 0) c.push('|' + ' --- |'.repeat(gen)); });
    });
    if (hatalar.length) c.push('', '**Sayfa hatası:** ' + hatalar.join('; '));
    c.push('');
  }
  await b.close();
  const bas = c.slice(0, 6);
  bas.push('## Özet', '', '| Araç | Başlık | Durum |', '| --- | --- | --- |', ...ozet.map(r => '| `' + r[0] + '` | ' + r[1] + ' | ' + r[2] + ' |'), '');
  fs.writeFileSync('_belgeler/HESAPLAMA-TESTLERI.md', bas.concat(c.slice(6)).join('\n') + '\n');
  console.log('_belgeler/HESAPLAMA-TESTLERI.md:', ozet.length, 'araç;', ozet.filter(r => r[2] !== 'çalıştı').map(r => r[0] + ': ' + r[2]).join(' | '));
})();
