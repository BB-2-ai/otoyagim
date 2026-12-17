# -*- coding: utf-8 -*-
"""
DALGA 7 (2026-12-17) — Ford, RESMİ FORD KULLANIM KILAVUZLARINDAN.
Kaynaklar (fordservicecontent.com resmî PDF):
- Ford Ranger 2022 (CG3978en, enGBR, s.424-425): 2.0L dizel ve 3.0L dizel
  5W-30 WSS-M2C913-D; tamamlama alternatifi ACEA A5/B5 5W-30.
  Kapasite (filtre dâhil): 2.0L = 8,1 L; 3.0L = 8,9 L.
- Ford Tourneo Custom / Transit Custom 2023 (CG3964en, enGBR, s.537):
  Dizel 5W-30 WSS-M2C913-D, 9,3 L (şaft min->max: 2 L);
  PHEV 0W-20 WSS-M2C954-A1, 7,1 L.
- Not: 2024+ TTU nesil EcoBlue'da kılavuz 5W-30 M2C913-D der; 2016-2023
  nesil kayıtlarındaki 0W-30 M2C950-A verisi ayrı kayıtta kalır (kuşak
  farkı; o verinin kendi kılavuzuyla teyidi ayrı iş).

Idempotent: aynı id varsa eklemez. Çalıştırmak kullanıcının kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

KAYNAKLAR = {
    "ford_ranger_2022": {
        "ad": "Ford Ranger Owner's Manual 2022 (resmî, CG3978en) — s.424-425",
        "url": "https://www.fordservicecontent.com/Ford_Content/Catalog/owner_information/CG3978en-202206-20220624182517-2022.pdf",
    },
    "ford_tourneo_2023": {
        "ad": "Ford Tourneo Custom / Transit Custom Owner's Manual 2023 (resmî, CG3964en) — s.537",
        "url": "https://www.fordservicecontent.com/Ford_Content/Catalog/owner_information/CG3964en-202307-20231024102400.pdf",
    },
}

YENI_KAYITLAR = [
    {
        "id": "ford-ranger-2.0-ecoblue",
        "marka": "Ford",
        "motor": "2.0 EcoBlue dizel (single/bi-turbo, 2022+ TRB nesli)",
        "modeller": ["Ranger"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Ford WSS-M2C913-D (tamamlama: ACEA A5/B5 5W-30, servis aralığında en fazla 1 L)",
            "kapasite_litre": 8.1,
        },
        "kaynak": "ford_ranger_2022",
    },
    {
        "id": "ford-ranger-3.0-dizel",
        "marka": "Ford",
        "motor": "3.0 V6 dizel (2022+ TRB nesli)",
        "modeller": ["Ranger"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Ford WSS-M2C913-D / ACEA A5/B5 (orijinal: Motorcraft)",
            "kapasite_litre": 8.9,
        },
        "kaynak": "ford_ranger_2022",
    },
    {
        "id": "ford-tourneo-custom-2.0-ecoblue",
        "marka": "Ford",
        "motor": "2.0 EcoBlue dizel (Tourneo Custom, 2024+ TTU nesli)",
        "modeller": ["Tourneo Custom"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Ford WSS-M2C913-D (tamamlama: ACEA A5/B5 5W-30, servis aralığında en fazla 1 L)",
            "kapasite_litre": 9.3,
        },
        "kaynak": "ford_tourneo_2023",
    },
    {
        "id": "ford-tourneo-custom-phev",
        "marka": "Ford",
        "motor": "Tourneo Custom PHEV (fişli hibrit, 2024+ TTU nesli)",
        "modeller": ["Tourneo Custom"],
        "yag": {
            "viskozite": "0W-20",
            "onay": "Ford WSS-M2C954-A1",
            "kapasite_litre": 7.1,
        },
        "kaynak": "ford_tourneo_2023",
    },
]


def main() -> None:
    d = json.loads(DOSYA.read_text(encoding="utf-8"))
    kaynaklar = d.setdefault("kaynaklar", {})
    kaynaklar.update(KAYNAKLAR)
    mevcut = {k["id"] for k in d["kayitlar"]}
    eklenen = 0
    for k in YENI_KAYITLAR:
        if k["id"] in mevcut:
            continue
        d["kayitlar"].append(
            {
                "id": k["id"],
                "marka": k["marka"],
                "motor": k["motor"],
                "modeller": k["modeller"],
                "yag": k["yag"],
                "kaynak": k["kaynak"],
                "dogrulandi": True,
            }
        )
        eklenen += 1
    d["guncelleme"] = "2026-12-17"
    DOSYA.write_text(
        json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"eklenen={eklenen} toplam={len(d['kayitlar'])}")


if __name__ == "__main__":
    main()
