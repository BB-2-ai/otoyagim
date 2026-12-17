# -*- coding: utf-8 -*-
"""
DALGA 10 (2026-12-17) — Opel + Peugeot + Citroen, RESMÎ STELLANTIS KILAVUZLARINDAN.
Kaynaklar (public-servicebox.opel.com resmî kılavuz PDF'leri; kanıt:
_SISTEM/kaynak_pdf/ altında):
- Opel Astra K 2020.08 baskı (ID-OASKOBSE2008, s.275): B14XFT 1.4 Turbo
  -> dexos1 Gen2 / OV0401547; 0W-20 veya 5W-30. Astra K 1.2 Turbo
  (F12SHL/SHR/SHT) -> dexos1 Gen2; 0W-30/5W-30. 1.5 dizel (F15DVH) ->
  OV0401547; 0W-20.
- Opel Crossland 2023.02 baskı (ID-OCDAOBSE2302, s.280-281): "Required
  engine oil quality" tablosu. TÜRKİYE = ülke grubu 4 (s.274'te liste:
  Israel, Lesotho, South Africa, Swaziland, Turkey) ve grup 4 için "all
  engines -> B71 2302 / B71 2297" => 0W-30 (B71 2302) veya 5W-30 (B71 2297).
- Opel Grandland X 2021.08 baskı (ID-OGDAOBSE2108, s.251-252): aynı tablo;
  Türkiye = grup 4 -> B71 2302 / B71 2297 (0W-30/5W-30).
- Opel Combo E 2021.11 baskı (ID-OCBEOBSE2111, s.279-281): aynı tablo;
  Türkiye = grup 4 (s.275).
- Bekleyen teyitler kapatıldı: opel-astra-k-1.4-turbo (resmî Astra K
  kılavuzu), peugeot-308-1.2-puretech (resmî tabloda EB2ADT/EB2ADTS motor
  kodları + Türkiye=grup 4) => dogrulandi=True.
- PSA marka e-kılavuzları (public.servicebox.peugeot.com / service.citroen.com,
  kanıt PDF'leri klasörde) yağ spesifikasyonunu "servis föyü"ne havale
  ediyor; o yüzden PSA marka kayıtları, resmî tabloda birebir geçen motor
  kodları (EB2FA/EB2ADT/EB2ADTS/EB2DT, DV5R*) üzerinden verildi.
- Grandland B (2021+ yeni nesil) ve 308 III (2021+) resmî kılavuzlarında
  yağ tablosu yok -> secundar kaynakla dogrulandi=False. 208 I 1.2 VTi
  (EB2F) resmî tabloda yok -> secundar kaynakla dogrulandi=False.
- Kapasiteler: kılavuzlar motor yağı kapasitesi vermiyor => null.

Idempotent: aynı id varsa eklemez. Çalıştırmak kullanıcının kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

KAYNAKLAR = {
    "opel_astra_k_2020": {
        "ad": "Opel Astra K Owner's Manual 2020.08 baskı (resmî, ID-OASKOBSE2008) — s.275",
        "url": "https://public-servicebox.opel.com/OVddb/OV/en_GB/Astra_K/2016_2021/2020_08/manual_user/ID-OASKOBSE2008-en_23_online.pdf",
    },
    "opel_crossland_2023": {
        "ad": "Opel Crossland Owner's Manual 2023.02 baskı (resmî, ID-OCDAOBSE2302) — s.280-281 yağ tablosu; s.274 Türkiye=ülke grubu 4",
        "url": "https://public-servicebox.opel.com/OVddb/OV/en_GB/Crossland_X/2023_2028/2023_02/manual_user/ID-OCDAOBSE2302-en_21_online.pdf",
    },
    "opel_grandland_x_2021": {
        "ad": "Opel Grandland X Owner's Manual 2021.08 baskı (resmî, ID-OGDAOBSE2108) — s.251-252 yağ tablosu; s.246 Türkiye=ülke grubu 4",
        "url": "https://public-servicebox.opel.com/OVddb/OV/en_GB/Grandland_X/2018_2023/2021_08/manual_user/ID-OGDAOBSE2108-en_23_online.pdf",
    },
    "opel_combo_e_2021": {
        "ad": "Opel Combo Owner's Manual 2021.11 baskı (resmî, ID-OCBEOBSE2111) — s.279-281 yağ tablosu; s.275 Türkiye=ülke grubu 4",
        "url": "https://public-servicebox.opel.com/OVddb/OV/en_GB/Combo_E/2019_2025/2021_11/manual_user/ID-OCBEOBSE2111-en_16_online.pdf",
    },
    "opel_grandland_b_2025": {
        "ad": "Opel Grandland Owner's Manual 2025.04 baskı (resmî) — yağ spesifikasyonunu satıcı servis föyüne havale ediyor (tablo yok)",
        "url": "https://public-servicebox.opel.com/OVddb/OV/en_GB/Grandland_B/2024_2029/2025_04/manual_user/OGRANBO2504en-1_online.pdf",
    },
    "secundar_grandland_b_mavidange": {
        "ad": "MaVidange — Opel Grandland (yeni nesil) motor yağı önerisi (secundar)",
        "url": "https://mavidange.net/quelle-huile-moteur-pour-opel-grandland/",
    },
    "secundar_208_vti_iems": {
        "ad": "IEMS — Peugeot 208 I 1.2 VTi 82 motor yağı 5W-30 PSA B71 2290 (secundar)",
        "url": "https://iems.fr/quelle-huile-moteur-peugeot-208-1-2-essence-82-cv/",
    },
    "secundar_308_3nesil_autodoc": {
        "ad": "AUTODOC — Peugeot 308 (III, 2021+) 1.2 PureTech yağ rehberi: Stellantis FPW9.55535/03 5W-30 (secundar)",
        "url": "https://www.autodoc.co.uk/info/peugeot-308-oil-type-complete-engine-oil-guide-for-uk-drivers",
    },
}

# Türkiye resmî tablo sonucu (ülke grubu 4): B71 2302 = 0W-30, B71 2297 = 5W-30
TR_ONAY = "PSA B71 2302 (0W-30) / B71 2297 (5W-30) — resmî Stellantis tablosu, Türkiye=ülke grubu 4"
TR_VISK = "0W-30 (B71 2302) / 5W-30 (B71 2297)"

YENI_KAYITLAR = [
    # --- OPEL (resmî kılavuz tabloları) ---
    {
        "id": "opel-crossland-1.2-puretech",
        "marka": "Opel",
        "motor": "1.2 PureTech Turbo (EB2FA/EB2ADT/EB2ADTS, Crossland 2017+)",
        "modeller": ["Crossland X", "Crossland"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_crossland_2023",
        "dogrulandi": True,
    },
    {
        "id": "opel-crossland-1.5-dizel",
        "marka": "Opel",
        "motor": "1.5 Dizel (DV5RC/DV5RCD/DV5RCE, Crossland 2018+)",
        "modeller": ["Crossland X", "Crossland"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_crossland_2023",
        "dogrulandi": True,
    },
    {
        "id": "opel-grandland-x-1.2-puretech",
        "marka": "Opel",
        "motor": "1.2 PureTech Turbo (EB2ADT/EB2ADTS, Grandland X 2017-2021)",
        "modeller": ["Grandland X"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_grandland_x_2021",
        "dogrulandi": True,
    },
    {
        "id": "opel-grandland-x-1.5-dizel",
        "marka": "Opel",
        "motor": "1.5 Dizel (DV5RC/DV5RD/DV5RE, Grandland X 2018+)",
        "modeller": ["Grandland X"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_grandland_x_2021",
        "dogrulandi": True,
    },
    {
        "id": "opel-grandland-1.2-yeni-nesil",
        "marka": "Opel",
        "motor": "1.2 Turbo (Grandland B yeni nesil, 2021+; kılavuz servis föyüne havale ediyor)",
        "modeller": ["Grandland"],
        "yag": {
            "viskozite": "0W-30 / 5W-30",
            "onay": "PSA B71 2312 (secundar kaynak; TR resmî tablosu B71 2302/2297 beklenir)",
            "kapasite_litre": None,
        },
        "kaynak": "secundar_grandland_b_mavidange",
        "dogrulandi": False,
    },
    {
        "id": "opel-combo-e-1.2-puretech",
        "marka": "Opel",
        "motor": "1.2 PureTech Turbo (EB2ADT/EB2ADTD/EB2ADTS, Combo E 2018+)",
        "modeller": ["Combo E"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_combo_e_2021",
        "dogrulandi": True,
    },
    {
        "id": "opel-combo-e-1.5-dizel",
        "marka": "Opel",
        "motor": "1.5 Dizel (DV5RC/DV5RD/DV5RE/DV5RCE, Combo E 2018+)",
        "modeller": ["Combo E"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_combo_e_2021",
        "dogrulandi": True,
    },
    {
        "id": "opel-astra-k-1.2-turbo",
        "marka": "Opel",
        "motor": "1.2 Turbo (F12SHL/F12SHR/F12SHT, Astra K makyaj 2019+)",
        "modeller": ["Astra K"],
        "yag": {
            "viskozite": "0W-30 / 5W-30",
            "onay": "dexos1 Gen2 (kılavuz: F12SH*; dexos/OV040 yoksa benzinli için en fazla 1 L ACEA A3/B3 veya C3)",
            "kapasite_litre": None,
        },
        "kaynak": "opel_astra_k_2020",
        "dogrulandi": True,
    },
    {
        "id": "opel-astra-k-1.5-dizel",
        "marka": "Opel",
        "motor": "1.5 Dizel (F15DVH, Astra K makyaj 2019+)",
        "modeller": ["Astra K"],
        "yag": {
            "viskozite": "0W-20",
            "onay": "OV0401547 (kılavuz: F15DVH; OV040 yoksa dizel için en fazla 1 L ACEA C5)",
            "kapasite_litre": None,
        },
        "kaynak": "opel_astra_k_2020",
        "dogrulandi": True,
    },
    # --- PEUGEOT (resmî tabloda geçen motor kodları) ---
    {
        "id": "peugeot-partner-1.5-bluehdi",
        "marka": "Peugeot",
        "motor": "1.5 BlueHDi (DV5RC/DV5RCE, Partner K9 2018+; kodlar resmî Combo E tablosunda)",
        "modeller": ["Partner"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_combo_e_2021",
        "dogrulandi": True,
    },
    {
        "id": "peugeot-rifter-1.2-puretech",
        "marka": "Peugeot",
        "motor": "1.2 PureTech Turbo (EB2ADT/EB2ADTS, Rifter 2018+; kodlar resmî Grandland X tablosunda)",
        "modeller": ["Rifter"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_grandland_x_2021",
        "dogrulandi": True,
    },
    {
        "id": "peugeot-rifter-1.5-bluehdi",
        "marka": "Peugeot",
        "motor": "1.5 BlueHDi (DV5RC/DV5RD/DV5RE, Rifter 2018+; kodlar resmî Grandland X tablosunda)",
        "modeller": ["Rifter"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_grandland_x_2021",
        "dogrulandi": True,
    },
    {
        "id": "peugeot-208-1.2-vti",
        "marka": "Peugeot",
        "motor": "1.2 VTi 82 (EB2F atmosferik, 208 I 2012-2019; resmî tabloda EB2F yok)",
        "modeller": ["208 I"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "PSA B71 2290 / ACEA C2 (secundar kaynak)",
            "kapasite_litre": None,
        },
        "kaynak": "secundar_208_vti_iems",
        "dogrulandi": False,
    },
    {
        "id": "peugeot-308-3nesil-1.2-puretech",
        "marka": "Peugeot",
        "motor": "1.2 PureTech Turbo 130 (308 III, 2021+; kılavuz yağ tablosu vermiyor)",
        "modeller": ["308 III"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "Stellantis FPW9.55535/03 (secundar kaynak)",
            "kapasite_litre": None,
        },
        "kaynak": "secundar_308_3nesil_autodoc",
        "dogrulandi": False,
    },
    # --- CITROEN (resmî tabloda geçen motor kodları) ---
    {
        "id": "citroen-c4-cactus-1.2-puretech",
        "marka": "Citroën",
        "motor": "1.2 PureTech Turbo (EB2FA/EB2ADT, C4 Cactus 2014-2020; kodlar resmî Crossland tablosunda)",
        "modeller": ["C4 Cactus"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_crossland_2023",
        "dogrulandi": True,
    },
    {
        "id": "citroen-c5-aircross-1.2-puretech",
        "marka": "Citroën",
        "motor": "1.2 PureTech Turbo (EB2ADTS, C5 Aircross 2018+; kod resmî Grandland X tablosunda)",
        "modeller": ["C5 Aircross"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_grandland_x_2021",
        "dogrulandi": True,
    },
    {
        "id": "citroen-c5-aircross-1.5-bluehdi",
        "marka": "Citroën",
        "motor": "1.5 BlueHDi (DV5RC/DV5RCD, C5 Aircross 2018+; kodlar resmî Crossland tablosunda)",
        "modeller": ["C5 Aircross"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_crossland_2023",
        "dogrulandi": True,
    },
    {
        "id": "citroen-berlingo-1.2-puretech",
        "marka": "Citroën",
        "motor": "1.2 PureTech Turbo (EB2ADT/EB2ADTS, Berlingo K9 2018+; kodlar resmî Grandland X tablosunda)",
        "modeller": ["Berlingo"],
        "yag": {
            "viskozite": TR_VISK,
            "onay": TR_ONAY,
            "kapasite_litre": None,
        },
        "kaynak": "opel_grandland_x_2021",
        "dogrulandi": True,
    },
]

GUNCELLEMELER = {
    # Bekleyen teyitler -> resmî kaynakla True
    "opel-astra-k-1.4-turbo": {
        "viskozite": "0W-20 / 5W-30",
        "onay": "dexos1 Gen2 / OV0401547 (resmî Astra K 2020.08 kılavuzu s.275: B14XFT; dexos/OV040 yoksa benzinli için en fazla 1 L ACEA A3/B3 veya C3)",
        "kaynak": "opel_astra_k_2020",
        "dogrulandi": True,
    },
    "peugeot-308-1.2-puretech": {
        "viskozite": TR_VISK,
        "onay": TR_ONAY + " (EB2ADT/EB2ADTS motor kodları resmî Grandland X tablosunda)",
        "kaynak": "opel_grandland_x_2021",
        "dogrulandi": True,
    },
    # Mevcut EB2/DV5 kayıtları -> Türkiye resmî tablosuyla hizalandı
    "peugeot-208-1.2-puretech": {
        "viskozite": TR_VISK,
        "onay": TR_ONAY + " (EB2DT/EB2DTS motor kodları resmî tabloda)",
        "kaynak": "opel_crossland_2023",
    },
    "peugeot-3008-1.2-puretech": {
        "viskozite": TR_VISK,
        "onay": TR_ONAY + " (EB2ADTS motor kodu resmî Grandland X tablosunda)",
        "kaynak": "opel_grandland_x_2021",
    },
    "citroen-c3-1.2-puretech": {
        "viskozite": TR_VISK,
        "onay": TR_ONAY + " (EB2FA/EB2ADT motor kodları resmî Crossland tablosunda)",
        "kaynak": "opel_crossland_2023",
    },
    "citroen-berlingo-1.5-bluehdi": {
        "viskozite": TR_VISK,
        "onay": TR_ONAY + " (DV5R* motor kodları resmî Combo E tablosunda)",
        "kaynak": "opel_combo_e_2021",
    },
}


def main() -> None:
    d = json.loads(DOSYA.read_text(encoding="utf-8"))
    d.setdefault("kaynaklar", {}).update(KAYNAKLAR)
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
                "kaynak": k["kaynak"],
                "dogrulandi": k["dogrulandi"],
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
