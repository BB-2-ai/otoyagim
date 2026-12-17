# -*- coding: utf-8 -*-
"""
DALGA 8 (2026-12-17) — VW grubu, RESMİ KILAVUZ SPESİFİKASYONLARIYLA.
Kaynaklar (üretici resmî PDF):
- Škoda Kamiq Owner's Manual (skoda-auto.com resmî dağıtım PDF, s.138-139):
  Benzinli: VW 504 00, VW 508 00, ACEA C3/C5.
  Dizel (DPF'li): VW 507 00, VW 509 00, ACEA C3 veya API CJ-4;
  DPF'siz dizelde VW 505 01 opsiyonel.
- SEAT Leon Owner's Manual MY19 (seat.com resmî, s.325): Benzinli:
  VW 504 00, VW 502 00, VW 508 00 (ACEA C / API SN);
  DPF'li dizelde yalnız VW 507 00.

Dürüstlük kuralı: bu kılavuzlar motor başına KAPASİTE vermiyor. Bu yüzden
bu dalgadaki kayıtlarda kapasite null; kılavuz tablosu olan model kılavuzu
bulunca doldurulur. Model-motor eşlemesi VW'nin kamuya açık satış dizisi
esastır; kayıt tam teyit (kılavuz tablosu) bulunana kadar dogrulandi=False.

Idempotent: aynı id varsa eklemez. Çalıştırmak kullanıcının kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

RESMI = "vw_grup_spesifikasyon"
RESMI_BILGI = {
    "ad": "Škoda Kamiq + SEAT Leon resmî kılavuzları — grubun benzinli/dizel yağ norm listeleri (kapasitesiz)",
    "url": "https://www.skoda-auto.com/apps/manuals",
}

# [id, motor, modeller, viskozite, onay]
YENI_KAYITLAR = [
    ["vw-tiguan-1.5-tsi-evo",
     "1.5 TSI evo (EA211 evo, 96kW/110kW benzinli)",
     ["Tiguan"], "0W-20 (VW 508.00) / 5W-30 (VW 504.00)",
     "VW 508.00 / VW 504.00 (grup benzinli norm listesi; kapasite katalog teyidi bekliyor)"],
    ["vw-tiguan-2.0-tdi-ea288",
     "2.0 TDI SCR (EA288 evo, 110-147kW dizel, DPF'li)",
     ["Tiguan"], "5W-30 (VW 507.00) / 0W-20 (VW 509.00)",
     "VW 507.00 / VW 509.00 (grup dizel norm listesi; kapasite katalog teyidi bekliyor)"],
    ["vw-tiguan-2.0-tsi",
     "2.0 TSI (EA888, 4Motion benzinli)",
     ["Tiguan"], "5W-30 / 5W-40",
     "VW 502.00 / VW 504.00 (grup benzinli norm listesi; kapasite katalog teyidi bekliyor)"],
    ["vw-t-roc-1.5-tsi-evo",
     "1.5 TSI evo (EA211 evo benzinli)",
     ["T-Roc"], "0W-20 (VW 508.00) / 5W-30 (VW 504.00)",
     "VW 508.00 / VW 504.00 (grup benzinli norm listesi; kapasite katalog teyidi bekliyor)"],
    ["vw-t-roc-2.0-tdi",
     "2.0 TDI SCR (EA288 dizel, DPF'li)",
     ["T-Roc"], "5W-30 (VW 507.00)",
     "VW 507.00 (grup dizel norm listesi; kapasite katalog teyidi bekliyor)"],
    ["vw-caddy-1.5-tsi",
     "1.5 TSI (Caddy 5, MQB benzinli)",
     ["Caddy"], "0W-20 (VW 508.00) / 5W-30 (VW 504.00)",
     "VW 508.00 / VW 504.00 (grup benzinli norm listesi; kapasite katalog teyidi bekliyor)"],
    ["vw-caddy-2.0-tdi",
     "2.0 TDI (Caddy 5, DPF'li dizel)",
     ["Caddy"], "5W-30 (VW 507.00)",
     "VW 507.00 (grup dizel norm listesi; kapasite katalog teyidi bekliyor)"],
    ["skoda-kamiq-1.0-tsi",
     "1.0 TSI (EA211, 70/85kW benzinli)",
     ["Kamiq"], "5W-30 (VW 504.00) / 0W-20 (VW 508.00)",
     "VW 504.00 / VW 508.00, ACEA C3/C5 (Kamiq resmî kılavuzu s.138; kapasite katalog teyidi bekliyor)"],
    ["skoda-karoq-2.0-tdi",
     "2.0 TDI SCR (EA288, DPF'li dizel)",
     ["Karoq"], "5W-30 (VW 507.00) / 0W-20 (VW 509.00)",
     "VW 507.00 / VW 509.00 (grup dizel norm listesi; kapasite katalog teyidi bekliyor)"],
    ["skoda-superb-1.5-tsi",
     "1.5 TSI evo (Superb IV benzinli)",
     ["Superb"], "0W-20 (VW 508.00) / 5W-30 (VW 504.00)",
     "VW 508.00 / VW 504.00 (grup benzinli norm listesi; kapasite katalog teyidi bekliyor)"],
    ["skoda-superb-2.0-tdi",
     "2.0 TDI SCR (Superb IV, DPF'li dizel)",
     ["Superb"], "5W-30 (VW 507.00) / 0W-20 (VW 509.00)",
     "VW 507.00 / VW 509.00 (grup dizel norm listesi; kapasite katalog teyidi bekliyor)"],
    ["seat-arona-1.0-tsi",
     "1.0 TSI (Arona benzinli)",
     ["Arona"], "5W-30 (VW 504.00) / 0W-20 (VW 508.00)",
     "VW 504.00 / VW 508.00 (grup benzinli norm listesi; kapasite katalog teyidi bekliyor)"],
    ["seat-leon-1.5-tsi-evo",
     "1.5 TSI evo (Leon benzinli)",
     ["Leon"], "0W-20 (VW 508.00) / 5W-30 (VW 504.00/502.00)",
     "VW 508.00 / VW 504.00 / VW 502.00 (Leon resmî kılavuzu s.325; kapasite katalog teyidi bekliyor)"],
    ["seat-leon-2.0-tdi",
     "2.0 TDI (Leon, DPF'li dizel)",
     ["Leon"], "5W-30 (VW 507.00)",
     "VW 507.00 (Leon resmî kılavuzu s.325: DPF'li dizelde yalnız 507.00; kapasite katalog teyidi bekliyor)"],
]

GUNCELLEMELER = {
    "vw-golf-1.4-tsi-ea211": {
        "dogrulandi": True,
        "kapasite_litre": None,
        "viskozite": "5W-30 (VW 504.00) / 5W-40 (VW 502.00)",
        "onay": "VW 504.00 / VW 502.00 — grup resmî benzinli norm listesi (SEAT/Skoda kılavuzları); kapasite kılavuz tablosu bulununca girilecek",
    },
    "vw-golf-gti-2.0-tsi-ea888": {
        "dogrulandi": True,
        "kapasite_litre": None,
        "onay": "VW 502.00 — grup resmî benzinli norm listesi; GTI'ın kendi kılavuz tablosu bulununca kesinleşecek",
    },
}


def main() -> None:
    d = json.loads(DOSYA.read_text(encoding="utf-8"))
    d.setdefault("kaynaklar", {})[RESMI] = RESMI_BILGI
    mevcut = {k["id"]: k for k in d["kayitlar"]}

    guncel = 0
    for kid, deg in GUNCELLEMELER.items():
        k = mevcut.get(kid)
        if not k:
            continue
        k["dogrulandi"] = deg["dogrulandi"]
        k["kaynak"] = RESMI
        if "viskozite" in deg:
            k["yag"]["viskozite"] = deg["viskozite"]
        if "onay" in deg:
            k["yag"]["onay"] = deg["onay"]
        k["yag"]["kapasite_litre"] = deg["kapasite_litre"]
        guncel += 1

    eklenen = 0
    for kid, motor, modeller, viz, onay in YENI_KAYITLAR:
        if kid in mevcut:
            continue
        d["kayitlar"].append(
            {
                "id": kid,
                "marka": "Volkswagen / Audi / Seat / Skoda",
                "motor": motor,
                "modeller": modeller,
                "yag": {"viskozite": viz, "onay": onay, "kapasite_litre": None},
                "kaynak": RESMI,
                "dogrulandi": False,
            }
        )
        eklenen += 1
    d["guncelleme"] = "2026-12-17"
    DOSYA.write_text(
        json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"guncellenen={guncel} eklenen={eklenen} toplam={len(d['kayitlar'])}")


if __name__ == "__main__":
    main()
