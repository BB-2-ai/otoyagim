# -*- coding: utf-8 -*-
"""
DALGA 12 (2026-12-17) — VW grubu 14 askıda kaydın resmî kılavuz teyidi.

SONUÇ: KAPASİTE DOĞRULAMASI YAPILAMADI — 14 kaydın hiçbiri
dogrulandi=True yapılmadı, GUNCELLEMELER bilinçli olarak BOŞ bırakıldı.

NEDEN (kanıt: _SISTEM/kaynak_pdf/ altına indirilen resmî PDF'ler):
Üretici kılavuzlarında "Engine oil capacity and specification" tablosu
yalnız 2016 ÖNCESI baskılarda var. 2016/2017'den itibaren VW grubu
kullanım kılavuzları yağ KAPASİTESİ yayımlamayı bıraktı; kılavuzlar
yalnızca yağ NORM'unu verip kapasiteyi ve değişimi "specialised
workshop / ŠKODA Service Partner / qualified workshop"a havale ediyor.

İncelenen resmî PDF'ler (hepsi üretici alan adından indirildi):
1) skoda_karoq_07_2018_en.pdf — Škoda resmî CDN
   (ownersmanuals.blob.core.windows.net/ownersmanuals/en/Karoq_NU/07-2018/OwnersManual.pdf;
   skoda-auto.com/apps/manuals arka ucu):
   s.267-269 "Engine oil": yalnız norm (benzinli VW 504 00 / 508 00;
   DPF'li dizel yalnız VW 507 00). Kapasite tablosu YOK.
2) skoda_superb3v_05_2017_en.pdf — aynı resmî CDN (Superb_3V/05-2017):
   s.276-278: benzinli VW 508 00 (ops. 504 00), 1.8/2.0 TSI VW 504 00;
   dizel (1.6/2.0 TDI CR, DPF) yalnız VW 507 00. Kapasite kolonu YOK.
3) skoda_superb3t_05_2012_en.pdf — aynı resmî CDN (Superb_3T/05-2012):
   "Specifications and engine oil capacity" tablosu VAR (eski format) —
   ama bu baskı Superb IV motorlarını (1.5 TSI evo / 2.0 TDI SCR) kapsamaz.
4) seat_arona_11_19_EN.pdf — SEAT resmî
   (seat.com/datamanual-manual/arona/my20_w48/en-uk/ARONA_11_19_EN.pdf):
   "Checking and refilling levels" s.311-314: benzinli VW 504 00/502 00/
   508 00; DPF'li dizel yalnız VW 507 00; "Have the oil changed by a
   specialised workshop." Kapasite tablosu YOK (Technical data >
   Filling capacities yalnız depo + silecek suyu).
5) seat_leon_06_22_EN.pdf — SEAT resmî (datamanual-manual/leon/my23_w25):
   aynı durum: yalnız norm, kapasite YOK.
6) vw_tiguan_in_11_2021_en.pdf — VW resmî idhub
   (volkswagen.co.in/idhub/.../Tiguan-User-Manual.pdf, en_GB 11.2021):
   s.314-319: norm kapağa/stikere havale (VW normu), kapasite tablosu YOK.
   (VW ABD kılavuzları PDF olarak hiç yayımlanmıyor — web tabanlı.)

Norm teyidi (kaynaklı, kapasitesiz): İndirilen resmî kılavuzlar, kayıtlardaki
onay alanlarını DOLAYLI doğruluyor — grup benzinlisi VW 504.00/508.00/502.00,
DPF'li dizel yalnız VW 507.00. Ancak görev tanımı dogrulandi=True'yu
kapasite_litre teyidine bağladığından ve resmî kaynak kapasite vermediğinden
hiçbir kayda dokunulmuyor; uydurma sayı girilmedi (kural gereği null kalır).

Kayıt bazında durum (hepsi AÇIK KALAN):
- vw-tiguan-1.5-tsi-evo, vw-tiguan-2.0-tdi-ea288, vw-tiguan-2.0-tsi:
  VW resmî ücretsiz PDF kılavuzu kapasite yayımlamıyor (bkz. 6; TR/UK
  portalları VIN-kapılı, PDF erişimi yok).
- vw-t-roc-1.5-tsi-evo, vw-t-roc-2.0-tdi: resmî VW alanında doğrudan
  PDF bulunamadı (UK idhub VIN-kapılı); dönemin grup formatında kapasite
  zaten yoktur (bkz. 2).
- vw-caddy-1.5-tsi, vw-caddy-2.0-tdi: Caddy 5 resmî PDF kılavuzu
  (volkswagen-vans/UK idhub) kamuya açık değil; grup formatı aynı (bkz. 2).
- skoda-kamiq-1.0-tsi, skoda-karoq-2.0-tdi, skoda-superb-1.5-tsi,
  skoda-superb-2.0-tdi: resmî Škoda PDF'leri incelendi (1, 2); norm VAR,
  kapasite YOK (2016+ grup formatı).
- seat-arona-1.0-tsi, seat-leon-1.5-tsi-evo, seat-leon-2.0-tdi:
  resmî SEAT PDF'leri incelendi (4, 5); norm VAR, kapasite YOK.

GUNCELLEMELER'e kayıt girilirse (yapı hazır): dogrulandi, kapasite_litre,
viskozite, onay, kaynak alanlarını idempotent olarak günceller; sözlükte
olmayan kayıtlara dokunmaz. Çalıştırmak kullanıcının kararıdır.

Idempotent. Veri dosyası yalnız GUNCELLEMELER boş değilse yazılır.
"""

import json
import sys
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

# Tarih damgası: d["guncelleme"] alanına yazılır
TARIH = "2026-12-17"

