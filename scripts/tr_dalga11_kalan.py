# -*- coding: utf-8 -*-
"""
DALGA 11 (2026-12-17) — Kalan markalar + askıda kayıtlar.
Ekleme kalıbı: tr_dalga7_ford.py (append bloğu birebir); güncelleme kalıbı:
tr_dalga6_renault.py (GUNCELLEMELER sözlüğü).

BULGULAR (hepsi indirilmiş resmî kılavuzlardan; kanıtlar _SISTEM/kaynak_pdf/):
- Ford Focus Mk3 (C346) — fordservicecontent.com resmî interaktif kılavuz:
  Benzinli motor yağı BİRİNCİL 5W-20 WSS-M2C948-B; 5W-30 WSS-M2C913-C yalnız
  ALTERNATİF ("all gasoline engines except 1.0L EcoBoost"). 1.6L Duratec-16V
  Ti-VCT kapasite: 4,1 L (filtre dâhil; filtresiz 3,75 L).
  => ford-focus-1.6-tivct düzeltildi (eski "5W-30 M2C913-C/D" sadece alternatifti).
- Ford Kuga Mk2 (CBS, CG3585en enGBR 08/2014, üretim 08-2014→05-2015):
  1.5L EcoBoost benzinli BİRİNCİL 5W-20 WSS-M2C948-B; 5W-30 M2C913-C alternatif.
  Kapasite: 4,05 L (filtre dâhil).
  => ford-kuga-1.5-ecoboost düzeltildi (eski "5W-30 M2C913-C/D" sadece alternatifti).
- Ford Kuga Mk3 (CTD, CG3851en enGBR 2021/04): 1.5L EcoBoost 5W-20 WSS-M2C948-B,
  kapasite 5,05 L (filtre dâhil) => YENİ kayıt (TR'de satılan Mk3 1.5 EcoBoost).
- Honda CR-V 2025 (resmî ABD kılavuzu; TR'deki 6. nesil CR-V 1.5 VTEC Turbo
  L15BE ile aynı motor): 0W-20 Honda Genuine / API SN+, kapasite 3,5 L
  (filtre dâhil; filtresiz 3,2 L). techinfo.honda.com resmî sayfası da aynı
  değerleri verir (0W-20, API SN+, 3,7 US qt / 3,5 L filtre dâhil).
- Suzuki Vitara (resmî Suzuki kılavuzu 99011U74SB6-02E): K14D mHEV tercih
  0W-20, kapasite 3,6 L (filtre dâhil); K14C tercih 5W-30, 3,3 L. Onay: ACEA
  A1/B1, A3/B3, A3/B4, A5/B5; API SL/SM/SN/SP; ILSAC GF-6. TR Vitara Hibrit
  = K14D. (K14C için ayrıca mevcut suzuki-1.4-boosterjet kaydı duruyor.)
- Nissan X-Trail T33 (resmî Nissan Europe OM24EN-0T33E1EUR, s.432-433):
  KR15DDT 1.5 (Mild Hybrid ve e-POWER jeneratörü aynı motor) — 0W-20
  (NISSAN Motor Oil 0W-20 SP), API SP / ILSAC GF-6A; 4,7 L (filtre dâhil;
  filtresiz 4,6 L).
- Nissan Navara D23 (resmî Nissan kılavuzu OM18E00D23G0T, s.9-2):
  YS23DDT (tek turbo 163 PS): 6,7 L; YS23DDTT (çift turbo 190 PS): 6,3 L;
  5W-30, ACEA C3 veya C4. D23, TR'de 2016-2021 satıldı; yeni nesil henüz TR'de.
- Mazda CX-5: Türkiye'de satış yok (satış operasyonları durdu; servis ağı
  başka çatı altında). Kayıt eklenmedi.

Idempotent: aynı id varsa eklemez. Çalıştırmak kullanıcının kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

KAYNAKLAR = {
    "ford_focus_c346": {
        "ad": "Ford Focus (C346) resmî kılavuz — Maintenance > Technical "
              "Specifications ve Capacities (fordservicecontent.com, Focus Mk3)",
        "url": "https://www.fordservicecontent.com/Ford_Content/vdirsnet/OwnerManual/Home/Content?variantid=2212&languageCode=en&countryCode=USA&moidRef=G552700&Uid=G1352113&ProcUid=G1356621&userMarket=USA&div=f&vFilteringEnabled=False&buildtype=web",
    },
    "ford_kuga_2014": {
        "ad": "Ford Kuga Owner's Manual 2014 (resmî, CG3585en enGBR, 08/2014) "
              "— s.204 (yağ spesifikasyonu), s.227 (1.5L EcoBoost kapasite)",
        "url": "https://www.fordservicecontent.com/Ford_Content/catalog/owner_guides/ENUSA_CG3585_KGS_og_201408.pdf",
    },
    "ford_kuga_2021": {
        "ad": "Ford Kuga Owner's Manual (resmî, CG3851en enGBR, 2021/04) "
              "— s.414-415 (1.5L EcoBoost yağ + kapasite)",
        "url": "https://www.fordservicecontent.com/Ford_Content/Catalog/owner_information/CG3851en-202104-20210407114440.pdf",
    },
    "honda_crv_2025": {
        "ad": "Honda CR-V 2025 Owner's Manual (resmî ABD baskısı) — "
              "Specifications s.665: 1.5L benzinli 0W-20, 3,5 L (filtre dâhil)",
        "url": "https://serra-honda-grandville.s3.amazonaws.com/brochures/2025/2025_cr-v_owners_manual.pdf",
    },
    "suzuki_vitara_99011": {
        "ad": "Suzuki Vitara Owner's Manual 99011U74SB6-02E (resmî Suzuki, "
              "suzukimanuals.com.au) — Engine oil and filter s.7-47, "
              "Specifications s.11-8 (K14D 0W-20 / 3,6 L; K14C 5W-30 / 3,3 L)",
        "url": "https://www.suzukimanuals.com.au/assets/Owners-Manuals/Vitara-WEB_99011U74SB6-02E.pdf",
    },
    "nissan_xtrail_t33": {
        "ad": "Nissan X-Trail (T33) Owner's Manual OM24EN-0T33E1EUR (resmî "
              "Nissan Europe, 07/2024) — s.432-433: KR15DDT 0W-20 SP, 4,7 L",
        "url": "https://libs-europe.nissan-cdn.net/nissan-prod-iom/gb/en/xtrail_0t33_e1_2024/pdf/om24en-0t33e1eur.pdf",
    },
    "nissan_navara_d23": {
        "ad": "Nissan Navara (D23) Owner's Manual OM18E00D23G0T (resmî Nissan) "
              "— s.9-2: YS23DDT 6,7 L / YS23DDTT 6,3 L, 5W-30 ACEA C3 veya C4",
        "url": "https://www.nissan.co.th/content/dam/Nissan/th/owners/OwnerManual-170612/Owner-Manual-EN-D23-A_OM18E00D23G0T_WEB.pdf",
    },
}

GUNCELLEMELER = {
    "ford-focus-1.6-tivct": {
        "viskozite": "5W-20 (kılavuzda benzinli için birincil; 5W-30 yalnız alternatif)",
        "onay": "Ford WSS-M2C948-B (alternatif: 5W-30 WSS-M2C913-C, 1.0 EcoBoost dışı tüm benzinli)",
        "kapasite_litre": 4.1,
        "kaynak": "ford_focus_c346",
        "dogrulandi": True,
    },
    "ford-kuga-1.5-ecoboost": {
        "motor": "1.5 EcoBoost (GTDA, 1498 cc turbo benzinli; Kuga Mk2 CBS)",
        "viskozite": "5W-20 (kılavuzda benzinli için birincil; 5W-30 yalnız alternatif)",
        "onay": "Ford WSS-M2C948-B (tamamlama: 5W-20 ACEA A5/B5, servis aralığında en fazla 0,5 L)",
        "kapasite_litre": 4.05,
        "kaynak": "ford_kuga_2014",
        "dogrulandi": True,
    },
}

YENI_KAYITLAR = [
    {
        "id": "ford-kuga-1.5-ecoboost-mk3",
        "marka": "Ford",
        "motor": "1.5 EcoBoost (GTDA, 1498 cc turbo benzinli; Kuga Mk3 CTD, 2020+ TR)",
        "modeller": ["Kuga"],
        "yag": {
            "viskozite": "5W-20",
            "onay": "Ford WSS-M2C948-B (tamamlama: 5W-20 ACEA A5/B5, servis aralığında en fazla 0,5 L)",
            "kapasite_litre": 5.05,
        },
        "kaynak": "ford_kuga_2021",
    },
    {
        "id": "honda-crv-1.5-vtec-turbo",
        "marka": "Honda",
        "motor": "1.5 VTEC Turbo (L15BE, 1498 cc turbo benzinli; CR-V 6. nesil RW, 2023+ TR)",
        "modeller": ["CR-V"],
        "yag": {
            "viskozite": "0W-20",
            "onay": "Honda Genuine Motor Oil 0W-20; API SN veya üzeri",
            "kapasite_litre": 3.5,
        },
        "kaynak": "honda_crv_2025",
    },
    {
        "id": "suzuki-vitara-1.4-boosterjet",
        "marka": "Suzuki",
        "motor": "1.4 Boosterjet mHEV (K14D; Vitara Hibrit; not: K14C tercih 5W-30 / 3,3 L)",
        "modeller": ["Vitara"],
        "yag": {
            "viskozite": "0W-20 (tercih; 5W-30 alternatif)",
            "onay": "ACEA A1/B1, A3/B3, A3/B4, A5/B5; API SL/SM/SN/SP; ILSAC GF-6",
            "kapasite_litre": 3.6,
        },
        "kaynak": "suzuki_vitara_99011",
    },
    {
        "id": "nissan-xtrail-1.5-digt-t33",
        "marka": "Nissan",
        "motor": "1.5 DIG-T (KR15DDT, 1498 cc; X-Trail T33, 2022+ TR; Mild Hybrid ve e-POWER jeneratörü aynı motor)",
        "modeller": ["X-Trail"],
        "yag": {
            "viskozite": "0W-20 (tercih; uygun sıcaklık aralığında alternatif viskozite kılavuz tablosunda)",
            "onay": "Genuine NISSAN Motor Oil 0W-20 SP; API SP / ILSAC GF-6A",
            "kapasite_litre": 4.7,
        },
        "kaynak": "nissan_xtrail_t33",
    },
    {
        "id": "nissan-navara-2.3-dci",
        "marka": "Nissan",
        "motor": "2.3 dCi tek turbo (YS23DDT, 163 PS; Navara D23, 2016-2021 TR)",
        "modeller": ["Navara"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Genuine NISSAN Motor Oil 5W-30 C3 veya C4; ACEA C3 veya C4",
            "kapasite_litre": 6.7,
        },
        "kaynak": "nissan_navara_d23",
    },
    {
        "id": "nissan-navara-2.3-dci-biturbo",
        "marka": "Nissan",
        "motor": "2.3 dCi çift turbo (YS23DDTT, 190 PS; Navara D23, 2016-2021 TR)",
        "modeller": ["Navara"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Genuine NISSAN Motor Oil 5W-30 C3 veya C4; ACEA C3 veya C4",
            "kapasite_litre": 6.3,
        },
        "kaynak": "nissan_navara_d23",
    },
]


def main() -> None:
    d = json.loads(DOSYA.read_text(encoding="utf-8"))
    d.setdefault("kaynaklar", {}).update(KAYNAKLAR)
    mevcut = {k["id"]: k for k in d["kayitlar"]}

    guncel = 0
    for kid, deg in GUNCELLEMELER.items():
        k = mevcut.get(kid)
        if not k:
            continue
        if "motor" in deg:
            k["motor"] = deg["motor"]
        if "viskozite" in deg:
            k["yag"]["viskozite"] = deg["viskozite"]
        if "onay" in deg:
            k["yag"]["onay"] = deg["onay"]
        if "kapasite_litre" in deg:
            k["yag"]["kapasite_litre"] = deg["kapasite_litre"]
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
                "kaynak": k["kaynak"],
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
