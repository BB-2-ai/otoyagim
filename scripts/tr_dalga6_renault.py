# -*- coding: utf-8 -*-
"""
DALGA 6 (2026-12-17) — Renault/Dacia, RESMİ RENAULT GROUP KATALOĞUNDAN.
Kaynak: Renault Group resmî motor yağı kataloğu (Renault-Castrol GTX öneri
tablosu, cdn.group.renault.com). Not: Taliant katalogda ayrı satır olarak
yok; kılavuzu da yağ spesifikasyonunu bakım belgesine havale ediyor. Taliant
1.0 SCe/TCe motorları Logan III / Sandero III ile aynı motor ailesidir
(SCe/TCe PF) ve katalogda bu satırlar "5W-30 RN 17" der.

- renault-0.9-tce-h4b: katalog Clio IV 0.9 TCe -> 5W-40 RN710 => dogrulandi=True
- renault-1.0-tce: katalog TCe PF -> 5W-30 RN17; 0W-20 yalnız RN17 FE
  uygulamalarında => viskozite sırası kataloğa hizalandı
- renault-1.3-tce: katalog 1.3 TCe PF -> 5W-30 RN17 => 0W-20 önceliği kaldırıldı
- renault-1.5-bluedci: katalog 1.5 Blue dCi 95/115 -> 5W-30 RN17 => onay netleşti
- YENİ: Taliant 1.0 SCe/TCe, Ardıç (Logan) 1.0 SCe, Kangoo III 1.3 TCe

Idempotent: aynı id varsa eklemez. Çalıştırmak kullanıcının kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

RESMI = "renault_katalog"
RESMI_BILGI = {
    "ad": "Renault Group resmî motor yağı kataloğu (Renault-Castrol GTX öneri tablosu)",
    "url": "https://cdn.group.renault.com/ren/ua/2025/09/08/motor-oil-catalog.pdf.asset.pdf/58fd2c4229.pdf",
}

YENI_KAYITLAR = [
    {
        "id": "renault-taliant-1.0",
        "marka": "Renault / Dacia",
        "motor": "1.0 SCe / 1.0 TCe 90 (benzinli + ECO-G LPG; Logan III/Sandero III motor ailesi)",
        "modeller": ["Taliant"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Renault RN17 (SCe/TCe PF satırı; RN17, RN0700/RN0710'un yerine geçer)",
            "kapasite_litre": None,
        },
    },
    {
        "id": "renault-ardic-1.0-sce",
        "marka": "Renault / Dacia",
        "motor": "1.0 SCe (Logan III)",
        "modeller": ["Ardıç"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Renault RN17 (katalog: Logan III SCe)",
            "kapasite_litre": None,
        },
    },
    {
        "id": "renault-kangoo-1.3-tce",
        "marka": "Renault",
        "motor": "1.3 TCe (Kangoo III, benzinli/hybrid)",
        "modeller": ["Kangoo"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Renault RN17 (Kangoo III 1.3 TCe PF satırı)",
            "kapasite_litre": None,
        },
    },
]

GUNCELLEMELER = {
    "renault-0.9-tce-h4b": {
        "dogrulandi": True,
        "kaynak": RESMI,
        "onay": "Renault RN710 (katalog: Clio IV 0.9 TCe); RN17 uyumlu",
    },
    "renault-1.0-tce": {
        "viskozite": "5W-30 (katalog) / 0W-20 (yalnız RN17 FE uygulamaları)",
        "onay": "Renault RN17 / RN17 FE",
    },
    "renault-1.3-tce": {
        "viskozite": "5W-30",
        "onay": "Renault RN17 (katalog: 1.3 TCe PF)",
    },
    "renault-1.5-bluedci": {
        "onay": "Renault RN17 (katalog: 1.5 Blue dCi 95/115 DPF); RN720 yalnız eski 1.5 dCi DPF",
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
        if "viskozite" in deg:
            k["yag"]["viskozite"] = deg["viskozite"]
        if "onay" in deg:
            k["yag"]["onay"] = deg["onay"]
        if "dogrulandi" in deg:
            k["dogrulandi"] = deg["dogrulandi"]
        if "kaynak" in deg:
            k["kaynak"] = deg["kaynak"]
        guncel += 1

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
                "kaynak": RESMI,
                "dogrulandi": True,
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
