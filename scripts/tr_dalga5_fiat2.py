# -*- coding: utf-8 -*-
"""
DALGA 5 (2026-12-17) — Fiat (Egea hariç), RESMİ KULLANIM KILAVUZLARINDAN.
Kaynaklar: fiat.com.tr resmî PDF'ler (model/yıl listesi:
form.fiat.com.tr/assets/json/data.json -> fiat.com.tr/satis-sonrasi/kullanim-kilavuzlari).
Hepsi _SISTEM/kaynak_pdf/ altına indirildi, pypdf ile "Yağlar ve Sıvılar" +
"Kapasiteler" tablolarından okundu. Hepsi dogrulandi=True.

- fiat_doblo_kilavuz — Doblo Kullanım Kılavuzu 2010, 2. baskı (2. nesil, Ekim
  2010; s.240 Kapasiteler, s.241 Yağlar ve Sıvılar). Sütun eşlemesi koordinat
  + litre/kg çiftleriyle doğrulandı: 1.3 MultiJet karter 3,0 / karter+filtre
  3,2 L (kg 2,5/2,7); 1.6 MultiJet karter 4,5 / karter+filtre 4,9 L (kg 3,6/3,9).
  Dizel yağı: FIAT 9.55535-S1, SAE 5W-30 (Selenia WR P.E.).
- fiat_fiorino_kilavuz — Fiorino Kullanım Kılavuzu 2011 (s.239-240):
  1.3 MultiJet 75/95 HP dizel: FIAT 9.55535-S1, SAE 5W-30 (Selenia WR P.E.);
  Motor karteri ve filtresi 3,2 L (2,8 kg).
- fiat_panda_kilavuz_2012 — Yeni Panda Kullanım Kılavuzu 2012 (s.208, s.210):
  1.2 8V 69 HP: 9.55535-S2, SAE 5W-40 ACEA C3 (Selenia K P.E.);
  karter+filtre 2,8 L (karter 2,5). 0.9 TwinAir 65/Turbo 85 HP:
  karter+filtre 3,2 L.
- fiat_panda_kilavuz_2020 — Panda Kullanım Kılavuzu 2020 (s.161-163):
  1.2 8V 69 HP aynı (2,8 L); 0.9 TwinAir Turbo: 9.55535-GS1, SAE 0W-30 ACEA
  C2/API SN (Selenia DIGITEK P.E.), karter+filtre 3,2 L; 1.0 FireFly 70 HP
  (Panda Hybrid, BSG): 9.55535-S2, SAE 5W-40 ACEA C3 (Selenia K P.E.),
  karter+filtre 2,5 L (s.162).
- fiat_500_kilavuz_2015 — Fiat 500 Kullanım Kılavuzu 2015 (s.127-129):
  1.2 8V 69 HP: 9.55535-S2, SAE 5W-40 ACEA C3 (Selenia K P.E.);
  karter+filtre 2,8 L (karter 2,5).
- fiat_500_kilavuz_2020 — Fiat 500 Kullanım Kılavuzu (2020+ hibrit, dosya
  fiat500/2023/fiat-500-kullanim-kilavuzu.pdf; s.153-154):
  1.0 FireFly 70 HP (500 Hybrid GSE): 9.55535-DM1, SAE 0W-20 ACEA C5
  (Selenia ECO2), karter+filtre 2,5 L (karter 2,2).

Bilinen çelişkiler (kılavuzlar arası, kayıtlara esas olan TR kılavuzu):
- Panda 0.9 TwinAir: 2012 TR kılavuzu benzinli satırını topluca 9.55535-S2
  5W-40 verir; 2020 TR kılavuzu TwinAir Turbo için motor-özel 9.55535-GS1
  0W-30 verir -> yeni kılavuz esas alındı (0W-30).
- Panda 1.0 FireFly: Panda 2020 TR kılavuzu 5W-40 9.55535-S2 der; 500 2020
  kılavuzu aynı motora (500'de) 0W-20 9.55535-DM1 verir -> her model kendi
  kılavuzundaki değerle girildi.
- Doblo 1.6 MultiJet: JSON'daki mevcut fiat-doblo-1.6-multijet-doblo kaydı
  (kaynak: cararac/forum) aynı değerleri (5W-30 S1, 4,9 L) taşıyor; resmî
  kılavuz kaydı ayrı id ile eklendi, eski kayıdın koordinatörce
  temizlenmesi önerilir.
- 2019+ Doblo (Euro 6, 1.3 MJT 95 HP) ve 2019 Fiorino kılavuzları bu dalgada
  taranmadı; 2010/2011 kılavuz verileriyle girildi.

Idempotent: aynı id varsa eklemez. Çalıştırmak kullanıcının kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

KAYNAKLAR = {
    "fiat_doblo_kilavuz": {
        "ad": "Fiat Doblo Kullanım Kılavuzu 2010, 2. baskı (resmî, fiat.com.tr) — s.240 Kapasiteler, s.241 Yağlar ve Sıvılar",
        "url": "https://www.fiat.com.tr/content/dam/fiat2023/tr/kullanim-kilavuzu/pro/doblo/2010/Doblo_Kullanim_Kilavuzu-2010-1.pdf",
    },
    "fiat_fiorino_kilavuz": {
        "ad": "Fiat Fiorino Kullanım Kılavuzu 2011 (resmî, fiat.com.tr) — s.239-240",
        "url": "https://www.fiat.com.tr/content/dam/fiat2023/tr/kullanim-kilavuzu/pro/fiorino/2011/Fiorino_Kullanim_Kilavuzu_2011.pdf",
    },
    "fiat_panda_kilavuz_2012": {
        "ad": "Fiat Yeni Panda Kullanım Kılavuzu 2012 (resmî, fiat.com.tr) — s.208, s.210",
        "url": "https://www.fiat.com.tr/content/dam/fiat2023/tr/kullanim-kilavuzlari/panda/Panda_Kullanim_Kilavuzu_2012-2.pdf",
    },
    "fiat_panda_kilavuz_2020": {
        "ad": "Fiat Panda Kullanım Kılavuzu 2020 (resmî, fiat.com.tr) — s.161-163",
        "url": "https://www.fiat.com.tr/content/dam/fiat2023/tr/kullanim-kilavuzlari/panda%E2%80%93yeni%CC%87/Panda_Kullanim_Kilavuzu_2020.pdf",
    },
    "fiat_500_kilavuz_2015": {
        "ad": "Fiat 500 Kullanım Kılavuzu 2015 (resmî, fiat.com.tr) — s.127-129",
        "url": "https://www.fiat.com.tr/content/dam/fiat2023/tr/kullanim-kilavuzlari/fiat500/FIAT_500_Kullanim_Kilavuzu_2015.pdf",
    },
    "fiat_500_kilavuz_2020": {
        "ad": "Fiat 500 (hibrit) Kullanım Kılavuzu 2020+ (resmî, fiat.com.tr) — s.153-154",
        "url": "https://www.fiat.com.tr/content/dam/fiat2023/tr/kullanim-kilavuzlari/fiat500/2023/fiat-500-kullanim-kilavuzu.pdf",
    },
}

DOBLO = ["Doblo", "Doblo Cargo", "Doblo Combi"]

YENI_KAYITLAR = [
    {
        "id": "fiat-doblo-1.3-multijet-2010",
        "marka": "Fiat",
        "motor": "1.3 MultiJet (2010+ 2. nesil dizel)",
        "modeller": DOBLO,
        "yag": {
            "viskozite": "5W-30",
            "onay": "Fiat 9.55535-S1, ACEA C2 (orijinal: Selenia WR P.E.)",
            "kapasite_litre": 3.2,
        },
        "kaynak": "fiat_doblo_kilavuz",
    },
    {
        "id": "fiat-doblo-1.6-multijet-2010",
        "marka": "Fiat",
        "motor": "1.6 MultiJet 105 HP (2010+ 2. nesil dizel)",
        "modeller": DOBLO,
        "yag": {
            "viskozite": "5W-30",
            "onay": "Fiat 9.55535-S1, ACEA C2 (orijinal: Selenia WR P.E.)",
            "kapasite_litre": 4.9,
        },
        "kaynak": "fiat_doblo_kilavuz",
    },
    {
        "id": "fiat-fiorino-1.3-multijet-75-95",
        "marka": "Fiat",
        "motor": "1.3 MultiJet 75/95 HP (2008+ dizel)",
        "modeller": ["Fiorino", "Fiorino Cargo", "Qubo"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Fiat 9.55535-S1, ACEA C2 (orijinal: Selenia WR P.E.)",
            "kapasite_litre": 3.2,
        },
        "kaynak": "fiat_fiorino_kilavuz",
    },
    {
        "id": "fiat-panda-1.2-69",
        "marka": "Fiat",
        "motor": "1.2 8V 69 HP (Fire benzinli, 2012+ 3. nesil)",
        "modeller": ["Panda", "Panda Cross"],
        "yag": {
            "viskozite": "5W-40",
            "onay": "Fiat 9.55535-S2, ACEA C3 (orijinal: Selenia K P.E.)",
            "kapasite_litre": 2.8,
        },
        "kaynak": "fiat_panda_kilavuz_2020",
    },
    {
        "id": "fiat-panda-0.9-twinair",
        "marka": "Fiat",
        "motor": "0.9 TwinAir 65 HP / TwinAir Turbo 85 HP (2012+ 3. nesil benzinli)",
        "modeller": ["Panda", "Panda Cross"],
        "yag": {
            "viskozite": "0W-30",
            "onay": "Fiat 9.55535-GS1, ACEA C2 / API SN (orijinal: Selenia DIGITEK P.E.)",
            "kapasite_litre": 3.2,
        },
        "kaynak": "fiat_panda_kilavuz_2020",
    },
    {
        "id": "fiat-panda-1.0-hybrid",
        "marka": "Fiat",
        "motor": "1.0 FireFly 70 HP (Panda Hybrid, BSG destekli mild-hibrit, 2020+)",
        "modeller": ["Panda", "Panda Cross"],
        "yag": {
            "viskozite": "5W-40",
            "onay": "Fiat 9.55535-S2, ACEA C3 (orijinal: Selenia K P.E.)",
            "kapasite_litre": 2.5,
        },
        "kaynak": "fiat_panda_kilavuz_2020",
    },
    {
        "id": "fiat-500-1.2-69",
        "marka": "Fiat",
        "motor": "1.2 8V 69 HP (Fire benzinli, 312 seri)",
        "modeller": ["500", "500C"],
        "yag": {
            "viskozite": "5W-40",
            "onay": "Fiat 9.55535-S2, ACEA C3 (orijinal: Selenia K P.E.)",
            "kapasite_litre": 2.8,
        },
        "kaynak": "fiat_500_kilavuz_2015",
    },
    {
        "id": "fiat-500-1.0-hybrid-gse",
        "marka": "Fiat",
        "motor": "1.0 FireFly 70 HP (500 Hybrid GSE, mild-hibrit, 2020+ 312 seri)",
        "modeller": ["500"],
        "yag": {
            "viskozite": "0W-20",
            "onay": "Fiat 9.55535-DM1, ACEA C5 (orijinal: Selenia ECO2)",
            "kapasite_litre": 2.5,
        },
        "kaynak": "fiat_500_kilavuz_2020",
    },
]

# Kapasiteler kılavuzlardaki "Motor karteri ve filtresi" (yağ filtresiyle
# birlikte tam değişim) değerleridir.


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
