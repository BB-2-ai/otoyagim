"""
Eksik araç listesinin İLK 15 kaleminden "Dalga 1" eklemeleri.
Kapsam: Fiat Egea/Tipo, Hyundai i20, Ford Focus dizeller, VW Polo,
Nissan Qashqai, Hyundai Tucson dizeller, Kia Sportage dizeller,
Mercedes A-Serisi, Mercedes C-Serisi, BMW 3 Serisi, Kia Picanto,
Kia Ceed, Hyundai Accent Blue, Fiat Doblo, Renault Kangoo.
Türkiye pazarı motorları önceliklendirildi (dizel ağırlıklı).
Zaten vehicles.json'da olan motorlar main() içindeki ID kontrolüyle atlanır.
"""

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from avrupa_ekle import ekle, main

# ─── ORTAK YAĞ TANIMLARI ──────────────────────────────────────────────────────

# FIAT: 9.55535-S2 (benzinli A3/B4), 9.55535-CR2 (DPF'li dizel C2)
YAG_FIAT_B = {
    "viskozite": "5W-40", "onaylar": ["Fiat 9.55535-S2", "ACEA A3/B4"],
    "onay_aciklamalari": {"Fiat 9.55535-S2": "Fiat benzinli motor standardı.", "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."},
    "kapasite": 3.2,
}
YAG_FIAT_D = {
    "viskozite": "5W-30", "onaylar": ["Fiat 9.55535-CR2", "ACEA C2"],
    "onay_aciklamalari": {"Fiat 9.55535-CR2": "Fiat MultiJet dizel DPF uyumlu standardı.", "ACEA C2": "Düşük küllü Avrupa dizel sınıfı."},
    "kapasite": 3.5,
}

