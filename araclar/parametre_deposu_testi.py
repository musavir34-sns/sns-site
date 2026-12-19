#!/usr/bin/env python3
"""Parametre deposu prototipi testi (SNS-MASTER-R09 madde 2).

1. Şema ve durum kuralları
2. Dönemler sıralı ve çakışmasız
3. Tahmin yasağı: 2027 ve sonrası 'yururlukte' kayıt yalnız resmî dayanakla (RG) olabilir;
   'ilan_edilmedi' kaydında değer boş
4. Kodlar 2027 envanterinde (CSV) var
5. Eşlik: depodaki 2025/2026 değerleri canlı araç kaynaklarındaki sabitlerle birebir
6. Sorgu davranışı: önceki yıla düşmeme, ilan edilmemiş yıl, süresiz kayıt, dönem sınırları
7. Python = JS (node) aynı sorgularda aynı sonuç; tarife hesabı elle doğrulanmış örneklerle
R10 eklemeleri:
8. P-16 her oran değişikliği için önceki gün / değişiklik günü / sonraki gün (Python ve JS)
9. Takvimde olmayan tarihlerin reddi; Arapça ve Farsça rakamlar iki motorda aynı sonuç
10. Negatif, sayı olmayan, sonsuz matrahın reddi (sessiz 0 yok) — iki motorda
11. Teyit durumu: her kayıtta resmi / teyit_bekliyor; resmi kayıtta numaralı dayanak
Çıkış kodu: hata yoksa 0.
"""
import csv, io, json, os, re, subprocess, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "araclar"))
import parametre_deposu as PD  # noqa: E402

hata = []
sayac = {"kontrol": 0}


def ok(kosul, mesaj):
    sayac["kontrol"] += 1
    if not kosul:
        hata.append(mesaj)


def arac(ad):
    return open(os.path.join(KOK, "kaynak", "hesap", ad + ".html"), encoding="utf-8").read()


def js_dizi(metin):
    """JS dizi/nesne sabitini Python'a çevir (Infinity -> None, tek tırnak -> çift)."""
    m = metin.replace("Infinity", "null").replace("'", '"')
    m = re.sub(r"([{,])\s*(\w+)\s*:", r'\1"\2":', m)
    return json.loads(m)


def sabit(kaynak, desen):
    m = re.search(desen, kaynak, re.S)
    return m.group(1) if m else None


