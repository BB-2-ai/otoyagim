# -*- coding: utf-8 -*-
"""
DALGA 4 (2026-12-17) — Fiat Egea, RESMİ KULLANIM KILAVUZUNDAN.
Kaynak: fiat.com.tr resmî PDF — Egea Kullanım Kılavuzu 2016
(_SISTEM/kaynak_pdf/Egea_Kullanim_Kilavuzu_2016.pdf, s.191-193: Yağlar ve
Sıvılar + Kapasiteler tabloları). Hepsi dogrulandi=True.

Kapsam: yalnız Egea (Hatchback/Sedan/Cross). Doblo, Fiorino, Panda, 500
kendi kılavuzlarıyla sonraki dalgada girer.

Idempotent: aynı id varsa eklemez. Çalıştırmak kullanıcının kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

RESMI_KILAVUZ = "fiat_egea_kilavuz_2016"
KILAVUZ_BILGI = {
    "ad": "Fiat Egea Kullanım Kılavuzu 2016 (resmî, fiat.com.tr) — s.191-193",
    "url": "https://www.fiat.com.tr/content/dam/fiat2023/tr/kullanim-kilavuzlari/egea/Egea_Kullanim_Kilavuzu_2016.pdf",
}

MODELLER = ["Egea Hatchback", "Egea Sedan", "Egea Cross"]

YENI_KAYITLAR = [
    {
        "id": "fiat-egea-1.4-fire-95",
        "marka": "Fiat",
        "motor": "1.4 16v 95 HP (Fire benzinli)",
        "yag": {
            "viskozite": "5W-40",
            "onay": "Fiat 9.55535-S2, ACEA C3 / API SN (orijinal: Selenia K P.E.)",
            "kapasite_litre": 2.95,
        },
    },
    {
        "id": "fiat-egea-1.6-etorq",
        "marka": "Fiat",
        "motor": "1.6 E.TorQ (Evo, benzinli)",
        "yag": {
            "viskozite": "0W-30",
            "onay": "Fiat 9.55535-GS1 veya MS.90048, ACEA C2 / API SN (orijinal: Selenia DIGITEK P.E.)",
            "kapasite_litre": 4.7,
        },
    },
    {
        "id": "fiat-egea-1.4-tjet-120-lpg",
        "marka": "Fiat",
        "motor": "1.4 T-Jet 120 HP (LPG'li versiyonlar)",
        "yag": {
            "viskozite": "5W-40",
            "onay": "Fiat 9.55535-T2, ACEA C3 / API SN (orijinal: Selenia MULTIPOWER GAS 5W-40)",
            "kapasite_litre": 3.4,
        },
    },
    {
        "id": "fiat-egea-1.3-mjt-95-e5",
        "marka": "Fiat",
        "motor": "1.3 MultiJet 95 HP (Euro 5 dizel)",
        "yag": {
            "viskozite": "5W-30",
            "onay": "Fiat 9.55535-S1, ACEA C2 (orijinal: Selenia WR P.E.)",
            "kapasite_litre": 3.2,
        },
    },
    {
        "id": "fiat-egea-1.3-mjt-95-e6",
        "marka": "Fiat",
        "motor": "1.3 MultiJet 95 HP (Euro 6 / E6 ECO dizel)",
        "yag": {
            "viskozite": "0W-30",
            "onay": "Fiat 9.55535-DS1 veya MS.90047, ACEA C2 (orijinal: Selenia WR FORWARD)",
            "kapasite_litre": 3.9,
        },
    },
    {
        "id": "fiat-egea-1.6-mjt-120",
        "marka": "Fiat",
        "motor": "1.6 MultiJet 120 HP (dizel)",
        "yag": {
            "viskozite": "0W-30",
            "onay": "Fiat 9.55535-DS1 veya MS.90047, ACEA C2 (orijinal: Selenia WR FORWARD)",
            "kapasite_litre": 4.8,
        },
    },
]

# Kapasiteler kılavuzdaki "motor karteri ve filtresi" (yağ filtresiyle birlikte
# tam değişim) değerleridir; s.189 (benzinli) ve s.191 (dizel) tablolarından.


def main() -> None:
    d = json.loads(DOSYA.read_text(encoding="utf-8"))
    kaynaklar = d.setdefault("kaynaklar", {})
    kaynaklar[RESMI_KILAVUZ] = KILAVUZ_BILGI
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
                "modeller": MODELLER,
                "yag": k["yag"],
                "kaynak": RESMI_KILAVUZ,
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