# HYUNDAI / KIA: API SP benzinli, dizel ACEA C2 (DPF)
YAG_HK_B = {
    "viskozite": "5W-30", "onaylar": ["API SP", "ACEA C3"],
    "onay_aciklamalari": {"API SP": "En yeni API benzinli motor standardı.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 3.6,
}
YAG_HK_D = {
    "viskozite": "5W-30", "onaylar": ["API SP", "ACEA C2"],
    "onay_aciklamalari": {"API SP": "En yeni API dizel uyumlu standardı.", "ACEA C2": "DPF'li dizel için düşük küllü yakıt tasarruflu sınıf."},
    "kapasite": 5.0,
}

# FORD: WSS-M2C913-D (TDCi dizel), WSS-M2C917-A (EcoBlue 0W-30)
YAG_FORD_TD = {
    "viskozite": "5W-30", "onaylar": ["Ford WSS-M2C913-D", "ACEA A5/B5"],
    "onay_aciklamalari": {"Ford WSS-M2C913-D": "Ford TDCi dizel motor yağı standardı.", "ACEA A5/B5": "Yakıt tasarruflu Avrupa sınıfı."},
    "kapasite": 4.7,
}
YAG_FORD_EB = {
    "viskozite": "0W-30", "onaylar": ["Ford WSS-M2C917-A", "ACEA C2"],
    "onay_aciklamalari": {"Ford WSS-M2C917-A": "Ford EcoBlue yeni nesil dizel standardı.", "ACEA C2": "DPF uyumlu düşük küllü sınıf."},
    "kapasite": 4.6,
}

# VAG: 504.00 benzinli, 507.00 DPF'li dizel
YAG_VAG_B = {
    "viskozite": "5W-30", "onaylar": ["VW 504.00", "ACEA C3"],
    "onay_aciklamalari": {"VW 504.00": "VAG grubu benzinli motorlar için uzun ömürlü standart.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 4.0,
}
YAG_VAG_D = {
    "viskozite": "5W-30", "onaylar": ["VW 507.00", "ACEA C3"],
    "onay_aciklamalari": {"VW 507.00": "VAG grubu DPF'li dizel motorlar için uzun ömürlü standart.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 4.0,
}

# NISSAN: benzinli API SP, dizel ACEA C4 (Renault kaynaklı dCi motorlar)
YAG_NS_B = {
    "viskozite": "5W-30", "onaylar": ["Nissan API SP", "ACEA A3/B4"],
    "onay_aciklamalari": {"Nissan API SP": "Nissan benzinli motorlar için en yeni API standardı.", "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."},
    "kapasite": 4.3,
}
YAG_NS_D = {
    "viskozite": "5W-30", "onaylar": ["Nissan DPF dizel", "ACEA C4"],
    "onay_aciklamalari": {"Nissan DPF dizel": "Nissan dCi dizel motorlar için DPF uyumlu standart.", "ACEA C4": "Çok düşük küllü Avrupa dizel sınıfı."},
    "kapasite": 4.5,
}

# MERCEDES-BENZ: 229.5 (benzinli), 229.51/229.52 (DPF'li dizel)
YAG_MB_B = {
    "viskozite": "5W-30", "onaylar": ["MB 229.5", "ACEA A3/B4"],
    "onay_aciklamalari": {"MB 229.5": "Mercedes-Benz benzinli motor standardı.", "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."},
    "kapasite": 5.5,
}
YAG_MB_D = {
    "viskozite": "5W-30", "onaylar": ["MB 229.51", "ACEA C3"],
    "onay_aciklamalari": {"MB 229.51": "Mercedes-Benz DPF'li dizel standardı.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 5.5,
}
YAG_MB_YENI = {
    "viskozite": "5W-30", "onaylar": ["MB 229.52", "ACEA C3"],
    "onay_aciklamalari": {"MB 229.52": "Mercedes-Benz 229.51'in güncel nesli; benzinli ve dizel.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 6.0,
}

# BMW: LL-01 (benzinli), LL-04 (DPF'li dizel)
YAG_BMW_B = {
    "viskozite": "5W-30", "onaylar": ["BMW LL-01", "ACEA A3/B4"],
    "onay_aciklamalari": {"BMW LL-01": "BMW Longlife-01 benzinli motor standardı.", "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."},
    "kapasite": 4.5,
}
YAG_BMW_D = {
    "viskozite": "5W-30", "onaylar": ["BMW LL-04", "ACEA C3"],
    "onay_aciklamalari": {"BMW LL-04": "BMW Longlife-04 DPF'li dizel standardı.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 5.2,
}

# RENAULT (Kangoo için): eski benzinli RN0710, dizel RN0720 (C4), yeni TCe için RN17FE
YAG_RN_ESK = {
    "viskozite": "5W-40", "onaylar": ["Renault RN0710", "ACEA A3/B4"],
    "onay_aciklamalari": {"Renault RN0710": "Renault eski nesil motor standardı.", "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."},
    "kapasite": 4.5,
}
YAG_RN_DIZ = {
    "viskozite": "5W-30", "onaylar": ["Renault RN0720", "ACEA C4"],
    "onay_aciklamalari": {"Renault RN0720": "Renault dCi dizel motor standardı.", "ACEA C4": "Düşük küllü Avrupa dizel sınıfı."},
    "kapasite": 4.5,
}
YAG_RN_YENI = {
    "viskozite": "0W-30", "onaylar": ["Renault RN17FE", "ACEA C5"],
    "onay_aciklamalari": {"Renault RN17FE": "Renault yeni nesil yakıt tasarruflu standart.", "ACEA C5": "Çok düşük viskoziteli yakıt tasarruflu sınıf."},
    "kapasite": 4.5,
}

# PSA kaynaklı (yeni Doblo 1.5 BlueHDi)
YAG_PSA_D = {
    "viskozite": "5W-30", "onaylar": ["PSA B71 2290", "ACEA C2"],
    "onay_aciklamalari": {"PSA B71 2290": "PSA BlueHDi dizel DPF/SCR uyumlu standart.", "ACEA C2": "Yakıt tasarruflu düşük küllü Avrupa dizel sınıfı."},
    "kapasite": 4.0,
}

# ─── 1-2. FIAT EGEA / TIPO ────────────────────────────────────────────────────

ekle("Fiat", "Egea", range(2015, 2025),
     [{"tanim": "1.4 Fire 95", "yakit": "Regular Gasoline"}],
     YAG_FIAT_B, [15000, 10000])

ekle("Fiat", "Egea", range(2015, 2025),
     [{"tanim": "1.3 MultiJet 95", "yakit": "Diesel"}],
     YAG_FIAT_D, [15000, 10000], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

ekle("Fiat", "Egea", range(2019, 2025),
     [{"tanim": "1.6 MultiJet 120", "yakit": "Diesel"}],
     YAG_FIAT_D, [15000, 10000], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

ekle("Fiat", "Tipo", range(2016, 2025),
     [{"tanim": "1.4 Fire 95", "yakit": "Regular Gasoline"},
      {"tanim": "1.6 E-TorQ 110", "yakit": "Regular Gasoline"}],
     YAG_FIAT_B, [15000, 10000])

ekle("Fiat", "Tipo", range(2016, 2025),
     [{"tanim": "1.3 MultiJet 95", "yakit": "Diesel"},
      {"tanim": "1.6 MultiJet 120", "yakit": "Diesel"}],
     YAG_FIAT_D, [15000, 10000], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

# ─── 3. HYUNDAI i20 ───────────────────────────────────────────────────────────

ekle("Hyundai", "i20", range(2015, 2020),
     [{"tanim": "1.2 MPI 84", "yakit": "Regular Gasoline"},
      {"tanim": "1.4 MPI 100", "yakit": "Regular Gasoline"},
      {"tanim": "1.1 CRDi 75", "yakit": "Diesel"},
      {"tanim": "1.4 CRDi 90", "yakit": "Diesel"}],
     YAG_HK_D, [10000, 7500])

ekle("Hyundai", "i20", range(2020, 2025),
     [{"tanim": "1.2 MPI 84", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 T-GDI 100", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 T-GDI 120", "yakit": "Regular Gasoline"}],
     YAG_HK_B, [10000, 7500])

# ─── 4. FORD FOCUS (dizeller) ────────────────────────────────────────────────

ekle("Ford", "Focus", range(2015, 2018),
     [{"tanim": "1.5 TDCi 95", "yakit": "Diesel"},
      {"tanim": "1.5 TDCi 120", "yakit": "Diesel"},
      {"tanim": "2.0 TDCi 150", "yakit": "Diesel"}],
     YAG_FORD_TD, [15000, 10000], ["DPF'li dizel — Ford WSS onaylı yağ kullanın"])

ekle("Ford", "Focus", range(2018, 2025),
     [{"tanim": "1.5 EcoBlue 120", "yakit": "Diesel"},
      {"tanim": "1.5 EcoBlue 150", "yakit": "Diesel"}],
     YAG_FORD_EB, [15000, 10000], ["DPF'li dizel — WSS-M2C917-A onaysız yağ DPF'yi bozar"])

# ─── 5. VW POLO ──────────────────────────────────────────────────────────────

ekle("Volkswagen", "Polo", range(2015, 2018),
     [{"tanim": "1.2 TSI 90", "yakit": "Regular Gasoline"},
      {"tanim": "1.2 TSI 110", "yakit": "Regular Gasoline"},
      {"tanim": "1.4 TDI 90", "yakit": "Diesel"}],
     YAG_VAG_D, [15000, 10000])

ekle("Volkswagen", "Polo", range(2018, 2025),
     [{"tanim": "1.0 TSI 80", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 TSI 95", "yakit": "Regular Gasoline"},
      {"tanim": "1.0 TSI 115", "yakit": "Regular Gasoline"},
      {"tanim": "2.0 TSI 200", "yakit": "Premium Gasoline"}],
     YAG_VAG_B, [15000, 10000], ["GTI motoru — 504.00 onaylı yağ şart"])

# ─── 6. NISSAN QASHQAI ───────────────────────────────────────────────────────

ekle("Nissan", "Qashqai", range(2015, 2021),
     [{"tanim": "1.2 DIG-T 115", "yakit": "Regular Gasoline"}],
     YAG_NS_B, [15000, 10000])

ekle("Nissan", "Qashqai", range(2018, 2025),
     [{"tanim": "1.3 DIG-T 140", "yakit": "Regular Gasoline"},
      {"tanim": "1.3 DIG-T 160", "yakit": "Regular Gasoline"}],
     YAG_NS_B, [15000, 10000])

ekle("Nissan", "Qashqai", range(2015, 2022),
     [{"tanim": "1.5 dCi 110", "yakit": "Diesel"},
      {"tanim": "1.6 dCi 130", "yakit": "Diesel"}],
     YAG_NS_D, [15000, 10000], ["DPF'li dizel — ACEA C4 (düşük küllü) kullanın"])

# ─── 7. HYUNDAI TUCSON (dizeller) ────────────────────────────────────────────

ekle("Hyundai", "Tucson", range(2015, 2020),
     [{"tanim": "1.6 CRDi 115", "yakit": "Diesel"},
      {"tanim": "1.6 CRDi 136", "yakit": "Diesel"},
      {"tanim": "2.0 CRDi 185", "yakit": "Diesel"}],
     YAG_HK_D, [10000, 7500], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

ekle("Hyundai", "Tucson", range(2020, 2025),
     [{"tanim": "1.6 CRDi 115 MHEV", "yakit": "Diesel"},
      {"tanim": "1.6 CRDi 136 MHEV", "yakit": "Diesel"}],
     YAG_HK_D, [10000, 7500], ["48V mild-hybrid — düşük küllü ACEA C2 şart"])

# ─── 8. KIA SPORTAGE (dizeller) ──────────────────────────────────────────────

ekle("Kia", "Sportage", range(2016, 2021),
     [{"tanim": "1.7 CRDi 115", "yakit": "Diesel"},
      {"tanim": "2.0 CRDi 185", "yakit": "Diesel"}],
     YAG_HK_D, [10000, 7500], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

ekle("Kia", "Sportage", range(2021, 2025),
     [{"tanim": "1.6 CRDi 115 MHEV", "yakit": "Diesel"},
      {"tanim": "1.6 CRDi 136 MHEV", "yakit": "Diesel"}],
     YAG_HK_D, [10000, 7500], ["48V mild-hybrid — düşük küllü ACEA C2 şart"])

# ─── 9. MERCEDES A-SERİSİ ────────────────────────────────────────────────────

ekle("Mercedes-Benz", "A-Serisi", range(2015, 2018),
     [{"tanim": "A 180 1.6 Turbo 122", "yakit": "Regular Gasoline"}],
     YAG_MB_B, [15000, 10000])

ekle("Mercedes-Benz", "A-Serisi", range(2015, 2018),
     [{"tanim": "A 180 d 1.5 CDI 109", "yakit": "Diesel"},
      {"tanim": "A 200 d 2.1 CDI 136", "yakit": "Diesel"}],
     YAG_MB_D, [15000, 10000], ["DPF'li dizel — MB 229.51 altı yağ DPF'yi bozar"])

ekle("Mercedes-Benz", "A-Serisi", range(2018, 2025),
     [{"tanim": "A 180 1.3 Turbo 136", "yakit": "Regular Gasoline"},
      {"tanim": "A 200 1.3 Turbo 163", "yakit": "Regular Gasoline"},
      {"tanim": "A 250 2.0 Turbo 224", "yakit": "Premium Gasoline"}],
     YAG_MB_YENI, [15000, 10000])

ekle("Mercedes-Benz", "A-Serisi", range(2018, 2025),
     [{"tanim": "A 180 d 1.5 CDI 116", "yakit": "Diesel"},
      {"tanim": "A 200 d 1.5 CDI 150", "yakit": "Diesel"}],
     YAG_MB_YENI, [15000, 10000], ["DPF'li dizel — MB 229.51/229.52 şart"])

# ─── 10. MERCEDES C-SERİSİ ───────────────────────────────────────────────────

ekle("Mercedes-Benz", "C-Serisi", range(2015, 2021),
     [{"tanim": "C 180 1.6 Turbo 156", "yakit": "Regular Gasoline"},
      {"tanim": "C 200 2.0 Turbo 184", "yakit": "Premium Gasoline"}],
     YAG_MB_B, [15000, 10000])

ekle("Mercedes-Benz", "C-Serisi", range(2015, 2021),
     [{"tanim": "C 220 d 2.1 CDI 170", "yakit": "Diesel"},
      {"tanim": "C 250 d 2.1 CDI 204", "yakit": "Diesel"}],
     YAG_MB_D, [15000, 10000], ["DPF'li dizel — MB 229.51 altı yağ DPF'yi bozar"])

ekle("Mercedes-Benz", "C-Serisi", range(2021, 2025),
     [{"tanim": "C 180 1.5 MHEV 170", "yakit": "Regular Gasoline"},
      {"tanim": "C 200 1.5 MHEV 204", "yakit": "Premium Gasoline"},
      {"tanim": "C 220 d 2.0 MHEV 200", "yakit": "Diesel"}],
     YAG_MB_YENI, [15000, 10000], ["48V mild-hybrid — MB 229.52 önerilir"])

# ─── 11. BMW 3 SERİSİ ────────────────────────────────────────────────────────

ekle("BMW", "3 Serisi", range(2015, 2019),
     [{"tanim": "318i 1.5 136", "yakit": "Regular Gasoline"},
      {"tanim": "320i 2.0 184", "yakit": "Premium Gasoline"}],
     YAG_BMW_B, [15000, 10000])

ekle("BMW", "3 Serisi", range(2015, 2019),
     [{"tanim": "318d 2.0 143", "yakit": "Diesel"},
      {"tanim": "320d 2.0 190", "yakit": "Diesel"}],
     YAG_BMW_D, [15000, 10000], ["DPF'li dizel — LL-04 altı yağ DPF'yi bozar"])

ekle("BMW", "3 Serisi", range(2019, 2025),
     [{"tanim": "320i 2.0 184", "yakit": "Premium Gasoline"}],
     YAG_BMW_B, [15000, 10000])

ekle("BMW", "3 Serisi", range(2019, 2025),
     [{"tanim": "318d 2.0 150", "yakit": "Diesel"},
      {"tanim": "320d 2.0 190", "yakit": "Diesel"}],
     YAG_BMW_D, [15000, 10000], ["DPF'li dizel — LL-04 altı yağ DPF'yi bozar"])

# ─── 12. KIA PICANTO ─────────────────────────────────────────────────────────

ekle("Kia", "Picanto", range(2012, 2017),
     [{"tanim": "1.0 MPI 69", "yakit": "Regular Gasoline"}],
     YAG_HK_B, [10000, 7500])

ekle("Kia", "Picanto", range(2017, 2025),
     [{"tanim": "1.0 MPI 67", "yakit": "Regular Gasoline"},
      {"tanim": "1.2 MPI 84", "yakit": "Regular Gasoline"}],
     YAG_HK_B, [10000, 7500])

# ─── 13. KIA CEED ────────────────────────────────────────────────────────────

ekle("Kia", "Ceed", range(2013, 2018),
     [{"tanim": "1.4 CVVT 100", "yakit": "Regular Gasoline"},
      {"tanim": "1.6 GDI 135", "yakit": "Regular Gasoline"},
      {"tanim": "1.6 CRDi 128", "yakit": "Diesel"}],
     YAG_HK_D, [10000, 7500])

ekle("Kia", "Ceed", range(2018, 2025),
     [{"tanim": "1.0 T-GDI 120", "yakit": "Regular Gasoline"},
      {"tanim": "1.4 T-GDI 140", "yakit": "Regular Gasoline"},
      {"tanim": "1.6 CRDi 115", "yakit": "Diesel"},
      {"tanim": "1.6 CRDi 136", "yakit": "Diesel"}],
     YAG_HK_D, [10000, 7500], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

# ─── 14. HYUNDAI ACCENT BLUE ─────────────────────────────────────────────────

ekle("Hyundai", "Accent Blue", range(2012, 2025),
     [{"tanim": "1.4 CVVT 100", "yakit": "Regular Gasoline"},
      {"tanim": "1.6 MPI 123", "yakit": "Regular Gasoline"}],
     YAG_HK_B, [10000, 7500])

ekle("Hyundai", "Accent Blue", range(2012, 2025),
     [{"tanim": "1.6 CRDi 128", "yakit": "Diesel"}],
     YAG_HK_D, [10000, 7500], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

# ─── 15a. FIAT DOBLO ─────────────────────────────────────────────────────────

ekle("Fiat", "Doblo", range(2011, 2025),
     [{"tanim": "1.4 Fire 95", "yakit": "Regular Gasoline"}],
     YAG_FIAT_B, [15000, 10000])

ekle("Fiat", "Doblo", range(2011, 2025),
     [{"tanim": "1.3 MultiJet 90", "yakit": "Diesel"}],
     YAG_FIAT_D, [15000, 10000], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

ekle("Fiat", "Doblo", range(2011, 2021),
     [{"tanim": "1.6 MultiJet 105", "yakit": "Diesel"}],
     YAG_FIAT_D, [15000, 10000], ["DPF'li dizel — düşük küllü ACEA C2 kullanın"])

ekle("Fiat", "Doblo", range(2022, 2025),
     [{"tanim": "1.5 BlueHDi 100", "yakit": "Diesel"}],
     YAG_PSA_D, [15000, 10000], ["PSA kaynaklı motor — PSA B71 2290 onayı gerekir"])

# ─── 15b. RENAULT KANGOO ─────────────────────────────────────────────────────

ekle("Renault", "Kangoo", range(2011, 2022),
     [{"tanim": "1.6 16V 87", "yakit": "Regular Gasoline"}],
     YAG_RN_ESK, [10000, 7000])

ekle("Renault", "Kangoo", range(2011, 2021),
     [{"tanim": "1.5 dCi 75", "yakit": "Diesel"},
      {"tanim": "1.5 dCi 90", "yakit": "Diesel"}],
     YAG_RN_DIZ, [10000, 7000], ["DPF'li dizel — RN0720/ACEA C4 kullanın"])

ekle("Renault", "Kangoo", range(2021, 2025),
     [{"tanim": "1.3 TCe 130", "yakit": "Regular Gasoline"}],
     YAG_RN_YENI, [10000, 7500])

ekle("Renault", "Kangoo", range(2021, 2025),
     [{"tanim": "1.5 Blue dCi 95", "yakit": "Diesel"},
      {"tanim": "1.5 Blue dCi 115", "yakit": "Diesel"}],
     YAG_RN_DIZ, [10000, 7000], ["DPF'li dizel — RN0720/ACEA C4 kullanın"])

if __name__ == "__main__":
    main()

# DALGA:535