def main():
    depo = PD.yukle()
    P = depo["parametreler"]

    # 1–3
    for kod, p in P.items():
        ok(all(x in p for x in ("ad", "birim", "kayitlar")), "%s: ad/birim/kayitlar eksik" % kod)
        onceki_bitis = None
        for k in p["kayitlar"]:
            ok(k["durum"] in ("yururlukte", "ilan_edilmedi"), "%s: geçersiz durum %r" % (kod, k["durum"]))
            ok(re.fullmatch(r"\d{4}-\d{2}-\d{2}", k["gecerlilik_baslangic"] or "") is not None, "%s: başlangıç biçimi" % kod)
            bit = k["gecerlilik_bitis"]
            ok(bit is None or (re.fullmatch(r"\d{4}-\d{2}-\d{2}", bit) and bit >= k["gecerlilik_baslangic"]), "%s: bitiş biçimi/sırası" % kod)
            if onceki_bitis is not None or k is not p["kayitlar"][0]:
                ok(onceki_bitis is not None and k["gecerlilik_baslangic"] > onceki_bitis,
                   "%s: dönem çakışması veya süresiz kayıttan sonra kayıt (%s)" % (kod, k["gecerlilik_baslangic"]))
            onceki_bitis = bit
            if k["durum"] == "yururlukte":
                ok(k.get("deger") is not None and k.get("dayanak"), "%s %s: değer/dayanak boş" % (kod, k["gecerlilik_baslangic"]))
                ok(k.get("kaynak_teyidi") in ("resmi", "teyit_bekliyor"), "%s %s: kaynak_teyidi" % (kod, k["gecerlilik_baslangic"]))
                if k.get("kaynak_teyidi") == "resmi":
                    ok(re.search(r"\bRG\b|sayılı|Sıra No", k["dayanak"]) is not None, "%s %s: resmi kayıtta numaralı dayanak yok" % (kod, k["gecerlilik_baslangic"]))
                if k["gecerlilik_baslangic"] >= "2027-01-01":
                    ok(k.get("kaynak_teyidi") == "resmi" and re.search(r"\bRG\b", k["dayanak"]),
                       "%s: 2027+ değer resmî dayanaksız (tahmin yasağı)" % kod)
            else:
                ok(k.get("deger") is None, "%s %s: ilan_edilmedi kaydında değer dolu (tahmin yasağı)" % (kod, k["gecerlilik_baslangic"]))

    # 4
    env = list(csv.reader(io.StringIO(open(os.path.join(KOK, "_belgeler", "mevzuat-2027-parametre-envanteri.csv"),
                                         encoding="utf-8-sig").read()), delimiter=";"))
    env_kod = {r[0] for r in env[1:]}
    for kod in P:
        ok(re.sub(r"[a-z]+$", "", kod) in env_kod, "%s: envanterde yok" % kod)

    # 5. Eşlik (canlı araç kaynakları)
    da = arac("deger-artis")
    tr = js_dizi(sabit(da, r"TR=(\{2025:.*?\]\]\})"))
    ok(tr["2025"] == PD.al(depo, "P-01", 2025)["deger"], "P-01 2025 ≠ deger-artis TR[2025]")
    ok(tr["2026"] == PD.al(depo, "P-01", 2026)["deger"], "P-01 2026 ≠ deger-artis TR[2026]")
    ist = js_dizi(sabit(da, r"IST=(\{[^}]*\})"))
    ok(ist == {"2025": PD.al(depo, "P-08", 2025)["deger"], "2026": PD.al(depo, "P-08", 2026)["deger"]}, "P-08 ≠ deger-artis IST")
    for a, d in (("kar-dagitimi", r"[,\s]D=(\[\[.*?\]\])"), ("kira-geliri", r"[,\s]D=(\[\[.*?\]\])"),
                 ("hizmet-ihracati", r"TAR=(\[\[.*?\]\])"), ("para-cekme", r"DD=(\[\[.*?\]\])"),
                 ("sahis-limited", r"DD=(\[\[.*?\]\])")):
        ok(js_dizi(sabit(arac(a), d)) == PD.al(depo, "P-01", 2026)["deger"], "P-01 2026 ≠ %s" % a)
    for a, d in (("huzur-hakki", r"[,\s]D=(\[\[.*?\]\])"), ("para-cekme", r"DU=(\[\[.*?\]\])"),
                 ("sahis-limited", r"DU=(\[\[.*?\]\])")):
        ok(js_dizi(sabit(arac(a), d)) == PD.al(depo, "P-02", 2026)["deger"], "P-02 2026 ≠ %s" % a)
    for a in ("huzur-hakki", "issizlik-maasi", "para-cekme", "sahis-limited"):
        ok(int(sabit(arac(a), r"ASG=(\d+)")) == PD.al(depo, "P-03", 2026)["deger"], "P-03 ≠ %s ASG" % a)
        ok(float(sabit(arac(a), r"DV=([\d.]+)")) == PD.al(depo, "P-25", 2026)["deger"], "P-25 ≠ %s DV" % a)
    ok(int(sabit(arac("huzur-hakki"), r"TAVAN=(\d+)")) == PD.al(depo, "P-04", 2026)["deger"], "P-04 ≠ huzur-hakki")
    ok(int(sabit(arac("issizlik-maasi"), r"PEK=(\d+)")) == PD.al(depo, "P-04", 2026)["deger"], "P-04 ≠ issizlik-maasi")
    ok(int(sabit(arac("para-cekme"), r"TAV=(\d+)\*12")) == PD.al(depo, "P-04", 2026)["deger"], "P-04 ≠ para-cekme")
    ak = arac("arac-al-kirala")
    b7 = PD.al(depo, "P-07", 2026)["deger"]
    ok(int(sabit(ak, r"KIRA=(\d+)")) == b7["kira_aylik"] and int(sabit(ak, r"OKG=(\d+)")) == b7["otv_kdv_gider"]
       and int(sabit(ak, r"AL1=(\d+)")) == b7["amortisman_otv_kdv_haric"] and int(sabit(ak, r"AL2=(\d+)")) == b7["amortisman_otv_kdv_dahil"]
       and float(sabit(ak, r"KS=([\d.]+)")) == b7["gider_orani"], "P-07 ≠ arac-al-kirala")
    ok(js_dizi(sabit(arac("amortisman"), r"SIN=(\{[^}]*\})")) == {"gider": b7["amortisman_otv_kdv_haric"], "maliyet": b7["amortisman_otv_kdv_dahil"]},
       "P-07 ≠ amortisman SIN")
    for a in ("kar-dagitimi", "kira-geliri", "para-cekme", "sahis-limited"):
        ok(int(sabit(arac(a), r"BS=(\d+)")) == PD.al(depo, "P-10", 2026)["deger"], "P-10 ≠ %s BS" % a)
    kg = arac("kira-geliri")
    ok(int(sabit(kg, r"IST=(\d+)")) == PD.al(depo, "P-11", 2026)["deger"], "P-11 ≠ kira-geliri")
    ok(int(sabit(kg, r"BS0=(\d+)")) == PD.al(depo, "P-12", 2026)["deger"], "P-12 ≠ kira-geliri")
    ok(int(sabit(arac("kdv-tevkifat"), r'id="t-sinir"[^>]*value="([\d.]+)"').replace(".", "")) == PD.al(depo, "P-14", 2026)["deger"], "P-14 ≠ kdv-tevkifat")
    ok(float(sabit(arac("yeniden-degerleme"), r'id="r-oran"[^>]*value="([\d,]+)"').replace(",", ".")) / 100 == PD.al(depo, "P-15", 2026)["deger"], "P-15 ≠ yeniden-degerleme")
    r = js_dizi(sabit(arac("gecikme-zammi"), r"var R=(\[.*?\]\]);"))
    depo_r = [[k["gecerlilik_baslangic"], k["deger"]] for k in P["P-16"]["kayitlar"]]
    # R10: canlı araçta 2018–2019'daki üç dönem eksik (düzeltme ayrı dalda). Fark tam olarak bu üç kayıt olmalı
    # ya da (araç düzeltildiğinde) hiç olmamalı.
    BILINEN_EKSIK = [["2018-09-05", 2.0], ["2019-07-01", 2.5], ["2019-10-02", 2.0]]
    fark = [x for x in depo_r if x not in r]
    fazla = [x for x in r if x not in depo_r]
    ok(not fazla, "gecikme-zammi aracında depoda olmayan oran: %r" % fazla)
    ok(fark in (BILINEN_EKSIK, []), "P-16 ile araç farkı beklenmedik: %r" % fark)
    sayac["p16_arac_eksik"] = len(fark)

    # 6. Sorgu davranışı
    beklenen = [
        ("P-03", "2026-06-15", "yururlukte", 33030),
        ("P-03", "2026-12-31", "yururlukte", 33030),
        ("P-03", "2027-01-01", "ilan_edilmedi", None),
        ("P-03", 2027, "ilan_edilmedi", None),
        ("P-02", 2025, "kayit_yok", None),          # önceki/sonraki yıla düşmez
        ("P-01", 2028, "kayit_yok", None),
        ("P-08", 2027, "ilan_edilmedi", None),
        ("P-15", 2026, "yururlukte", 0.2783),
        ("P-16", "2026-11-26", "yururlukte", 3.7),
        ("P-16", "2026-11-27", "yururlukte", 3.2),
        ("P-16", "2030-01-01", "yururlukte", 3.2),  # süresiz
        ("P-16", "2010-10-18", "kayit_yok", None),
        ("P-20u", "2026-12-31", "yururlukte", 0.24),
        ("P-20u", "2027-01-01", "yururlukte", 0.125),
        ("P-99", 2026, "kayit_yok", None),
    ]
    for kod, t, durum, deger in beklenen:
        s = PD.al(depo, kod, t)
        ok(s["durum"] == durum and s["deger"] == deger, "Sorgu %s %s: %s/%s beklenen %s/%s" % (kod, t, s["durum"], s["deger"], durum, deger))
    try:
        PD.al(depo, "P-03", "31.12.2026")
        ok(False, "Geçersiz tarih biçimi reddedilmedi")
    except ValueError:
        ok(True, "")

    # 7. Python = JS
    sorgular = [[k, t] for k in list(P) + ["P-99"] for t in
                ["2010-10-19", "2019-12-30", "2025-01-01", "2025-12-31", "2026-01-01", "2026-11-27", "2026-12-31", "2027-01-01", "2027-06-30", "2028"]]
    js = ("const D=require(%r),A=require(%r);const Q=%s;"
          "process.stdout.write(JSON.stringify(Q.map(q=>{const r=A.al(D,q[0],q[1]);return [r.durum,r.deger]})))") % (
        os.path.join(KOK, "kaynak", "parametreler", "vergi-parametreleri.json"),
        os.path.join(KOK, "araclar", "parametre_deposu.js"), json.dumps(sorgular))
    cikti = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)
    py = [[PD.al(depo, k, t)["durum"], PD.al(depo, k, t)["deger"]] for k, t in sorgular]
    esit = sum(1 for a, b in zip(py, cikti) if a == b)
    ok(esit == len(sorgular), "Python/JS eşliği %d/%d" % (esit, len(sorgular)))
    t26 = PD.al(depo, "P-01", 2026)["deger"]
    elle = {190000: 28500, 400000: 70500, 1000000: 232500, 5300000: 1737500, 6300000: 2137500}
    for m, v in elle.items():
        ok(abs(PD.tarife_vergi(t26, m) - v) < 1e-6, "Tarife %d: %s ≠ %s" % (m, PD.tarife_vergi(t26, m), v))
    js2 = "const A=require(%r);process.stdout.write(JSON.stringify(%s.map(m=>A.tarifeVergi(%s,m))))" % (
        os.path.join(KOK, "araclar", "parametre_deposu.js"), json.dumps(list(elle)), json.dumps(t26))
    ok(json.loads(subprocess.run(["node", "-e", js2], capture_output=True, text=True, check=True).stdout) == list(elle.values()),
       "Tarife JS ≠ elle hesap")

    # 8. P-16 sınır günleri
    import datetime as _dt
    p16 = P["P-16"]["kayitlar"]
    sinir = []
    for i in range(1, len(p16)):
        g = _dt.date.fromisoformat(p16[i]["gecerlilik_baslangic"])
        for gun, bek in ((g - _dt.timedelta(days=1), p16[i - 1]["deger"]), (g, p16[i]["deger"]), (g + _dt.timedelta(days=1), p16[i]["deger"])):
            sinir.append([gun.isoformat(), bek])
            s_ = PD.al(depo, "P-16", gun.isoformat())
            ok(s_["durum"] == "yururlukte" and s_["deger"] == bek, "P-16 sınır %s: %s beklenen %s" % (gun, s_["deger"], bek))
    js3 = ("const D=require(%r),A=require(%r);process.stdout.write(JSON.stringify(%s.map(q=>A.al(D,'P-16',q[0]).deger)))") % (
        os.path.join(KOK, "kaynak", "parametreler", "vergi-parametreleri.json"), os.path.join(KOK, "araclar", "parametre_deposu.js"), json.dumps(sinir))
    js_sinir = json.loads(subprocess.run(["node", "-e", js3], capture_output=True, text=True, check=True).stdout)
    ok(js_sinir == [b for _, b in sinir], "P-16 sınır günleri JS ≠ beklenen")
    sayac["sinir"] = len(sinir)

    # 9–10. Geçersiz girdiler: iki motor da reddetmeli; Arapça/Farsça rakamlar aynı sonuç
    gecersiz_tarih = ["2026-02-30", "2026-02-29", "2025-13-01", "2026-00-10", "2026-04-31", "0000-01-01", "2026-2-3",
                      "31.12.2026", "", "abcd", "٢٠٢٦-٠٢-٣٠", "۲۰۲۶-۰۴-۳۱", "2026-11-27T00:00"]
    gecerli_tarih = [["2024-02-29", "P-16", None], ["٢٠٢٦-١١-٢٧", "P-16", 3.2], ["۲۰۲۶-۱۱-۲۶", "P-16", 3.7],
                     ["٢٠٢٧", "P-03", None], ["۲۰۲۶", "P-03", 33030], [" 2026-06-15 ", "P-03", 33030]]
    py_red = []
    for t in gecersiz_tarih + [None, 2026.5, True]:
        try:
            PD.al(depo, "P-03", t); py_red.append(False)
        except ValueError:
            py_red.append(True)
    ok(all(py_red), "Python geçersiz tarihi kabul etti: %r" % [t for t, r_ in zip(gecersiz_tarih + [None, 2026.5, True], py_red) if not r_])
    py_gec = [PD.al(depo, k, t)["deger"] for t, k, _ in gecerli_tarih]
    beklenen_gec = [PD.al(depo, "P-16", "2024-02-29")["deger"], 3.2, 3.7, None, 33030, 33030]
    ok(py_gec == beklenen_gec, "Python geçerli/rakam tarihleri: %r" % py_gec)
    matrah_red = [-1, -0.01, float("nan"), float("inf"), "1000", None, True]
    py_m = []
    for m in matrah_red:
        try:
            PD.tarife_vergi(t26, m); py_m.append(False)
        except ValueError:
            py_m.append(True)
    ok(all(py_m), "Python geçersiz matrahı kabul etti")
    ok(PD.tarife_vergi(t26, 0) == 0, "Sıfır matrah 0 vermeli")
    js4 = """const D=require(%r),A=require(%r);
const red=(f)=>{try{f();return false}catch(e){return true}};
const T=%s.concat([null,2026.5,true]);
const M=[-1,-0.01,NaN,Infinity,'1000',null,true];
process.stdout.write(JSON.stringify({tr:T.map(t=>red(()=>A.al(D,'P-03',t))),
 gec:%s.map(q=>A.al(D,q[1],q[0]).deger), mr:M.map(m=>red(()=>A.tarifeVergi(%s,m))), sifir:A.tarifeVergi(%s,0)}))""" % (
        os.path.join(KOK, "kaynak", "parametreler", "vergi-parametreleri.json"), os.path.join(KOK, "araclar", "parametre_deposu.js"),
        json.dumps(gecersiz_tarih, ensure_ascii=False), json.dumps(gecerli_tarih, ensure_ascii=False), json.dumps(t26), json.dumps(t26))
    j = json.loads(subprocess.run(["node", "-e", js4], capture_output=True, text=True, check=True).stdout)
    ok(all(j["tr"]), "JS geçersiz tarihi kabul etti: %r" % [t for t, r_ in zip(gecersiz_tarih + [None, 2026.5, True], j["tr"]) if not r_])
    ok(j["gec"] == py_gec, "JS ≠ Python (geçerli/rakam tarihleri): %r / %r" % (j["gec"], py_gec))
    ok(all(j["mr"]) and j["sifir"] == 0, "JS geçersiz matrahı kabul etti veya sıfırda hata")
    sayac["gecersiz"] = len(gecersiz_tarih) + 3 + len(matrah_red)

    # 11. Teyit durumu özeti
    tey = {}
    for kod, p in P.items():
        for k in p["kayitlar"]:
            if k["durum"] == "yururlukte":
                tey.setdefault(k["kaynak_teyidi"], []).append("%s@%s" % (kod, k["gecerlilik_baslangic"][:4]))
    ok(PD.al(depo, "P-16", "2026-12-01")["teyit"] == "resmi" and PD.al(depo, "P-03", 2026)["teyit"] == "teyit_bekliyor", "teyit alanı sorgu sonucunda yok")

    print("Parametre deposu: %d kod, %d kayıt · %d kontrol · Python/JS eşliği %d/%d · P-16 sınır günü %d · geçersiz girdi %d" % (
        len(P), sum(len(p["kayitlar"]) for p in P.values()), sayac["kontrol"], esit, len(sorgular), sayac["sinir"], sayac["gecersiz"]))
    print("Teyit: resmi %d · teyit_bekliyor %d" % (len(tey.get("resmi", [])), len(tey.get("teyit_bekliyor", []))))
    print("  teyit_bekliyor: " + ", ".join(tey.get("teyit_bekliyor", [])))
    print("Canlı gecikme-zammi aracında eksik dönem: %d (düzeltme taslak dalda)" % sayac["p16_arac_eksik"])
    for h in hata:
        print("HATA", h)
    print("HATA SAYISI", len(hata))
    return 1 if hata else 0


if __name__ == "__main__":
    sys.exit(main())
