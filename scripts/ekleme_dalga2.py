# -*- coding: utf-8 -*-
"""
DALGA 2 — eksik araç listesi 16-40 arası kalemler.
Mazda CX-5/3; Renault Symbol; Toyota Hilux/Corolla eksik motorları; Yaris Cross;
Opel Corsa D/Crossland; Ford Kuga/Puma/Fiesta dizeller; VW T-Roc/T-Cross;
Skoda Scala; Citroen C3 Aircross; Peugeot 301; Honda Civic dizel;
Suzuki Swift/Vitara; Jeep Renegade/Compass; Mitsubishi L200/ASX;
Volvo XC40/XC60; MG ZS; Chery Tiggo.

ELEKTRİKLİLER EKLENMEDİ (motor yağı yok): MG4, BYD Atto 3, BYD Seal, Togg T10X.
Hibrit benzinli motorlar normal benzinli gibi eklendi.
SADECE bu dosya yazıldı; çalıştırmak kullanıcının kararıdır.
"""

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from avrupa_ekle import ekle, main

# ─── ÜRETİCİ YAĞ STANDARTLARI (dalga 2) ──────────────────────────────────────

# Mazda
YAG_MAZ_G = {
    "viskozite": "0W-20", "onaylar": ["Mazda Skyactiv-G", "API SP", "ILSAC GF-6"],
    "onay_aciklamalari": {"Mazda Skyactiv-G": "Mazda Skyactiv-G benzinli motor standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı.",
                          "ILSAC GF-6": "Yakıt tasarruflu uluslararası benzinli sınıf."},
    "kapasite": 4.2,
}
YAG_MAZ_D = {
    "viskozite": "5W-30", "onaylar": ["Mazda Skyactiv-D DPF", "ACEA C2"],
    "onay_aciklamalari": {"Mazda Skyactiv-D DPF": "Skyactiv-D dizel DPF uyumlu Mazda standardı.",
                          "ACEA C2": "Düşük küllü yakıt tasarruflu Avrupa dizel sınıfı."},
    "kapasite": 5.1,
}
YAG_MAZ_D18 = dict(YAG_MAZ_D); YAG_MAZ_D18["kapasite"] = 4.2

# Ford
YAG_FD_B913 = {
    "viskozite": "5W-30", "onaylar": ["Ford WSS-M2C913-C", "Ford WSS-M2C913-D"],
    "onay_aciklamalari": {"Ford WSS-M2C913-C": "Ford benzinli/küçük dizel motor standardı.",
                          "Ford WSS-M2C913-D": "WSS-M2C913-C'nin güncellenmiş hali."},
    "kapasite": 4.1,
}
YAG_FD_948 = {
    "viskozite": "5W-20", "onaylar": ["Ford WSS-M2C948-B", "ACEA C5"],
    "onay_aciklamalari": {"Ford WSS-M2C948-B": "Ford 1.5 EcoBoost/hibrit benzinli standardı.",
                          "ACEA C5": "Çok düşük viskoziteli yakıt tasarruflu sınıf."},
    "kapasite": 4.3,
}
YAG_FD_950 = {
    "viskozite": "0W-30", "onaylar": ["Ford WSS-M2C950-A", "ACEA C2"],
    "onay_aciklamalari": {"Ford WSS-M2C950-A": "Ford 2.0 EcoBlue dizel DPF uyumlu standardı.",
                          "ACEA C2": "Düşük küllü yakıt tasarruflu Avrupa dizel sınıfı."},
    "kapasite": 4.9,
}
YAG_FD_960 = {
    "viskozite": "0W-20", "onaylar": ["Ford WSS-M2C960-A", "API SP"],
    "onay_aciklamalari": {"Ford WSS-M2C960-A": "Ford hibrit (FHEV) benzinli motor standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı."},
    "kapasite": 5.0,
}
YAG_FD_TDCI = {
    "viskozite": "5W-30", "onaylar": ["Ford WSS-M2C913-C", "Ford WSS-M2C913-D"],
    "onay_aciklamalari": {"Ford WSS-M2C913-C": "Ford Duratorq TDCi dizel standardı.",
                          "Ford WSS-M2C913-D": "WSS-M2C913-C'nin güncellenmiş hali."},
    "kapasite": 3.85,
}

