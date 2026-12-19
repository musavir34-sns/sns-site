/* SNS-D011 merkezî parametre deposu, prototip (SNS-MASTER-R09 madde 2).
   Canlı araçlara bağlı DEĞİLDİR. Python ikizi: araclar/parametre_deposu.py (aynı kural).
   SNSParam.al(depo, kod, tarih) -> {durum:'yururlukte'|'ilan_edilmedi'|'kayit_yok', deger, dayanak}
   Önceki yıla veya en yakın kayda düşülmez. */
(function (kok) {
  /* R10: gerçek takvim doğrulaması; Arapça (٠-٩, U+0660) ve Farsça (۰-۹, U+06F0) rakamlar ASCII'ye çevrilir */
  function rakam(s) {
    return s.replace(/[\u0660-\u0669]/g, function (c) { return String(c.charCodeAt(0) - 0x0660); })
            .replace(/[\u06F0-\u06F9]/g, function (c) { return String(c.charCodeAt(0) - 0x06F0); });
  }
  function tarih(t) {
    if (typeof t === 'number') { if (!Number.isInteger(t)) throw new Error('tarih metin veya yıl olmalı: ' + t); }
    else if (typeof t !== 'string') throw new Error('tarih metin veya yıl olmalı: ' + t);
    t = rakam(String(t).trim());
    if (/^[0-9]{4}$/.test(t)) t = t + '-01-01';
    if (!/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(t)) throw new Error('tarih YYYY veya YYYY-AA-GG olmalı: ' + t);
    var p = t.split('-').map(Number), d = new Date(Date.UTC(p[0], p[1] - 1, p[2]));
    if (p[0] < 1 || d.getUTCFullYear() !== p[0] || d.getUTCMonth() !== p[1] - 1 || d.getUTCDate() !== p[2])
      throw new Error('takvimde olmayan tarih: ' + t);
    return t;
  }
  function al(depo, kod, t) {
    var p = depo.parametreler[kod];
    if (!p) return { durum: 'kayit_yok', deger: null };
    t = tarih(t);
    for (var i = 0; i < p.kayitlar.length; i++) {
      var k = p.kayitlar[i];
      if (k.gecerlilik_baslangic <= t && (k.gecerlilik_bitis === null || t <= k.gecerlilik_bitis)) {
        if (k.durum === 'ilan_edilmedi') return { durum: 'ilan_edilmedi', deger: null, dayanak: k.dayanak || null };
        return { durum: 'yururlukte', deger: k.deger, dayanak: k.dayanak, teyit: k.kaynak_teyidi || null, kayit: k };
      }
    }
    return { durum: 'kayit_yok', deger: null };
  }
  function tarifeVergi(dilimler, matrah) {
    if (typeof matrah !== 'number' || !isFinite(matrah) || matrah < 0) throw new Error('geçersiz matrah: ' + matrah);
    var v = 0, alt = 0;
    dilimler.forEach(function (d) {
      var ust = d[0] === null ? Infinity : d[0];
      if (matrah > alt) v += (Math.min(matrah, ust) - alt) * d[1];
      alt = ust;
    });
    return v;
  }
  var api = { al: al, tarifeVergi: tarifeVergi };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else kok.SNSParam = api;
})(this);
