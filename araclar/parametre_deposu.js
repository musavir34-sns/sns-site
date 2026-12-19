/* SNS-D011 merkezî parametre deposu, prototip (SNS-MASTER-R09 madde 2).
   Canlı araçlara bağlı DEĞİLDİR. Python ikizi: araclar/parametre_deposu.py (aynı kural).
   SNSParam.al(depo, kod, tarih) -> {durum:'yururlukte'|'ilan_edilmedi'|'kayit_yok', deger, dayanak}
   Önceki yıla veya en yakın kayda düşülmez. */
(function (kok) {
  function tarih(t) {
    t = String(t);
    if (/^\d{4}$/.test(t)) return t + '-01-01';
    if (!/^\d{4}-\d{2}-\d{2}$/.test(t)) throw new Error('tarih YYYY veya YYYY-AA-GG olmalı: ' + t);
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
        return { durum: 'yururlukte', deger: k.deger, dayanak: k.dayanak, kayit: k };
      }
    }
    return { durum: 'kayit_yok', deger: null };
  }
  function tarifeVergi(dilimler, matrah) {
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