# Toyota
YAG_TY_B = {
    "viskozite": "0W-20", "onaylar": ["Toyota", "API SP", "ILSAC GF-6"],
    "onay_aciklamalari": {"Toyota": "Toyota benzinli motor standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı.",
                          "ILSAC GF-6": "Yakıt tasarruflu uluslararası benzinli sınıf."},
    "kapasite": 4.2,
}
YAG_TY_133 = dict(YAG_TY_B); YAG_TY_133["kapasite"] = 3.4
YAG_TY_D14 = {
    "viskozite": "5W-30", "onaylar": ["Toyota D-4D", "ACEA C2", "API SN"],
    "onay_aciklamalari": {"Toyota D-4D": "Toyota dizel common-rail motor standardı.",
                          "ACEA C2": "Düşük küllü yakıt tasarruflu Avrupa dizel sınıfı.",
                          "API SN": "Amerikan benzinli/dizel genel standardı."},
    "kapasite": 3.9,
}
YAG_TY_D16 = {
    "viskozite": "0W-30", "onaylar": ["Toyota D-4D", "ACEA C2"],
    "onay_aciklamalari": {"Toyota D-4D": "Toyota dizel common-rail motor standardı.",
                          "ACEA C2": "Düşük küllü yakıt tasarruflu Avrupa dizel sınıfı."},
    "kapasite": 4.5,
}
YAG_TY_HIL25 = dict(YAG_TY_D14); YAG_TY_HIL25["kapasite"] = 7.0
YAG_TY_HIL = dict(YAG_TY_D14); YAG_TY_HIL["kapasite"] = 7.5
YAG_TY_YC = {
    "viskozite": "0W-16 (alternatif 0W-20)", "onaylar": ["Toyota Hybrid", "ACEA C5", "API SP"],
    "onay_aciklamalari": {"Toyota Hybrid": "Toyota hibrit benzinli motor standardı.",
                          "ACEA C5": "Çok düşük viskoziteli yakıt tasarruflu sınıf.",
                          "API SP": "Güncel Amerikan benzinli motor standardı."},
    "kapasite": 3.6,
}

# Opel (GM dexos2)
def _opel(kapasite):
    return {
        "viskozite": "5W-30", "onaylar": ["GM dexos2", "ACEA C3"],
        "onay_aciklamalari": {"GM dexos2": "General Motors/Opel lisanslı motor yağı standardı.",
                              "ACEA C3": "Düşük küllü Avrupa standardı."},
        "kapasite": kapasite,
    }
YAG_OP_B40 = _opel(4.0)
YAG_OP_B35 = _opel(3.5)
YAG_OP_D32 = _opel(3.2)
YAG_OP_D45 = _opel(4.5)

# Renault
YAG_RN_ESK = {
    "viskozite": "5W-40", "onaylar": ["Renault RN0710", "ACEA A3/B4"],
    "onay_aciklamalari": {"Renault RN0710": "Renault eski nesil motor standardı.",
                          "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."},
    "kapasite": 4.5,
}
YAG_RN_DIZ = {
    "viskozite": "5W-30", "onaylar": ["Renault RN0720", "ACEA C4"],
    "onay_aciklamalari": {"Renault RN0720": "Renault dizel motor standardı.",
                          "ACEA C4": "Düşük küllü Avrupa dizel sınıfı."},
    "kapasite": 4.0,
}

# PSA (Peugeot/Citroen)
YAG_PSA_B = {
    "viskozite": "5W-30", "onaylar": ["PSA B71 2300", "ACEA A5/B5"],
    "onay_aciklamalari": {"PSA B71 2300": "PSA benzinli motor standardı.",
                          "ACEA A5/B5": "Yakıt tasarruflu Avrupa sınıfı."},
    "kapasite": 4.25,
}
YAG_PSA_D = {
    "viskozite": "5W-30", "onaylar": ["PSA B71 2290", "ACEA C2"],
    "onay_aciklamalari": {"PSA B71 2290": "PSA HDi dizel DPF/SCR uyumlu standart.",
                          "ACEA C2": "Yakıt tasarruflu düşük küllü Avrupa dizel sınıfı."},
    "kapasite": 3.75,
}

