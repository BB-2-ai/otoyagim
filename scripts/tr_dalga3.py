# -*- coding: utf-8 -*-
"""
DALGA 3 (2026-12-17) — sahadan gelen istek: Türkiye'de satılan motor seçenekleri
listede eksik/karışık. En çok satan modellerin eksik motorları eklenir.

TÜM yeni kayıtlar dogrulandi=False (kullanım kılavuzuyla teyit bekler).
Kapasitesi emin olunmayanlarda null yazılır; uydurma sayı girilmez.
ELEKTRİKLİLER EKLENMEDİ.

Idempotent: aynı id varsa eklemez. Sadece bu dosya yazıldı; çalıştırmak
kullanıcının kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

YENI_KAYNAK = "katalog_bekler"

YENI_KAYITLAR = [
    {
        "id": "vw-golf-1.4-tsi-ea211",
        "marka": "Volkswagen / Audi / Seat / Skoda",
        "motor": "1.4 TSI (EA211, 1395 cc turbo benzinli, 122-150 hp)",
        "modeller": ["Golf", "Passat"],
        "yag": {
            "viskozite": "5W-30 / 5W-40",
            "onay": "VW 502.00 (sabit bakım) / VW 504.00 (LongLife)",
            "kapasite_litre": 4.0,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "vw-golf-gti-2.0-tsi-ea888",
        "marka": "Volkswagen / Audi / Seat / Skoda",
        "motor": "2.0 TSI (EA888, GTI/line, 180-245 hp turbo benzinli)",
        "modeller": ["Golf"],
        "yag": {
            "viskozite": "5W-30 / 5W-40",
            "onay": "VW 502.00",
            "kapasite_litre": 4.6,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "renault-0.9-tce-h4b",
        "marka": "Renault / Dacia",
        "motor": "0.9 TCe 90 (H4B, 898 cc turbo benzinli)",
        "modeller": ["Clio", "Captur", "Duster", "Sandero"],
        "yag": {
            "viskozite": "5W-40",
            "onay": "Renault RN0700 / RN0710",
            "kapasite_litre": 3.5,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "toyota-corolla-1.33-vvti",
        "marka": "Toyota",
        "motor": "1.33 Dual VVT-i (1NR-FE, 1329 cc benzinli)",
        "modeller": ["Corolla"],
        "yag": {
            "viskozite": "0W-20 (tercih) / 5W-30 (alternatif)",
            "onay": "API SP / ILSAC GF-6",
            "kapasite_litre": 3.4,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "hyundai-tucson-1.6-tgdi",
        "marka": "Hyundai",
        "motor": "1.6 T-GDI (G4FJ, 1591 cc turbo benzinli)",
        "modeller": ["Tucson"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "API SP / ACEA A5-B5",
            "kapasite_litre": None,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "hyundai-tucson-1.6-crdi",
        "marka": "Hyundai",
        "motor": "1.6 CRDi (D4FD, 1582 cc dizel, DPF)",
        "modeller": ["Tucson"],
        "yag": {
            "viskozite": "0W-30",
            "onay": "ACEA C2 (düşük küllü, DPF uyumlu)",
            "kapasite_litre": None,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "ford-focus-1.6-tivct",
        "marka": "Ford",
        "motor": "1.6 Ti-VCT (DYB, 1596 cc benzinli, 105-125 hp)",
        "modeller": ["Focus"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Ford WSS-M2C913-C / WSS-M2C913-D",
            "kapasite_litre": 4.1,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "ford-kuga-1.5-ecoboost",
        "marka": "Ford",
        "motor": "1.5 EcoBoost (GTDA, 1498 cc turbo benzinli)",
        "modeller": ["Kuga"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Ford WSS-M2C913-C / WSS-M2C913-D",
            "kapasite_litre": None,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "opel-astra-k-1.4-turbo",
        "marka": "Opel",
        "motor": "1.4 Turbo (B14XFT, 1364 cc turbo benzinli)",
        "modeller": ["Astra K"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "GM dexos2 / ACEA C3",
            "kapasite_litre": 4.0,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
    {
        "id": "peugeot-308-1.2-puretech",
        "marka": "Peugeot",
        "motor": "1.2 PureTech (EB2, 1199 cc turbo benzinli)",
        "modeller": ["308"],
        "yag": {
            "viskozite": "0W-30",
            "onay": "PSA B71 2312 / ACEA C2",
            "kapasite_litre": None,
        },
        "kaynak": YENI_KAYNAK,
        "dogrulandi": False,
    },
]


def main():
    veri = json.loads(DOSYA.read_text(encoding="utf-8"))
    mevcut = {k["id"] for k in veri["kayitlar"]}
    eklenen = 0
    for k in YENI_KAYITLAR:
        if k["id"] in mevcut:
            continue
        veri["kayitlar"].append(k)
        eklenen += 1
    if YENI_KAYNAK not in veri.get("kaynaklar", {}):
        veri["kaynaklar"][YENI_KAYNAK] = {
            "ad": "Üretici katalog bilgisi — kullanım kılavuzuyla teyit bekliyor",
            "url": "",
        }
    veri["guncelleme"] = "2026-12-17"
    DOSYA.write_text(
        json.dumps(veri, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"eklenen kayit: {eklenen}, toplam: {len(veri['kayitlar'])}")


if __name__ == "__main__":
    main()