# ---------------------------------------------------------------------------
# RESMÎ KAYNAKLAR (indirilen kanıt PDF'leri; _SISTEM/kaynak_pdf/ altında)
# ---------------------------------------------------------------------------
KAYNAKLAR = {
    "skoda_karoq_07_2018": {
        "ad": "ŠKODA KAROQ Owner's Manual (resmî Škoda CDN, en, 07/2018) — "
              "Engine oil: yalnız norm; kapasite servise havale",
        "url": "https://ownersmanuals.blob.core.windows.net/ownersmanuals/en/Karoq_NU/07-2018/OwnersManual.pdf",
    },
    "skoda_superb3v_05_2017": {
        "ad": "ŠKODA SUPERB Owner's Manual (resmî Škoda CDN, en, 05/2017) — "
              "yalnız norm (508.00/504.00, 507.00); kapasite kolonu yok",
        "url": "https://ownersmanuals.blob.core.windows.net/ownersmanuals/en/Superb_3V/05-2017/OwnersManual.pdf",
    },
    "skoda_superb3t_05_2012": {
        "ad": "ŠKODA SUPERB Owner's Manual (resmî Škoda CDN, en, 05/2012) — "
              "Specifications and engine oil capacity tablosu VAR (eski format; "
              "Superb IV motorlarını kapsamaz)",
        "url": "https://ownersmanuals.blob.core.windows.net/ownersmanuals/en/Superb_3T/05-2012/OwnersManual.pdf",
    },
    "seat_arona_11_2019": {
        "ad": "SEAT ARONA Owner's Manual (resmî seat.com datamanual, en-GB 11/2019) — "
              "Engine oil: yalnız norm; kapasite servise havale",
        "url": "https://www.seat.com/datamanual-manual/arona/my20_w48/en-uk/ARONA_11_19_EN.pdf",
    },
    "seat_leon_06_2022": {
        "ad": "SEAT LEON Owner's Manual (resmî seat.com datamanual, en-GB 06/2022) — "
              "Engine oil: yalnız norm; kapasite servise havale",
        "url": "https://www.seat.com/datamanual-manual/leon/my23_w25/en-uk/LEON_06_22_EN.pdf",
    },
    "vw_tiguan_in_11_2021": {
        "ad": "VW TIGUAN Owner's Manual (resmî VW idhub, en-GB 11/2021) — "
              "norm stikere/kapağa havale; kapasite tablosu yok",
        "url": "https://www.volkswagen.co.in/idhub/content/dam/onehub_pkw/importers/in/pdf/Tiguan-User-Manual.pdf",
    },
}

# ---------------------------------------------------------------------------
# AÇIK KALANLAR — kapasitesi resmî ücretsiz kılavuzdan teyit edilemeyenler.
# Kaynak yok -> veri girilmez (kural); bu kayıtlar için betik bir şey yapmaz.
# ---------------------------------------------------------------------------
ACIK_KALANLAR = [
    "vw-tiguan-1.5-tsi-evo",
    "vw-tiguan-2.0-tdi-ea288",
    "vw-tiguan-2.0-tsi",
    "vw-t-roc-1.5-tsi-evo",
    "vw-t-roc-2.0-tdi",
    "vw-caddy-1.5-tsi",
    "vw-caddy-2.0-tdi",
    "skoda-kamiq-1.0-tsi",
    "skoda-karoq-2.0-tdi",
    "skoda-superb-1.5-tsi",
    "skoda-superb-2.0-tdi",
    "seat-arona-1.0-tsi",
    "seat-leon-1.5-tsi-evo",
    "seat-leon-2.0-tdi",
]

# ---------------------------------------------------------------------------
# DOĞRULANAN KAYITLAR — BOŞ (bkz. dosya başındaki gerekçe).
# Gelecekte resmî kapasite kaynağı bulunursa buraya şu kalıpla girilir:
#   "<id>": {
#       "dogrulandi": True,
#       "kapasite_litre": 4.6,          # filtre dâhil, kılavuz değer
#       "viskozite": "...",             # opsiyonel
#       "onay": "...",                  # opsiyonel
#       "kaynak": "<kaynaklar_anahtarı>",
#   },
# ---------------------------------------------------------------------------
GUNCELLEMELER = {}


def main() -> int:
    d = json.loads(DOSYA.read_text(encoding="utf-8"))
    mevcut = {k["id"]: k for k in d["kayitlar"]}

    eksik = [kid for kid in GUNCELLEMELER if kid not in mevcut]
    if eksik:
        print(f"UYARI: sözlükte olmayan id'ler: {', '.join(eksik)}")

    if not GUNCELLEMELER:
        print(
            "DALGA 12: guncellenecek kayit yok (GUNCELLEMELER bos).\n"
            f"Acik kalan: {len(ACIK_KALANLAR)} kayit — resmî kılavuzlarda "
            "motor yagi kapasitesi yayimlanmiyor; norm alanlari resmî PDF'lerle "
            "uyumlu. Veri dosyasi degistirilmedi."
        )
        return 0

    guncel = 0
    for kid, deg in GUNCELLEMELER.items():
        k = mevcut.get(kid)
        if not k:
            continue
        yag = k.setdefault("yag", {})
        if "kapasite_litre" in deg:
            yag["kapasite_litre"] = deg["kapasite_litre"]
        if "viskozite" in deg:
            yag["viskozite"] = deg["viskozite"]
        if "onay" in deg:
            yag["onay"] = deg["onay"]
        if "dogrulandi" in deg:
            k["dogrulandi"] = bool(deg["dogrulandi"])
        if "kaynak" in deg:
            k["kaynak"] = deg["kaynak"]
        guncel += 1

    d["guncelleme"] = TARIH
    DOSYA.write_text(
        json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"guncellenen={guncel} toplam={len(d['kayitlar'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
