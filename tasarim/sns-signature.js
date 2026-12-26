/* SNS-UI-010-R03 · Signature davranışları (prototip). Hesap kodlarına, kur ve gündem botlarına dokunmaz.
   1) Finansal Dizin: Hesaplama Merkezi mega menüsüne özgün ikonlar ve gerçek araç araması (54 araç + pratik bilgiler).
   2) SNS Atlas: liste ↔ harita vurgusu (klavye ile de çalışır; liste her zaman kullanılabilir).
   3) Yazılarda içindekiler: okunan bölümü işaretler. */
(function () {
  'use strict';
  var ARACLAR = [["Commercial Invoice, Proforma ve Packing List", "/hesaplama-merkezi/ihracat-belgeleri/", "Dış ticaret ve lojistik"], ["Incoterms® 2020 rehberi", "/hesaplama-merkezi/incoterms/", "Dış ticaret ve lojistik"], ["Packing list ve taşıma ağırlığı", "/hesaplama-merkezi/packing-list/", "Dış ticaret ve lojistik"], ["Taşıma şekli karşılaştırma", "/hesaplama-merkezi/tasima-karsilastirma/", "Dış ticaret ve lojistik"], ["CBM ve konteyner doluluğu", "/hesaplama-merkezi/konteyner/", "Dış ticaret ve lojistik"], ["FOB · CFR · CIF kıymet", "/hesaplama-merkezi/fob-cif/", "Dış ticaret ve lojistik"], ["İthalat maliyet tahmini", "/hesaplama-merkezi/ithalat-maliyeti/", "Dış ticaret ve lojistik"], ["Kur dönüşümü", "/hesaplama-merkezi/kur-donusumu/", "Dış ticaret ve lojistik"], ["Şirketimin gerçek vergi yükü", "/hesaplama-merkezi/gercek-vergi-yuku/", "Vergi ve muhasebe"], ["Kâr dağıtımı ve temettü vergisi", "/hesaplama-merkezi/kar-dagitimi/", "Vergi ve muhasebe"], ["Kurumlar vergisi hesaplama", "/hesaplama-merkezi/kurumlar-vergisi/", "Vergi ve muhasebe"], ["Hizmet ihracatı kazanç indirimi", "/hesaplama-merkezi/hizmet-ihracati-kazanc-indirimi/", "Vergi ve muhasebe"], ["Finansman gider kısıtlaması", "/hesaplama-merkezi/finansman-gider-kisitlamasi/", "Vergi ve muhasebe"], ["Örtülü sermaye", "/hesaplama-merkezi/ortulu-sermaye/", "Vergi ve muhasebe"], ["Serbest meslek makbuzu", "/hesaplama-merkezi/serbest-meslek-makbuzu/", "Vergi ve muhasebe"], ["KDV dahil / hariç", "/pratik-bilgiler/#h-kdv", "Vergi ve muhasebe"], ["KDV tevkifatı", "/hesaplama-merkezi/kdv-tevkifati/", "Vergi ve muhasebe"], ["Gelir vergisi", "/pratik-bilgiler/#h-gv", "Vergi ve muhasebe"], ["Gecikme zammı, gecikme faizi ve pişmanlık zammı", "/hesaplama-merkezi/gecikme-zammi-faizi/", "Vergi ve muhasebe"], ["Damga vergisi", "/pratik-bilgiler/#h-dv", "Vergi ve muhasebe"], ["Yeniden değerleme (298/Ç)", "/hesaplama-merkezi/yeniden-degerleme/", "Vergi ve muhasebe"], ["Vergi borcu taksitlendirme (72 ay)", "/hesaplama-merkezi/vergi-borcu-taksitlendirme/", "Vergi ve muhasebe"], ["Kira geliri vergisi", "/hesaplama-merkezi/kira-geliri-vergisi/", "Vergi ve muhasebe"], ["Değer artış kazancı (gayrimenkul)", "/hesaplama-merkezi/deger-artis-kazanci/", "Vergi ve muhasebe"], ["İşletme sermayesi ihtiyacı", "/hesaplama-merkezi/isletme-sermayesi-ihtiyaci/", "Finans ve yatırım"], ["Mevduat net getirisi", "/hesaplama-merkezi/mevduat-net-getiri/", "Finans ve yatırım"], ["Reel faiz", "/hesaplama-merkezi/reel-faiz/", "Finans ve yatırım"], ["Yatırım geri dönüş süresi, NBD ve İVO", "/hesaplama-merkezi/yatirim-geri-donus-suresi/", "Finans ve yatırım"], ["Bugünkü ve gelecekteki değer", "/hesaplama-merkezi/bugunku-gelecekteki-deger/", "Finans ve yatırım"], ["Kur farkı hesaplama", "/hesaplama-merkezi/kur-farki-hesaplama/", "Finans ve yatırım"], ["Kredi erken kapama", "/hesaplama-merkezi/kredi-erken-kapama/", "Finans ve yatırım"], ["Leasing mi kredi mi?", "/hesaplama-merkezi/leasing-kredi-karsilastirma/", "Finans ve yatırım"], ["Faktoring maliyeti", "/hesaplama-merkezi/faktoring-maliyeti/", "Finans ve yatırım"], ["Çek ve senet iskontosu, yıl sonu reeskont", "/hesaplama-merkezi/cek-senet-iskonto/", "Finans ve yatırım"], ["Başa baş noktası", "/hesaplama-merkezi/basa-bas-noktasi/", "Finans ve yatırım"], ["Şirket finansal sağlık testi", "/hesaplama-merkezi/finansal-saglik-testi/", "Finans ve yatırım"], ["Şirketim ne kadar eder?", "/hesaplama-merkezi/sirketim-ne-kadar-eder/", "Finans ve yatırım"], ["Nakit akış projeksiyonu (12 ay)", "/hesaplama-merkezi/nakit-akis-projeksiyonu/", "Finans ve yatırım"], ["Finansal oran analizi", "/hesaplama-merkezi/finansal-oran-analizi/", "Finans ve yatırım"], ["Şirkete araç almak mı, kiralamak mı?", "/hesaplama-merkezi/arac-al-kirala/", "Finans ve yatırım"], ["Şirket değerleme", "/hesaplama-merkezi/sirket-degerleme/", "Finans ve yatırım"], ["Kredi hesaplama", "/hesaplama-merkezi/kredi-hesaplama/", "Finans ve yatırım"], ["Kâr marjı / kâr oranı", "/hesaplama-merkezi/kar-marji/", "Finans ve yatırım"], ["Huzur hakkı", "/hesaplama-merkezi/huzur-hakki/", "Personel ve SGK"], ["Brüt / net maaş", "/pratik-bilgiler/#h-maas", "Personel ve SGK"], ["Kıdem ve ihbar tazminatı", "/pratik-bilgiler/#h-kidem", "Personel ve SGK"], ["Yıllık izin hakkı", "/hesaplama-merkezi/yillik-izin/", "Personel ve SGK"], ["İşsizlik maaşı", "/hesaplama-merkezi/issizlik-maasi/", "Personel ve SGK"], ["Şirketimden nasıl para çekmeliyim?", "/hesaplama-merkezi/sirketten-para-cekme/", "Şirket yönetimi"], ["Türkiye'de iş kurmanın maliyeti", "/hesaplama-merkezi/turkiyede-is-kurma-maliyeti/", "Şirket yönetimi"], ["Şahıs şirketi mi, limited mi?", "/hesaplama-merkezi/sahis-limited-karsilastirma/", "Şirket yönetimi"], ["Yurt dışı proje teklif maliyeti", "/hesaplama-merkezi/yurt-disi-proje-teklifi/", "Şirket yönetimi"], ["Uluslararası proje kârlılığı", "/hesaplama-merkezi/uluslararasi-proje-karliligi/", "Şirket yönetimi"], ["Şirket kuruluşu bilgileri", "/pratik-bilgiler/#kurulus-listesi", "Şirket yönetimi"], ["Şirket işlemleri rehberi", "/sirket-islemleri-rehberi/", "Şirket yönetimi"], ["Çifte vergilendirme anlaşmaları", "/hesaplama-merkezi/cifte-vergilendirme-anlasmalari/", "Uluslararası vergilendirme"], ["Yurt dışı ödemelerde stopaj ve gross-up", "/hesaplama-merkezi/yurt-disi-odeme-stopaj/", "Uluslararası vergilendirme"], ["Binek araç gider kısıtlaması", "/hesaplama-merkezi/binek-arac-gider-kisitlamasi/", "Gayrimenkul ve araç"], ["Tapu harcı", "/hesaplama-merkezi/tapu-harci/", "Gayrimenkul ve araç"], ["Kira stopajı ve brüt–net kira", "/hesaplama-merkezi/kira-stopaj/", "Gayrimenkul ve araç"], ["Amortisman hesaplama", "/hesaplama-merkezi/amortisman/", "Gayrimenkul ve araç"], ["Pişmanlık dilekçesi", "/pratik-bilgiler/#pismanlik", "Belge ve dilekçeler"], ["Uzlaşma talebi", "/pratik-bilgiler/#uzlasma", "Belge ve dilekçeler"], ["Oranlar ve tutarlar 2026", "/pratik-bilgiler/#oranlar", "Pratik bilgiler"], ["Vergi takvimi", "/pratik-bilgiler/#takvim", "Pratik bilgiler"], ["Sık sorulan sorular", "/pratik-bilgiler/#sss", "Pratik bilgiler"], ["Kâr kaybı nasıl hesaplanır? HMK m. 293 kapsamında mali uzman görüşü", "/mali-incelemeler/kar-kaybi-hmk-293/", "Mali Mütalaa · HMK 293", "Mali İncelemeler Mali Mütalaa HMK m. 293 Kâr Kaybı ve Zarar Hesaplamaları Mali Uzman Görüşü (HMK 293)"], ["Bilirkişi raporundaki mali hesap nasıl denetlenir?", "/mali-incelemeler/bilirkisi-raporunda-mali-hesap-denetimi/", "Mali Mütalaa · HMK 293", "Mali İncelemeler Mali Mütalaa HMK m. 293 Bilirkişi raporlarının mali incelemesi Mali Uzman Görüşü (HMK 293) bilirkişi raporu mali hesap denetimi kontrolü tahsilat bakiye alacak fatura banka ekstresi iade"]];           // [başlık, adres, kategori] — kaynak/hesap/index.html'den derlemede üretilir
  var IKON = {"k-dis-ticaret": "dis", "k-vergi": "vergi", "k-finans": "finans", "k-personel": "personel", "k-sirket": "sirket", "k-uluslararasi": "ulus", "k-gayrimenkul": "gayri", "k-belge": "belge", "k-pratik": "pratik"};                 // kategori kimliği → ikon anahtarı
  function norm(s) { return (s || '').toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i'); }
  // ikon dosyası bu betikle aynı klasörde (önizleme kopyasında da doğru adres)
  var IKB = ((document.currentScript && document.currentScript.src) || '/tasarim/sns-signature.js').replace(/sns-signature\.js.*$/, 'ikonlar.svg');
  var IKG = {"dis": 96, "vergi": 96, "finans": 92, "personel": 72, "sirket": 98, "ulus": 74, "gayri": 100, "belge": 76, "pratik": 102};                // ikon anahtarı → genişlik (60 birim yükseklik)
  function ikon(k) { return '<svg class="ss-ik r5-ik" viewBox="0 0 ' + IKG[k] + ' 60" style="--g:' + IKG[k] / 60 + '" aria-hidden="true" focusable="false"><use href="' + IKB + '#r5-' + k + '"/></svg>'; }

  // ---------- 1) Finansal Dizin ----------
  function dizin() {
    // bulunulan bölüm: menüdeki ilk adresi ya da alt bağlantıları bu sayfaya giden başlık işaretlenir (yalnız görünüm)
    var yer = location.pathname, oge = [].slice.call(document.querySelectorAll('header .mm-item')), secili = null;
    function yol(a) { return (a.getAttribute('href') || '').split('#')[0]; }
    if (yer !== '/') {
      oge.forEach(function (o) { var a = o.querySelector('.mm-giris > a'); if (!secili && a && yol(a).length > 1 && yer.indexOf(yol(a)) === 0) secili = o; });
      oge.forEach(function (o) { if (!secili && [].some.call(o.querySelectorAll('.mm-panel a'), function (a) { return yol(a) === yer; })) secili = o; });
      if (!secili && yer.indexOf('/yazilar/') === 0) secili = oge.filter(function (o) { return o.querySelector('a[href^="/yazilar/"]'); })[0];
    }
    oge.forEach(function (o) { o.classList.toggle('r5-burada', o === secili); });
    document.querySelectorAll('.mm-item.mm-vurgu').forEach(function (o) {
      if (o.dataset.ss) return; o.dataset.ss = '1';
      o.querySelectorAll('.mm-kart').forEach(function (a) {
        var m = /#(k-[a-z-]+)/.exec(a.getAttribute('href') || ''); var k = m && IKON[m[1]];
        var s = a.querySelector('svg'); if (k && s) s.outerHTML = ikon(k);
      });
      var g = o.querySelector('.mm-giris'); if (!g || !ARACLAR.length) return;
      var kut = aramaKutusu(); var p = g.querySelector('p'); if (p) p.after(kut); else g.prepend(kut);
    });
  }
  // Gerçek araç araması (menü ve ana sayfa Finansal Dizin bölümü aynı bileşeni kullanır)
  function aramaKutusu(kut) {
    kut = kut || document.createElement('div');
    var id = 'ss-ara-' + Math.random().toString(36).slice(2, 7);
    kut.className = 'ss-ara'; kut.setAttribute('role', 'search');
    kut.innerHTML = '<label for="' + id + '">Araç ara</label><input id="' + id + '" type="search" autocomplete="off" placeholder="Örn. ithalat, kıdem, KDV" aria-describedby="' + id + '-d" aria-controls="' + id + '-s">' +
      '<ul class="ss-ara-s" id="' + id + '-s"></ul><p class="ss-ara-d" id="' + id + '-d" aria-live="polite"></p>';
    var gir = kut.querySelector('input'), ul = kut.querySelector('ul'), d = kut.querySelector('.ss-ara-d');
    gir.addEventListener('input', function () {
      var q = norm(gir.value).trim(); ul.innerHTML = ''; if (!q) { d.textContent = ''; return; }
      var t = q.split(/\s+/), bul = ARACLAR.filter(function (x) { var h = norm(x[0] + ' ' + x[2] + ' ' + (x[3] || '')); return t.every(function (z) { return h.indexOf(z) >= 0; }); });
      bul.slice(0, 8).forEach(function (x) { var li = document.createElement('li'); li.innerHTML = '<a href="' + x[1] + '"></a>'; li.firstChild.textContent = x[0]; var sm = document.createElement('small'); sm.textContent = x[2]; li.firstChild.appendChild(sm); ul.appendChild(li); });
      d.textContent = bul.length ? (bul.length + ' sonuç' + (bul.length > 8 ? ', ilk 8 gösteriliyor' : '')) : 'Sonuç yok. Tüm araçlar için “Tümüne git”.';
    });
    gir.addEventListener('keydown', function (e) { if (e.key === 'Enter') { var a = ul.querySelector('a'); if (a) { e.preventDefault(); location.href = a.href; } } });
    return kut;
  }
  function anaArama() { document.querySelectorAll('[data-ss-ara]').forEach(function (k) { if (!k.dataset.ss && ARACLAR.length) { k.dataset.ss = '1'; aramaKutusu(k); } }); }

  // Fare menüden çıkınca açık arama kutusu kapanmasın: odak paneldeyken mouseleave yakalanır
  document.addEventListener('mouseleave', function (e) {
    var o = e.target; if (!(o instanceof Element) || !o.classList.contains('mm-item')) return;
    var f = document.activeElement; if (f && f.closest && f.closest('.ss-ara') && o.contains(f)) e.stopImmediatePropagation();
  }, true);

  // ---------- 2) SNS Atlas ----------
  function atlasYukle(f, sonra) {
    var h = f.querySelector('[data-atlas]'); if (!h || h.firstChild) { sonra(); return; }
    var al = function () { fetch(h.getAttribute('data-atlas')).then(function (r) { return r.ok ? r.text() : ''; }).then(function (t) {
      if (t.indexOf('<svg') === 0) h.innerHTML = t; sonra(); }).catch(function () {}); };
    if ('IntersectionObserver' in window) { var io = new IntersectionObserver(function (x) { if (x[0].isIntersecting) { io.disconnect(); al(); } }, { rootMargin: '600px 0px' }); io.observe(h); } else al();
  }
  function atlas() {
    document.querySelectorAll('.ss-atlas').forEach(function (f) { atlasYukle(f, function () { atlasBagla(f); }); });
  }
  function atlasBagla(f) {
    [f].forEach(function (f) {
      f.querySelectorAll('[data-k]').forEach(function (el) {
        if (el.tagName === 'path') return;
        var k = el.getAttribute('data-k');
        function on() { f.setAttribute('data-on', k); } function off() { f.removeAttribute('data-on'); }
        el.addEventListener('mouseenter', on); el.addEventListener('mouseleave', off);
        el.addEventListener('focus', on); el.addEventListener('blur', off);
      });
    });
  }

  // ---------- 3) İçindekiler ----------
  function icindekiler() {
    var n = document.querySelector('.ss-icindekiler'); if (!n || !('IntersectionObserver' in window)) return;
    var L = {}; n.querySelectorAll('a').forEach(function (a) { L[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (x) {
      x.forEach(function (e) { if (e.isIntersecting && L[e.target.id]) { n.querySelectorAll('[aria-current]').forEach(function (a) { a.removeAttribute('aria-current'); }); L[e.target.id].setAttribute('aria-current', 'true'); } });
    }, { rootMargin: '0px 0px -70% 0px' });
    Object.keys(L).forEach(function (id) { var h = document.getElementById(id); if (h) io.observe(h); });
  }

  // ---------- 4) Yatay kayan sonuç tabloları klavyeyle odaklanabilsin ----------
  function tablolar() {
    if (!('ResizeObserver' in window)) return;
    document.querySelectorAll('.hm-tablo-kap').forEach(function (k) {
      function bak() { if (k.scrollWidth > k.clientWidth) k.setAttribute('tabindex', '0'); else k.removeAttribute('tabindex'); }
      var ro = new ResizeObserver(bak); ro.observe(k); if (k.firstElementChild) ro.observe(k.firstElementChild);
    });
  }

  // ---------- 5) İletişim haritası (SNS-3568-R04): harita yalnızca "Haritayı görüntüle" düğmesiyle yüklenir.
  //   Sayfa açılışında, kaydırmada, odakta veya üzerine gelince Google'a hiçbir istek yapılmaz. Etkinleştirildikten sonra
  //   bağlantı kurulamazsa çerçeve gizlenir; adres ve "Google Haritalar'da aç" bağlantısı kullanılabilir kalır.
  function harita() {
    document.querySelectorAll('.harita-yer').forEach(function (y) {
      var b = y.querySelector('.harita-ac'); if (!b) return;
      y.hidden = false; // JavaScript kapalıysa düğme ve açıklama görünmez; adres ve harici bağlantı kalır (SNS-3568-R05-09)
      b.addEventListener('click', function () {
        var k = y.parentNode, f = document.createElement('iframe');
        f.src = y.getAttribute('data-harita-src'); f.title = y.getAttribute('data-harita-baslik') || 'Harita';
        f.setAttribute('referrerpolicy', 'strict-origin'); f.setAttribute('allowfullscreen', '');
        k.classList.add('r5-acik'); y.replaceWith(f); f.setAttribute('tabindex', '0'); f.focus();
        function hata() { k.classList.add('r5-hy'); var a = k.querySelector('.r5-harita-y a'); if (a && document.activeElement === f) a.focus(); }
        if (navigator.onLine === false) { hata(); return; }
        fetch(f.src, { mode: 'no-cors', credentials: 'omit', referrerPolicy: 'no-referrer' }).then(function () {}, hata);
      });
    });
  }

  function hazir() { dizin(); anaArama(); atlas(); icindekiler(); tablolar(); harita(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', hazir); else hazir();
  // menü betiği mega menüyü sayfa sonunda kurar; ertelenmiş (defer) bu betik ondan sonra çalışır. Yine de geç kurulursa:
  setTimeout(dizin, 0);
})();