# VAG (VW/Skoda)
YAG_VAG_B = {
    "viskozite": "5W-30", "onaylar": ["VW 504.00", "ACEA C3"],
    "onay_aciklamalari": {"VW 504.00": "VAG grubu benzinli motorlar için uzun ömürlü standart.",
                          "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 4.5,
}
YAG_VAG_D = {
    "viskozite": "5W-30", "onaylar": ["VW 507.00", "ACEA C3"],
    "onay_aciklamalari": {"VW 507.00": "VAG grubu DPF'li dizel motorlar için uzun ömürlü standart.",
                          "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 4.3,
}

# Honda
YAG_HON_D = {
    "viskozite": "0W-30", "onaylar": ["Honda i-DTEC", "ACEA C2"],
    "onay_aciklamalari": {"Honda i-DTEC": "Honda dizel i-DTEC motor standardı.",
                          "ACEA C2": "Düşük küllü yakıt tasarruflu Avrupa dizel sınıfı."},
    "kapasite": 3.7,
}
YAG_HON_D22 = dict(YAG_HON_D); YAG_HON_D22["kapasite"] = 5.1

# Suzuki
YAG_SZ_020 = {
    "viskozite": "0W-20", "onaylar": ["Suzuki", "API SP", "ILSAC GF-6"],
    "onay_aciklamalari": {"Suzuki": "Suzuki motor standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı.",
                          "ILSAC GF-6": "Yakıt tasarruflu uluslararası benzinli sınıf."},
    "kapasite": 3.7,
}
YAG_SZ_530 = {
    "viskozite": "5W-30", "onaylar": ["Suzuki", "API SP", "ACEA A5/B5"],
    "onay_aciklamalari": {"Suzuki": "Suzuki motor standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı.",
                          "ACEA A5/B5": "Yakıt tasarruflu Avrupa sınıfı."},
    "kapasite": 4.4,
}
YAG_SZ_D = dict(YAG_SZ_530); YAG_SZ_D["onaylar"] = ["Suzuki DDiS", "ACEA C3"]
YAG_SZ_D["onay_aciklamalari"] = {"Suzuki DDiS": "Suzuki dizel DPF uyumlu standardı.",
                                 "ACEA C3": "Düşük küllü Avrupa standardı."}
YAG_SZ_D["kapasite"] = 4.1

# Jeep/Fiat
YAG_JP_B = {
    "viskozite": "5W-40", "onaylar": ["Fiat 9.55535-N2", "Chrysler MS-13340"],
    "onay_aciklamalari": {"Fiat 9.55535-N2": "Fiat/Jeep turbo benzinli motor standardı.",
                          "Chrysler MS-13340": "Chrysler (Stellantis) benzinli motor standardı."},
    "kapasite": 4.2,
}
YAG_JP_B13 = {
    "viskozite": "5W-30", "onaylar": ["Fiat 9.55535-GX2", "API SP", "ACEA C3"],
    "onay_aciklamalari": {"Fiat 9.55535-GX2": "Fiat yeni nesil GSE turbo benzinli standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı.",
                          "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 4.15,
}
YAG_JP_D = {
    "viskozite": "5W-40", "onaylar": ["Fiat 9.55535-S2", "ACEA C3"],
    "onay_aciklamalari": {"Fiat 9.55535-S2": "Fiat/Jeep DPF'li MultiJet dizel standardı.",
                          "ACEA C3": "Düşük küllü Avrupa dizel standardı."},
    "kapasite": 4.3,
}

# Mitsubishi
YAG_MI_B = {
    "viskozite": "5W-30", "onaylar": ["Mitsubishi", "API SP"],
    "onay_aciklamalari": {"Mitsubishi": "Mitsubishi benzinli motor standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı."},
    "kapasite": 4.3,
}
YAG_MI_D24 = {
    "viskozite": "0W-30", "onaylar": ["Mitsubishi DI-D", "ACEA C2"],
    "onay_aciklamalari": {"Mitsubishi DI-D": "Mitsubishi dizel common-rail standardı.",
                          "ACEA C2": "Düşük küllü yakıt tasarruflu Avrupa dizel sınıfı."},
    "kapasite": 6.0,
}
YAG_MI_D25 = {
    "viskozite": "5W-30", "onaylar": ["Mitsubishi DI-D", "ACEA C3"],
    "onay_aciklamalari": {"Mitsubishi DI-D": "Mitsubishi dizel common-rail standardı.",
                          "ACEA C3": "Düşük küllü Avrupa dizel standardı."},
    "kapasite": 6.9,
}
YAG_MI_D18 = dict(YAG_MI_D25); YAG_MI_D18["kapasite"] = 5.1

# Volvo
YAG_VO_020 = {
    "viskozite": "0W-20", "onaylar": ["VCC RBS0-2AE", "ACEA C5"],
    "onay_aciklamalari": {"VCC RBS0-2AE": "Volvo Car Corporation Drive-E motor standardı.",
                          "ACEA C5": "Çok düşük viskoziteli yakıt tasarruflu sınıf."},
    "kapasite": 5.6,
}
YAG_VO_020D = dict(YAG_VO_020); YAG_VO_020D["kapasite"] = 5.4
YAG_VO_530 = {
    "viskozite": "5W-30", "onaylar": ["VCC RBSAE", "ACEA C2"],
    "onay_aciklamalari": {"VCC RBSAE": "Volvo eski nesil motor standardı.",
                          "ACEA C2": "Düşük küllü yakıt tasarruflu Avrupa dizel sınıfı."},
    "kapasite": 5.8,
}

# MG / Chery
YAG_MG = {
    "viskozite": "5W-30", "onaylar": ["SAIC/MG", "API SP"],
    "onay_aciklamalari": {"SAIC/MG": "SAIC (MG) benzinli motor standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı."},
    "kapasite": 4.2,
}
YAG_CHERY = {
    "viskozite": "5W-30", "onaylar": ["Chery", "API SP"],
    "onay_aciklamalari": {"Chery": "Chery benzinli motor standardı.",
                          "API SP": "Güncel Amerikan benzinli motor standardı."},
    "kapasite": 4.6,
}

# ─── 16-17: MAZDA CX-5 / MAZDA 3 ─────────────────────────────────────────────
ekle("Mazda", "CX-5", range(2013, 2026),
     [{"tanim": "2.0 Skyactiv-G 160", "yakit": "Regular Gasoline"},
      {"tanim": "2.5 Skyactiv-G 194", "yakit": "Regular Gasoline"}],
     YAG_MAZ_G, [10000, 7500],
     ["0W-20 dışı viskozite Skyactiv-G'de yakıt tüketimini artırır"])
ekle("Mazda", "CX-5", range(2015, 2026),
     [{"tanim": "2.2 Skyactiv-D 150", "yakit": "Diesel"},
      {"tanim": "2.2 Skyactiv-D 184", "yakit": "Diesel"}],
     YAG_MAZ_D, [10000, 7000],
     ["Skyactiv-D düşük sıkıştırma oranlı dizel — ACEA C2/C3 şart", "DPF hassas — düşük küllü yağ kullanın"])
ekle("Mazda", "Mazda 3", range(2014, 2026),
     [{"tanim": "1.5 Skyactiv-G 120", "yakit": "Regular Gasoline"},
      {"tanim": "2.0 Skyactiv-G 165", "yakit": "Regular Gasoline"}],
     YAG_MAZ_G, [10000, 7500])
ekle("Mazda", "Mazda 3", range(2019, 2026),
     [{"tanim": "1.8 Skyactiv-D 116", "yakit": "Diesel"}],
     YAG_MAZ_D18, [10000, 7000],
     ["Skyactiv-D düşük sıkıştırma oranlı dizel — ACEA C2/C3 şart"])

# ─── 18: RENAULT SYMBOL ──────────────────────────────────────────────────────
ekle("Renault", "Symbol", range(2008, 2013),
     [{"tanim": "1.4 16V 98", "yakit": "Regular Gasoline"},
      {"tanim": "1.6 16V 105", "yakit": "Regular Gasoline"},
      {"tanim": "1.5 dCi 85", "yakit": "Diesel"}],
     YAG_RN_ESK, [10000, 7000])
ekle("Renault", "Symbol", range(2008, 2013),
     [{"tanim": "1.5 dCi 85", "yakit": "Diesel"}],
     YAG_RN_DIZ, [10000, 7000])
ekle("Renault", "Symbol", range(2013, 2025),
     [{"tanim": "1.2 16V 75", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 SCe 73", "yakit": "Regular Gasoline"}],
     YAG_RN_ESK, [10000, 7000])
ekle("Renault", "Symbol", range(2013, 2025),
     [{"tanim": "1.5 dCi 90", "yakit": "Diesel"}],
     YAG_RN_DIZ, [10000, 7000])

# ─── 19: TOYOTA HİLUX (eksik motorlar — Hilux veride yok) ────────────────────
ekle("Toyota", "Hilux", range(2005, 2016),
     [{"tanim": "2.5 D-4D 144", "yakit": "Diesel"}],
     YAG_TY_HIL25, [10000, 7000],
     ["2KD-FTV motor — ağır yükte değişim aralığını kısaltın"])
ekle("Toyota", "Hilux", range(2016, 2026),
     [{"tanim": "2.4 D-4D 150", "yakit": "Diesel"}],
     YAG_TY_HIL, [10000, 7000],
     ["2GD-FTV motor — DPF'li, düşük küllü yağ şart"])
ekle("Toyota", "Hilux", range(2020, 2026),
     [{"tanim": "2.8 D-4D 204", "yakit": "Diesel"}],
     YAG_TY_HIL, [10000, 7000],
     ["1GD-FTV motor — DPF'li, düşük küllü yağ şart"])

# ─── 20: TOYOTA COROLLA (eksik motorlar; US 1.8L/2.0L kayıtları zaten var) ───
ekle("Toyota", "Corolla", range(2010, 2020),
     [{"tanim": "1.33 Dual VVT-i 99", "yakit": "Regular Gasoline"}],
     YAG_TY_133, [10000, 7500])
ekle("Toyota", "Corolla", range(2013, 2020),
     [{"tanim": "1.6 Valvematic 132", "yakit": "Regular Gasoline"}],
     YAG_TY_B, [10000, 7500])
ekle("Toyota", "Corolla", range(2010, 2018),
     [{"tanim": "1.4 D-4D 90", "yakit": "Diesel"}],
     YAG_TY_D14, [10000, 7000],
     ["1ND-TV motor — DPF'li, düşük küllü yağ şart"])
ekle("Toyota", "Corolla", range(2015, 2019),
     [{"tanim": "1.6 D-4D 112", "yakit": "Diesel"}],
     YAG_TY_D16, [10000, 7000],
     ["BMW kaynaklı N47 motor — BMW LL-04 uyumlu yağ da uygundur"])

# ─── 21: TOYOTA YARIS CROSS (1.5 hibrit benzinli) ────────────────────────────
ekle("Toyota", "Yaris Cross", range(2021, 2026),
     [{"tanim": "1.5 Hybrid 116", "yakit": "Regular Gasoline"}],
     YAG_TY_YC, [10000, 7500],
     ["M15A-FXE hibrit motor — 0W-16 ideal, 0W-20 alternatif"])

# ─── 22: OPEL CORSA D (eski kasa 2006-2014) ──────────────────────────────────
ekle("Opel", "Corsa D", range(2006, 2015),
     [{"tanim": "1.0 12V 60", "yakit": "Regular Gasoline"},
      {"tanim": "1.2 16V 85", "yakit": "Regular Gasoline"}],
     YAG_OP_B35, [10000, 7000])
ekle("Opel", "Corsa D", range(2006, 2015),
     [{"tanim": "1.4 16V 100", "yakit": "Regular Gasoline"}],
     YAG_OP_B40, [10000, 7000])
ekle("Opel", "Corsa D", range(2006, 2015),
     [{"tanim": "1.3 CDTi 75", "yakit": "Diesel"},
      {"tanim": "1.3 CDTi 95", "yakit": "Diesel"}],
     YAG_OP_D32, [10000, 7000],
     ["1.3 CDTi Z13DTJ — DPF'li versiyonlarda düşük küllü yağ şart"])
ekle("Opel", "Corsa D", range(2006, 2015),
     [{"tanim": "1.7 CDTi 125", "yakit": "Diesel"}],
     YAG_OP_D45, [10000, 7000],
     ["1.7 CDTi Z17DTR — DPF'li, düşük küllü yağ şart"])

# ─── 23: OPEL CROSSLAND ──────────────────────────────────────────────────────
ekle("Opel", "Crossland", range(2017, 2025),
     [{"tanim": "1.2 PureTech 81", "yakit": "Regular Gasoline"},
      {"tanim": "1.2 Turbo 110", "yakit": "Regular Gasoline"},
      {"tanim": "1.2 Turbo 130", "yakit": "Regular Gasoline"}],
     YAG_OP_B40, [10000, 7000],
     ["1.2 PureTech yağ tüketimi yapabilir — seviyeyi düzenli kontrol edin"])
ekle("Opel", "Crossland", range(2017, 2025),
     [{"tanim": "1.5 BlueHDi 102", "yakit": "Diesel"},
      {"tanim": "1.5 BlueHDi 120", "yakit": "Diesel"}],
     YAG_OP_D45, [10000, 7000],
     ["PSA kaynaklı 1.5 dizel — DPF/SCR'li, düşük küllü yağ şart"])

# ─── 24: FORD KUGA ───────────────────────────────────────────────────────────
ekle("Ford", "Kuga", range(2013, 2020),
     [{"tanim": "1.5 EcoBoost 120", "yakit": "Regular Gasoline"},
      {"tanim": "1.5 EcoBoost 150", "yakit": "Regular Gasoline"},
      {"tanim": "1.5 EcoBoost 182", "yakit": "Premium Gasoline"}],
     YAG_FD_B913, [15000, 10000])
ekle("Ford", "Kuga", range(2013, 2020),
     [{"tanim": "2.0 TDCi 150", "yakit": "Diesel"},
      {"tanim": "2.0 TDCi 180", "yakit": "Diesel"}],
     YAG_FD_TDCI, [15000, 10000],
     ["DPF hassas — WSS-M2C913-C/D altı yağ DPF ömrünü kısaltır"])
ekle("Ford", "Kuga", range(2020, 2026),
     [{"tanim": "1.5 EcoBoost 120", "yakit": "Regular Gasoline"},
      {"tanim": "1.5 EcoBoost 150", "yakit": "Regular Gasoline"}],
     YAG_FD_B913, [15000, 10000])
ekle("Ford", "Kuga", range(2020, 2026),
     [{"tanim": "2.5 Duratec FHEV 190", "yakit": "Regular Gasoline"}],
     YAG_FD_960, [10000, 7500],
     ["Hibrit motor — şehir içi yoğun kullanımda değişimi kısaltın"])
ekle("Ford", "Kuga", range(2020, 2026),
     [{"tanim": "2.0 EcoBlue 120", "yakit": "Diesel"},
      {"tanim": "2.0 EcoBlue 150", "yakit": "Diesel"},
      {"tanim": "2.0 EcoBlue 190", "yakit": "Diesel"}],
     YAG_FD_950, [15000, 10000],
     ["EcoBlue DPF/SCR'li — WSS-M2C950-A şart"])

# ─── 25: FORD PUMA ───────────────────────────────────────────────────────────
ekle("Ford", "Puma", range(2019, 2026),
     [{"tanim": "1.0 EcoBoost 95", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 EcoBoost 125", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 EcoBoost 155", "yakit": "Premium Gasoline"}],
     YAG_FD_B913, [15000, 10000],
     ["1.0 EcoBoost'da mHEV versiyonlar aynı yağ standardını kullanır"])

# ─── 26: FORD FİESTA DİZELLER ────────────────────────────────────────────────
ekle("Ford", "Fiesta", range(2002, 2008),
     [{"tanim": "1.4 TDCi 68", "yakit": "Diesel"},
      {"tanim": "1.6 TDCi 90", "yakit": "Diesel"}],
     YAG_FD_TDCI, [10000, 7000])
ekle("Ford", "Fiesta", range(2008, 2018),
     [{"tanim": "1.6 TDCi 90", "yakit": "Diesel"},
      {"tanim": "1.6 TDCi 95", "yakit": "Diesel"}],
     YAG_FD_TDCI, [10000, 7000],
     ["DPF'li versiyonlarda düşük küllü yağ şart"])
ekle("Ford", "Fiesta", range(2017, 2024),
     [{"tanim": "1.5 TDCi 85", "yakit": "Diesel"},
      {"tanim": "1.5 TDCi 120", "yakit": "Diesel"}],
     YAG_FD_TDCI, [10000, 7000],
     ["Mk8 1.5 TDCi — DPF'li, düşük küllü yağ şart"])

# ─── 27: VW T-ROC ────────────────────────────────────────────────────────────
ekle("Volkswagen", "T-Roc", range(2018, 2026),
     [{"tanim": "1.0 TSI 115", "yakit": "Regular Gasoline"},
      {"tanim": "1.5 TSI 150", "yakit": "Regular Gasoline"}],
     YAG_VAG_B, [15000, 10000],
     ["504.00 onaysız yağ uzun ömürlü servis aralığını geçersiz kılar"])
ekle("Volkswagen", "T-Roc", range(2018, 2026),
     [{"tanim": "2.0 TSI 190", "yakit": "Premium Gasoline"}],
     YAG_VAG_B, [15000, 10000])
ekle("Volkswagen", "T-Roc", range(2018, 2026),
     [{"tanim": "2.0 TDI 150", "yakit": "Diesel"}],
     YAG_VAG_D, [15000, 10000],
     ["DPF hassas — 507.00 altı yağ DPF'yi tıkar"])
ekle("Volkswagen", "T-Roc", range(2019, 2022),
     [{"tanim": "1.6 TDI 115", "yakit": "Diesel"}],
     YAG_VAG_D, [15000, 10000],
     ["DPF hassas — 507.00 altı yağ DPF'yi tıkar"])

# ─── 28: VW T-CROSS ──────────────────────────────────────────────────────────
ekle("Volkswagen", "T-Cross", range(2019, 2026),
     [{"tanim": "1.0 TSI 95", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 TSI 110", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 TSI 115", "yakit": "Regular Gasoline"}],
     YAG_VAG_B, [15000, 10000])

# ─── 29: SKODA SCALA ─────────────────────────────────────────────────────────
ekle("Skoda", "Scala", range(2019, 2026),
     [{"tanim": "1.0 TSI 95", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 TSI 110", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 TSI 115", "yakit": "Regular Gasoline"},
      {"tanim": "1.5 TSI 150", "yakit": "Regular Gasoline"}],
     YAG_VAG_B, [15000, 10000])
ekle("Skoda", "Scala", range(2019, 2023),
     [{"tanim": "1.6 TDI 115", "yakit": "Diesel"}],
     YAG_VAG_D, [15000, 10000],
     ["DPF hassas — 507.00 altı yağ DPF'yi tıkar"])

# ─── 30: CITROEN C3 AIRCROSS ─────────────────────────────────────────────────
ekle("Citroen", "C3 Aircross", range(2017, 2026),
     [{"tanim": "1.2 PureTech 82", "yakit": "Regular Gasoline"},
      {"tanim": "1.2 PureTech 110", "yakit": "Regular Gasoline"},
      {"tanim": "1.2 Turbo 130", "yakit": "Regular Gasoline"}],
     YAG_PSA_B, [10000, 7000],
     ["1.2 PureTech kayış-yağ temaslı — yağ seviyesini düzenli kontrol edin"])
ekle("Citroen", "C3 Aircross", range(2018, 2026),
     [{"tanim": "1.5 BlueHDi 100", "yakit": "Diesel"},
      {"tanim": "1.5 BlueHDi 120", "yakit": "Diesel"}],
     YAG_PSA_D, [10000, 7000],
     ["ACEA C2 gerekiyor (C3 değil)"])

# ─── 31: PEUGEOT 301 ─────────────────────────────────────────────────────────
ekle("Peugeot", "301", range(2013, 2023),
     [{"tanim": "1.2 VTi 72", "yakit": "Regular Gasoline"},
      {"tanim": "1.6 VTi 115", "yakit": "Regular Gasoline"}],
     YAG_PSA_B, [10000, 7000])
ekle("Peugeot", "301", range(2013, 2023),
     [{"tanim": "1.6 HDi 92", "yakit": "Diesel"}],
     YAG_PSA_D, [10000, 7000],
     ["1.6 HDi 92 — DPF'siz ama düşük küllü yağ yine önerilir"])
ekle("Peugeot", "301", range(2018, 2023),
     [{"tanim": "1.6 BlueHDi 100", "yakit": "Diesel"}],
     YAG_PSA_D, [10000, 7000],
     ["ACEA C2 gerekiyor (C3 değil)"])

# ─── 32: HONDA CIVIC DİZEL ───────────────────────────────────────────────────
ekle("Honda", "Civic", range(2006, 2012),
     [{"tanim": "2.2 i-CTDi 140", "yakit": "Diesel"}],
     YAG_HON_D22, [10000, 7000],
     ["i-CTDi/i-DTEC dizellerde Honda onaylı 0W-30 şart"])
ekle("Honda", "Civic", range(2013, 2018),
     [{"tanim": "1.6 i-DTEC 120", "yakit": "Diesel"}],
     YAG_HON_D, [10000, 7000],
     ["N16 i-DTEC — DPF'li, düşük küllü yağ şart"])

# ─── 33: SUZUKI SWIFT / VITARA ───────────────────────────────────────────────
ekle("Suzuki", "Swift", range(2010, 2017),
     [{"tanim": "1.2 K12B 94", "yakit": "Regular Gasoline"}],
     YAG_SZ_530, [10000, 7500])
ekle("Suzuki", "Swift", range(2017, 2026),
     [{"tanim": "1.2 DualJet 90", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 Boosterjet 111", "yakit": "Regular Gasoline"},
      {"tanim": "1.4 Boosterjet 129", "yakit": "Regular Gasoline"}],
     YAG_SZ_020, [10000, 7500],
     ["mHEV (SHVS) versiyonlar aynı 0W-20 standardını kullanır"])
ekle("Suzuki", "Vitara", range(2015, 2026),
     [{"tanim": "1.0 Boosterjet 111", "yakit": "Regular Gasoline"},
      {"tanim": "1.4 Boosterjet 140", "yakit": "Regular Gasoline"},
      {"tanim": "1.6 M16A 120", "yakit": "Regular Gasoline"}],
     YAG_SZ_020, [10000, 7500])
ekle("Suzuki", "Vitara", range(2015, 2019),
     [{"tanim": "1.6 DDiS 120", "yakit": "Diesel"}],
     YAG_SZ_D, [10000, 7000],
     ["D13A dizel — DPF'li, düşük küllü yağ şart"])

# ─── 34: JEEP RENEGADE / COMPASS ─────────────────────────────────────────────
ekle("Jeep", "Renegade", range(2015, 2021),
     [{"tanim": "1.4 MultiAir Turbo 140", "yakit": "Regular Gasoline"},
      {"tanim": "1.4 MultiAir Turbo 170", "yakit": "Premium Gasoline"}],
     YAG_JP_B, [15000, 10000])
ekle("Jeep", "Renegade", range(2020, 2026),
     [{"tanim": "1.3 GSE T4 Turbo 150", "yakit": "Regular Gasoline"},
      {"tanim": "1.3 GSE T4 Turbo 180", "yakit": "Premium Gasoline"}],
     YAG_JP_B13, [15000, 10000])
ekle("Jeep", "Renegade", range(2015, 2019),
     [{"tanim": "1.6 MultiJet II 120", "yakit": "Diesel"}],
     YAG_JP_D, [15000, 10000],
     ["MultiJet dizel — DPF'li, 9.55535-S2 şart"])
ekle("Jeep", "Renegade", range(2015, 2022),
     [{"tanim": "2.0 MultiJet 140", "yakit": "Diesel"},
      {"tanim": "2.0 MultiJet 170", "yakit": "Diesel"}],
     YAG_JP_D, [15000, 10000],
     ["4x4 MultiJet — DPF'li, 9.55535-S2 şart"])
ekle("Jeep", "Compass", range(2017, 2021),
     [{"tanim": "1.4 MultiAir Turbo 140", "yakit": "Regular Gasoline"}],
     YAG_JP_B, [15000, 10000])
ekle("Jeep", "Compass", range(2020, 2026),
     [{"tanim": "1.3 GSE T4 Turbo 130", "yakit": "Regular Gasoline"},
      {"tanim": "1.3 GSE T4 Turbo 150", "yakit": "Regular Gasoline"}],
     YAG_JP_B13, [15000, 10000])
ekle("Jeep", "Compass", range(2017, 2021),
     [{"tanim": "1.6 MultiJet II 120", "yakit": "Diesel"}],
     YAG_JP_D, [15000, 10000],
     ["MultiJet dizel — DPF'li, 9.55535-S2 şart"])
ekle("Jeep", "Compass", range(2017, 2022),
     [{"tanim": "2.0 MultiJet 140", "yakit": "Diesel"}],
     YAG_JP_D, [15000, 10000],
     ["4x4 MultiJet — DPF'li, 9.55535-S2 şart"])

# ─── 35: MITSUBISHI L200 / ASX ───────────────────────────────────────────────
ekle("Mitsubishi", "L200", range(2006, 2016),
     [{"tanim": "2.5 DI-D 136", "yakit": "Diesel"},
      {"tanim": "2.5 DI-D 178", "yakit": "Diesel"}],
     YAG_MI_D25, [10000, 7000],
     ["4D56 motor — DPF'li versiyonlarda düşük küllü yağ şart"])
ekle("Mitsubishi", "L200", range(2015, 2026),
     [{"tanim": "2.4 DI-D 154", "yakit": "Diesel"}],
     YAG_MI_D24, [10000, 7000],
     ["4N15 motor — DPF'li, ACEA C2 0W-30 şart"])
ekle("Mitsubishi", "ASX", range(2010, 2025),
     [{"tanim": "1.6 MIVEC 117", "yakit": "Regular Gasoline"},
      {"tanim": "2.0 MIVEC 150", "yakit": "Regular Gasoline"}],
     YAG_MI_B, [10000, 7500])
ekle("Mitsubishi", "ASX", range(2010, 2019),
     [{"tanim": "1.8 DI-D 116", "yakit": "Diesel"}],
     YAG_MI_D18, [10000, 7000],
     ["4N13 dizel — DPF'li, düşük küllü yağ şart"])

# ─── 36: VOLVO XC40 / XC60 ───────────────────────────────────────────────────
ekle("Volvo", "XC40", range(2018, 2026),
     [{"tanim": "2.0 B3 163", "yakit": "Regular Gasoline"},
      {"tanim": "2.0 B4 197", "yakit": "Regular Gasoline"},
      {"tanim": "2.0 T5 247", "yakit": "Premium Gasoline"}],
     YAG_VO_020, [15000, 10000],
     ["Drive-E motorlar — VCC RBS0-2AE 0W-20 şart"])
ekle("Volvo", "XC40", range(2018, 2026),
     [{"tanim": "2.0 D3 150", "yakit": "Diesel"},
      {"tanim": "2.0 D4 190", "yakit": "Diesel"}],
     YAG_VO_020D, [15000, 10000],
     ["Drive-E dizel — DPF/SCR'li, VCC RBS0-2AE 0W-20 şart"])
ekle("Volvo", "XC60", range(2017, 2026),
     [{"tanim": "2.0 T5 250", "yakit": "Premium Gasoline"},
      {"tanim": "2.0 T6 310", "yakit": "Premium Gasoline"},
      {"tanim": "2.0 B4 197", "yakit": "Regular Gasoline"}],
     YAG_VO_020, [15000, 10000],
     ["Drive-E motorlar — VCC RBS0-2AE 0W-20 şart"])
ekle("Volvo", "XC60", range(2017, 2026),
     [{"tanim": "2.0 D3 150", "yakit": "Diesel"},
      {"tanim": "2.0 D4 190", "yakit": "Diesel"}],
     YAG_VO_020D, [15000, 10000],
     ["Drive-E dizel — DPF/SCR'li, VCC RBS0-2AE 0W-20 şart"])
ekle("Volvo", "XC60", range(2013, 2018),
     [{"tanim": "2.0 T5 240", "yakit": "Premium Gasoline"},
      {"tanim": "2.4 D4 163", "yakit": "Diesel"},
      {"tanim": "2.4 D5 215", "yakit": "Diesel"}],
     YAG_VO_530, [15000, 10000],
     ["Eski 5-silindir dizeller — DPF'li, düşük küllü yağ şart"])

# ─── 37: MG ZS (MG4 tam elektrikli → EKLENMEDİ) ──────────────────────────────
ekle("MG", "ZS", range(2017, 2026),
     [{"tanim": "1.5 VTi-Tech 106", "yakit": "Regular Gasoline"},
      {"tanim": "1.3 Turbo 163", "yakit": "Regular Gasoline"}],
     YAG_MG, [10000, 7500])

# ─── 39: CHERY TIGGO (38: BYD Atto 3/Seal tam elektrikli → EKLENMEDİ) ────────
ekle("Chery", "Tiggo 4 Pro", range(2021, 2026),
     [{"tanim": "1.5 TCi 147", "yakit": "Regular Gasoline"}],
     YAG_CHERY, [10000, 7500])
ekle("Chery", "Tiggo 7 Pro", range(2022, 2026),
     [{"tanim": "1.6 TGDI 186", "yakit": "Premium Gasoline"}],
     YAG_CHERY, [10000, 7500])
ekle("Chery", "Tiggo 8 Pro", range(2022, 2026),
     [{"tanim": "1.6 TGDI 186", "yakit": "Premium Gasoline"}],
     YAG_CHERY, [10000, 7500])

# 40: TOGG T10X tam elektrikli → EKLENMEDİ (elektrikli motorun yağı yok)


if __name__ == "__main__":
    main()

# DALGA:944  (yıl-bazlı kayıt sayısı; main() mevcut ID'leri attırır, nihai sayı bundan az olabilir)
