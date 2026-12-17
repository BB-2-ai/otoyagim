# -*- coding: utf-8 -*-
"""
DALGA 9 (2026-12-17) — Toyota + Hyundai + Kia, RESMİ KULLANIM KILAVUZLARINDAN.
Kaynaklar (hepsi üretici resmî PDF):
- Toyota: turkiye.toyota.com.tr/Files/KILAVUZ/ arşivi + Toyota Europe
  (myportalcontent.toyota-europe.com) kılavuzları.
  * Corolla TMMT (OM12F04E, E170, TR üretimi): 1NR-FE 1.33 -> 0W-20 üretim
    dolgusu (yedek 5W-30), API SL/SM/SN veya ILSAC; 3,4 L filtreli (s.592-593).
  * Corolla HB E210 (OM12N21T): tek benzinli varyant 1.2 Turbo 8NR-FTS ->
    0W-20 (yedek 5W-30), API SL/SM/SN/SN PLUS veya ILSAC; 4,0 L filtreli (s.661).
  * Corolla Sedan benzinli E210 (OM12N49T): 1.6 Valvematic 1ZR-FAE ->
    0W-20 (yedek 5W-30); 4,2 L filtreli (s.601).
  * Yaris HV XP210 (OM52G10E, Toyota Europe): 1.5 Hybrid M15A-FXE ->
    0W-20 (yedek 5W-30), API SL/SM/SN veya ILSAC; 3,7 L filtreli.
  * C-HR HEV 1. nesil (OM10538E, Toyota Europe): 2ZR-FXE -> 0W-20
    (yedek 5W-30); 4,2 L filtreli.
  * C-HR HEV 2. nesil (OM9AJ31T, turkiye.toyota.com.tr): 2ZR-FXE ve
    M20A-FXS (2.0 Hybrid) ortak tablo -> 0W-16 tercih (0W-20 yedek),
    API SN/SN PLUS/SP RC veya ILSAC GF-6B; 4,2 L filtreli (s.564).
  * Hilux AN120/130 (OM0K287T): 1GD-FTV ve 2GD-FTV (EURO V/VI) -> ACEA C2,
    üretim dolgusu SAE 0W-30; 7,5 L filtreli / 7,0 filtresiz (s.632-633).
- Hyundai: hyundai.com.tr resmî "Tanıtma ve Kullanma Kılavuzu" PDF'leri.
  * Tucson NX4 (tucson-2019.pdf): Benzinli 1.6 T-GDI 4,5 L; benzinli öneri
    ACEA C2/C3 (Shell Helix Ultra ECT C2/C3 0W-30), viskozite tablosunda
    5W-30/10W-30/0W-20-30/5W-30-40/10W-30-40/0W-30-40.
    Smartstream D1.6 TCI (+48V MHEV) 4,4 L; ACEA C5 veya C2 veya C3;
    dizel öneri Shell Helix Ultra AP 5W-30 (C3) / AP-L 5W-30 (C2).
    NOT: Beklemedeki TL-nesil (G4FJ / D4FD) kayıtları bu kılavuzla güncellendi;
    kılavuz motor kodu vermez, motor tanımı NX4 nesline göre netleştirildi.
  * Kona SX2 (2023): G1.0 T-GDi / MHEV 3,6 L; G1.6 T-GDi 4,8 L; 0W-20,
    API SN PLUS/SP veya ILSAC GF-6.
  * Elantra CN7 (2023): Smartstream G1.6 3,8 L (0W-20, API SN PLUS/SP veya
    ILSAC GF-6; Orta Doğu için 5W-30 ACEA A5/B5); 1.6 D-CVVT 3,6 L.
  * i10 AC3 (yeni nesil): G1.0 3,1 L; G1.2 3,4 L; SAE 0W-20,
    API SN PLUS/SP veya ILSAC GF-6.
  * i30 PDe (2025): Smartstream G1.0/G1.5 T-GDI MHEV tek yağ satırı ->
    4,2 L, 0W-20 (kılavuz önerisi: Shell API SN PLUS 0W-20).
- Kia: kia.com resmî "Engine Oil Grades and Capacities" (v23.08):
  * Stonic 1.0 T-GDi: 2018-2020 -> 0W-30 (ACEA C2), 3,6 L; 2021+ ->
    0W-20 (API SN PLUS), 3,6 L.
  * Stonic 1.6 CRDi: 2019+ U-III 4,4 L (ACEA C5/C2/C3, 5W-30); 2018 U-II 5,3 L.
  * Sportage NQ5 (2022+): 1.6 T-GDI (incl. HEV/PHEV) 4,8 L 0W-20
    (API SN PLUS/SP); 1.6 CRDi U-III (incl. MHEV) 4,4 L 5W-30 (C2/C3/C5).
  * Ceed CD: 1.0 T-GDi 3,6 L (2019-20: 0W-30 ACEA C2; 2021+: 0W-20
    API SN PLUS/ACEA C2); 1.4 T-GDi (2019-20) 4,2 L 0W-30; 1.5 T-GDi
    (2021+) 4,2 L 0W-20; 1.6 T-GDI (2019+) 4,0 L 5W-30 (ACEA C2).

AÇIK KALANLAR: Toyota Aygo X (1KR-FE) için resmî ve metin çıkarılabilir
kılavuz bulunamadı (toyota.com.tr arşivinde Aygo yok; Europe portal URL
kalıbı doğrulanamadı) — kayıt eklenmedi, bir sonraki dalgaya bırakıldı.

Idempotent: aynı id varsa eklemez. Çalıştırmak koordinatörün kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

KAYNAKLAR = {
    "toyota_corolla_tmmt_2015": {
        "ad": "Toyota Corolla TMMT Kullanım Kılavuzu (OM12F04E, E170, resmî turkiye.toyota.com.tr) — s.592-593",
        "url": "https://turkiye.toyota.com.tr/Files/KILAVUZ/COROLLA/COROLLA_OM12F04T_05-15.pdf",
    },
    "toyota_corolla_hb_manual": {
        "ad": "Toyota Corolla HB Kullanım Kılavuzu (OM12N21T, E210, resmî turkiye.toyota.com.tr) — s.660-661",
        "url": "https://turkiye.toyota.com.tr/Files/KILAVUZ/COROLLA_HB/COROLLA_HB_OM12N21T.pdf",
    },
    "toyota_corolla_sedan_manual": {
        "ad": "Toyota Corolla Sedan Benzinli Kullanım Kılavuzu (OM12N49T, E210, resmî turkiye.toyota.com.tr) — s.599-601",
        "url": "https://turkiye.toyota.com.tr/Files/KILAVUZ/COROLLA/COROLLA_BENZ%C4%B0NL%C4%B0_OM12N49T.pdf",
    },
    "toyota_yaris_hv_manual": {
        "ad": "Toyota Yaris Hybrid Owner's Manual (OM52G10E, XP210, resmî Toyota Europe) — s. specifications",
        "url": "https://myportalcontent.toyota-europe.com/Manuals/toyota/YARIS+HV_OM_Europe_OM52G10E.pdf",
    },
    "toyota_chr_hv_manual": {
        "ad": "Toyota C-HR Hybrid Owner's Manual (OM10538E, 1. nesil, resmî Toyota Europe)",
        "url": "https://myportalcontent.toyota-europe.com/Manuals/toyota/C-HR_HV_OM_Europe_OM10538E.pdf",
    },
    "toyota_chr_gen2_manual": {
        "ad": "Toyota C-HR Hibrit Kullanım Kılavuzu (OM9AJ31T, 2. nesil AX10, resmî turkiye.toyota.com.tr) — s.562-564",
        "url": "https://turkiye.toyota.com.tr/Files/KILAVUZ/C-HR_HYBRID/CHR_HEV_OM9AJ31T.pdf",
    },
    "toyota_hilux_manual": {
        "ad": "Toyota Hilux Kullanım Kılavuzu (OM0K287T, AN120/130, resmî turkiye.toyota.com.tr) — s.626-633",
        "url": "https://turkiye.toyota.com.tr/Files/KILAVUZ/HILUX/HILUX_OM0K287T.pdf",
    },
    "hyundai_tucson_kilavuz": {
        "ad": "Hyundai Tucson Tanıtma ve Kullanma Kılavuzu (NX4, resmî hyundai.com.tr) — s.8-9..8-13",
        "url": "https://www.hyundai.com/content/dam/hyundai/tr/tr/data/marketing/manual/tucson/2019/tucson-2019.pdf",
    },
    "hyundai_i30_kilavuz": {
        "ad": "Hyundai i30 PDe Tanıtma ve Kullanma Kılavuzu 2025 (resmî hyundai.com.tr) — s.8-11..8-13",
        "url": "https://www.hyundai.com/content/dam/hyundai/tr/tr/data/marketing/manual/i30-pde/2025/i30-PDe.pdf",
    },
    "hyundai_kona_kilavuz": {
        "ad": "Hyundai Kona (SX2) Tanıtma ve Kullanma Kılavuzu 2023, benzinli (resmî hyundai.com.tr) — s.2-16..2-17",
        "url": "https://www.hyundai.com/content/dam/hyundai/tr/tr/data/marketing/manual/yeni-kona---benzinli/2023/Yeni-KONA-Benzinli-Kullanim-Kilavuzu.pdf",
    },
    "hyundai_elantra_kilavuz": {
        "ad": "Hyundai Elantra (CN7) Tanıtma ve Kullanma Kılavuzu 2023 (resmî hyundai.com.tr) — s.2-12..2-15",
        "url": "https://www.hyundai.com/content/dam/hyundai/tr/tr/data/marketing/manual/yeni-elantra/2023/Yeni-ELANTRA-Kullanim-Kilavuzu.pdf",
    },
    "hyundai_i10_kilavuz": {
        "ad": "Hyundai i10 (AC3) Owner's Manual, yeni nesil (resmî Hyundai) — Specifications bölümü",
        "url": "https://dmassets.hyundai.com/is/content/hyundaiautoever/i10+AC3pdf",
    },
    "kia_oil_grades": {
        "ad": "Kia resmî Engine Oil Grades and Capacities dokümanı (v23.08)",
        "url": "https://www.kia.com/content/dam/kwcms/kme/uk/en/assets/static/owners/service-maintenance/Oil-Grades-and-Capacities.pdf",
    },
}

YENI_KAYITLAR = [
    # ---------------- Toyota ----------------
    {
        "id": "toyota-corolla-hb-1.2-turbo",
        "marka": "Toyota",
        "motor": "1.2 Turbo benzinli (8NR-FTS, 1197 cc; E210 HB, 2019+ TR)",
        "modeller": ["Corolla Hatchback"],
        "yag": {
            "viskozite": "0W-20 (yedek: 5W-30; sonraki değişimde 0W-20'ye dönülmeli)",
            "onay": "API SL/SM/SN/SN PLUS veya ILSAC çok sınıflı",
            "kapasite_litre": 4.0,
        },
        "kaynak": "toyota_corolla_hb_manual",
    },
    {
        "id": "toyota-corolla-sedan-1.6-valvematic",
        "marka": "Toyota",
        "motor": "1.6 Valvematic benzinli (1ZR-FAE, 1598 cc; E210 sedan benzinli, TR)",
        "modeller": ["Corolla"],
        "yag": {
            "viskozite": "0W-20 (yedek: 5W-30; sonraki değişimde 0W-20'ye dönülmeli)",
            "onay": "API SL/SM/SN/SN PLUS veya ILSAC çok sınıflı",
            "kapasite_litre": 4.2,
        },
        "kaynak": "toyota_corolla_sedan_manual",
    },
    {
        "id": "toyota-c-hr-2.0-hybrid",
        "marka": "Toyota",
        "motor": "2.0 Hybrid benzinli (M20A-FXS, 1987 cc; C-HR 2. nesil AX10, 2023+)",
        "modeller": ["C-HR"],
        "yag": {
            "viskozite": "0W-16 (tercih edilen; bulunamıyorsa 0W-20, sonraki değişimde 0W-16)",
            "onay": "0W-16: API SN/SN PLUS/SP 'Resource-Conserving' veya ILSAC GF-6B; 0W-20/5W-30: API SM/SN/SN PLUS/SP veya ILSAC GF-6A",
            "kapasite_litre": 4.2,
        },
        "kaynak": "toyota_chr_gen2_manual",
    },
    {
        "id": "toyota-hilux-2.8-diesel",
        "marka": "Toyota",
        "motor": "2.8 D-4D dizel (1GD-FTV, 2755 cc; AN120/AN130, 2015+ EURO V/VI)",
        "modeller": ["Hilux"],
        "yag": {
            "viskozite": "0W-30 (üretim dolgusu; soğuk hava/yakıt ekonomisi için tercih edilen)",
            "onay": "ACEA C2 (kılavuz: farklı yağ katalitik konvertöre zarar verebilir)",
            "kapasite_litre": 7.5,
        },
        "kaynak": "toyota_hilux_manual",
    },
    # ---------------- Hyundai ----------------
    {
        "id": "hyundai-i30-tgdi-mhev",
        "marka": "Hyundai",
        "motor": "Smartstream G1.0 T-GDI (120 PS) / G1.5 T-GDI (160 PS) 48V MHEV (i30 PDe, 2024+; kılavuzda tek yağ satırı)",
        "modeller": ["i30"],
        "yag": {
            "viskozite": "0W-20 (kılavuz önerisi: Shell API SN PLUS 0W-20)",
            "onay": "API SN PLUS/SP veya ILSAC GF-6",
            "kapasite_litre": 4.2,
        },
        "kaynak": "hyundai_i30_kilavuz",
    },
    {
        "id": "hyundai-kona-1.0-tgdi",
        "marka": "Hyundai",
        "motor": "Smartstream G1.0 T-GDi / G1.0 T-GDi 48V MHEV (Kona SX2, 2023+)",
        "modeller": ["Kona"],
        "yag": {
            "viskozite": "0W-20",
            "onay": "API SN PLUS/SP veya ILSAC GF-6",
            "kapasite_litre": 3.6,
        },
        "kaynak": "hyundai_kona_kilavuz",
    },
    {
        "id": "hyundai-kona-1.6-tgdi",
        "marka": "Hyundai",
        "motor": "Smartstream G1.6 T-GDi (Kona SX2, 2023+)",
        "modeller": ["Kona"],
        "yag": {
            "viskozite": "0W-20 (SAE 0W-20)",
            "onay": "API SN PLUS/SP veya ILSAC GF-6",
            "kapasite_litre": 4.8,
        },
        "kaynak": "hyundai_kona_kilavuz",
    },
    {
        "id": "hyundai-elantra-1.6-mpi",
        "marka": "Hyundai",
        "motor": "1.6 benzinli (CN7, 2021+; kılavuzda 'Smartstream G1.6' 3,8 L ve '1.6 D-CVVT' 3,6 L satırları)",
        "modeller": ["Elantra"],
        "yag": {
            "viskozite": "0W-20 (sıcak iklim alternatifi: 5W-30 ACEA A5/B5)",
            "onay": "API SN PLUS/SP veya ILSAC GF-6",
            "kapasite_litre": 3.8,
        },
        "kaynak": "hyundai_elantra_kilavuz",
    },
    {
        "id": "hyundai-i10-1.0-mpi",
        "marka": "Hyundai",
        "motor": "Smartstream G1.0 benzinli (i10 AC3 yeni nesil, 2020+)",
        "modeller": ["i10"],
        "yag": {
            "viskozite": "0W-20 (SAE 0W-20)",
            "onay": "API SN PLUS/SP veya ILSAC GF-6",
            "kapasite_litre": 3.1,
        },
        "kaynak": "hyundai_i10_kilavuz",
    },
    {
        "id": "hyundai-i10-1.2-mpi",
        "marka": "Hyundai",
        "motor": "Smartstream G1.2 benzinli (i10 AC3 yeni nesil, 2020+)",
        "modeller": ["i10"],
        "yag": {
            "viskozite": "0W-20 (SAE 0W-20)",
            "onay": "API SN PLUS/SP veya ILSAC GF-6",
            "kapasite_litre": 3.4,
        },
        "kaynak": "hyundai_i10_kilavuz",
    },
    # ---------------- Kia ----------------
    {
        "id": "kia-stonic-1.0-tgdi",
        "marka": "Kia",
        "motor": "1.0 Kappa T-GDi benzinli (YB CUV; 2018-2020: 0W-30 ACEA C2 / 2021+: 0W-20 API SN PLUS, MHEV dâhil)",
        "modeller": ["Stonic"],
        "yag": {
            "viskozite": "0W-20 (2021+; 2018-2020: 0W-30)",
            "onay": "API SN PLUS (2021+) / ACEA C2 (2018-2020); Kia tablosu önerilen ürün: TotalEnergies Quartz 9000 HKR",
            "kapasite_litre": 3.6,
        },
        "kaynak": "kia_oil_grades",
    },
    {
        "id": "kia-stonic-1.6-crdi",
        "marka": "Kia",
        "motor": "1.6 CRDi dizel (YB CUV; 2019+ New U-III 4,4 L; 2018 U-II 5,3 L)",
        "modeller": ["Stonic"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "ACEA C5 / C2 / C3 (U-III satırı)",
            "kapasite_litre": 4.4,
        },
        "kaynak": "kia_oil_grades",
    },
    {
        "id": "kia-sportage-nq5-1.6-tgdi",
        "marka": "Kia",
        "motor": "1.6 Gamma II T-GDI benzinli (NQ5, 2022+; HEV ve PHEV dâhil)",
        "modeller": ["Sportage"],
        "yag": {
            "viskozite": "0W-20",
            "onay": "API SN PLUS / SP",
            "kapasite_litre": 4.8,
        },
        "kaynak": "kia_oil_grades",
    },
    {
        "id": "kia-sportage-nq5-1.6-crdi",
        "marka": "Kia",
        "motor": "1.6 New U-III CRDi dizel (NQ5, 2022+; MHEV dâhil)",
        "modeller": ["Sportage"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "ACEA C2 / C3 / C5",
            "kapasite_litre": 4.4,
        },
        "kaynak": "kia_oil_grades",
    },
    {
        "id": "kia-ceed-1.0-tgdi",
        "marka": "Kia",
        "motor": "1.0 Kappa T-GDi benzinli (Ceed CD; 2019-2020: 0W-30 ACEA C2 / 2021+: 0W-20 API SN PLUS)",
        "modeller": ["Ceed (CD)"],
        "yag": {
            "viskozite": "0W-20 (2021+; 2019-2020: 0W-30)",
            "onay": "ACEA C2 / API SN PLUS (2021+); ACEA C2 (2019-2020)",
            "kapasite_litre": 3.6,
        },
        "kaynak": "kia_oil_grades",
    },
    {
        "id": "kia-ceed-1.4-tgdi",
        "marka": "Kia",
        "motor": "1.4 Kappa T-GDi benzinli (Ceed CD, 2019-2020)",
        "modeller": ["Ceed (CD)"],
        "yag": {
            "viskozite": "0W-30",
            "onay": "ACEA C2",
            "kapasite_litre": 4.2,
        },
        "kaynak": "kia_oil_grades",
    },
    {
        "id": "kia-ceed-1.5-tgdi",
        "marka": "Kia",
        "motor": "1.5 Kappa T-GDi benzinli (Ceed CD, 2021+)",
        "modeller": ["Ceed (CD)"],
        "yag": {
            "viskozite": "0W-20",
            "onay": "ACEA C2 / API SN PLUS",
            "kapasite_litre": 4.2,
        },
        "kaynak": "kia_oil_grades",
    },
    {
        "id": "kia-ceed-1.6-tgdi",
        "marka": "Kia",
        "motor": "1.6 Gamma T-GDI benzinli (Ceed CD, 2019+; GT dâhil)",
        "modeller": ["Ceed (CD)"],
        "yag": {
            "viskozite": "5W-30",
            "onay": "ACEA C2",
            "kapasite_litre": 4.0,
        },
        "kaynak": "kia_oil_grades",
    },
]

GUNCELLEMELER = {
    "toyota-corolla-1.33-vvti": {
        "dogrulandi": True,
        "kaynak": "toyota_corolla_tmmt_2015",
        "viskozite": "0W-20 (üretim dolgusu; bulunamıyorsa 5W-30, sonraki değişimde 0W-20)",
        "onay": "API SL 'Energy-Conserving'/SM/SN 'Resource-Conserving' veya ILSAC",
    },
    "hyundai-tucson-1.6-tgdi": {
        "dogrulandi": True,
        "kaynak": "hyundai_tucson_kilavuz",
        "motor": "1.6 T-GDI benzinli (Tucson NX4, 2020+; kılavuz: 'Benzinli 1.6 T-GDI')",
        "viskozite": "0W-30 (kılavuz önerisi: Shell Helix Ultra ECT C2/C3 0W-30; tablo: 5W-30/10W-30/0W-20-30/5W-30-40/10W-30-40/0W-30-40)",
        "onay": "ACEA C2/C3",
    },
    "hyundai-tucson-1.6-crdi": {
        "dogrulandi": True,
        "kaynak": "hyundai_tucson_kilavuz",
        "motor": "1.6 CRDi dizel (Smartstream D1.6 TCI, Tucson NX4 2020+; 48V MHEV dâhil)",
        "viskozite": "5W-30 (kılavuz önerisi: Shell Helix Ultra AP 5W-30 [C3] / AP-L 5W-30 [C2])",
        "onay": "ACEA C5 veya C2 veya C3",
    },
    "toyota-1.5-hybrid-yaris": {
        "dogrulandi": True,
        "kaynak": "toyota_yaris_hv_manual",
        "viskozite": "0W-20 (üretim dolgusu; bulunamıyorsa 5W-30)",
        "onay": "API SL/SM/SN veya ILSAC çok sınıflı",
        "kapasite_litre": 3.7,
    },
    "toyota-1.8-hybrid-c-hr": {
        "dogrulandi": True,
        "kaynak": "toyota_chr_hv_manual",
        "viskozite": "0W-20 (üretim dolgusu; bulunamıyorsa 5W-30; 0W-16 yalnız 2. nesil M20A-FXS'te)",
        "onay": "API SL/SM/SN veya ILSAC çok sınıflı",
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
        if "kapasite_litre" in deg:
            k["yag"]["kapasite_litre"] = deg["kapasite_litre"]
        if "motor" in deg:
            k["motor"] = deg["motor"]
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
