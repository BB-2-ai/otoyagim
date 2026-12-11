"""
Fueleconomy.gov'da bulunmayan Avrupa markalarını (Renault, Dacia, Peugeot,
Citroen, Opel, Skoda, Seat, Dacia) vehicles.json'a ekler.
Veriler üretici dokümanlarından derlendi (örnek veri).
"""

import json
from pathlib import Path

CIKTI = Path(__file__).parent.parent / "data" / "vehicles.json"

AVRUPA_ARACLARI = []

def ekle(marka, model, yillar, motorlar, yag, degisim, uyarilar=None):
    for yil in yillar:
        for motor in motorlar:
            yakit = motor.get("yakit", "Regular Gasoline")
            AVRUPA_ARACLARI.append({
                "id": f"{marka}-{model}-{yil}-{motor['tanim']}".lower()
                      .replace(" ", "-").replace("/", "-").replace("(","").replace(")","")[:80],
                "fe_id": "",
                "marka": marka,
                "model": model,
                "nesil": motor.get("nesil", ""),
                "yil_aralik": [yil, yil],
                "motor_kodu": motor.get("kod", ""),
                "motor_tanimi": motor["tanim"],
                "yakit_tipi": yakit,
                "sanziman": motor.get("sanziman", ""),
                "cekis": motor.get("cekis", "Front-Wheel Drive"),
                "ornek_veri": True,
                "yag": {
                    "viskozite": yag["viskozite"],
                    "onaylar": yag["onaylar"],
                    "onay_aciklamalari": yag["onay_aciklamalari"],
                    "kapasite_litre": yag["kapasite"],
                    "filtre_dahil": True,
                },
                "filtreler": {},
                "diger_sivilar": {},
                "uyarilar": uyarilar or [],
                "degisim_km": {
                    "normal": degisim[0],
                    "agir_sart": degisim[1],
                    "not": "Üretici önerisi; ağır şart = kısa mesafe/şehir içi/sık soğuk çalıştırma.",
                },
            })

# ─── RENAULT ──────────────────────────────────────────────────────────────────
YAG_RN_YENI = {
    "viskozite": "0W-20", "onaylar": ["Renault RN17FE", "ACEA C5"],
    "onay_aciklamalari": {"Renault RN17FE": "Renault yeni nesil yakıt tasarruflu standart.", "ACEA C5": "Çok düşük viskoziteli yakıt tasarruflu sınıf."},
    "kapasite": 4.5,
}
YAG_RN_ESK = {
    "viskozite": "5W-40", "onaylar": ["Renault RN0710", "ACEA A3/B4"],
    "onay_aciklamalari": {"Renault RN0710": "Renault eski nesil motor standardı.", "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."},
    "kapasite": 4.5,
}
YAG_RN_DIZ = {
    "viskozite": "5W-30", "onaylar": ["Renault RN0720", "ACEA C4"],
    "onay_aciklamalari": {"Renault RN0720": "Renault dizel motor standardı.", "ACEA C4": "Düşük küllü Avrupa dizel sınıfı."},
    "kapasite": 4.0,
}

ekle("Renault","Clio",range(2019,2025),
     [{"tanim":"1.0 TCe 90","yakit":"Regular Gasoline"},{"tanim":"1.3 TCe 130","yakit":"Regular Gasoline"},{"tanim":"1.6 Hybrid 140","yakit":"Regular Gasoline"}],
     YAG_RN_YENI,[10000,7500],["RN17FE olmayan yağ garanti kapsamını çıkarır"])
ekle("Renault","Clio",range(2015,2019),
     [{"tanim":"0.9 TCe 90","yakit":"Regular Gasoline"},{"tanim":"1.2 TCe 120","yakit":"Regular Gasoline"},{"tanim":"1.5 dCi 90","yakit":"Diesel"}],
     YAG_RN_ESK,[10000,7000])
ekle("Renault","Clio",range(2015,2020),
     [{"tanim":"1.5 dCi 75","yakit":"Diesel"},{"tanim":"1.5 dCi 90","yakit":"Diesel"}],
     YAG_RN_DIZ,[10000,7000])

ekle("Renault","Megane",range(2016,2025),
     [{"tanim":"1.3 TCe 115","yakit":"Regular Gasoline"},{"tanim":"1.3 TCe 140","yakit":"Regular Gasoline"},{"tanim":"1.3 TCe 160","yakit":"Regular Gasoline"}],
     YAG_RN_YENI,[10000,7500])
ekle("Renault","Megane",range(2016,2024),
     [{"tanim":"1.5 dCi 95","yakit":"Diesel"},{"tanim":"1.5 dCi 110","yakit":"Diesel"},{"tanim":"1.6 dCi 130","yakit":"Diesel"}],
     YAG_RN_DIZ,[10000,7000])

ekle("Renault","Kadjar",range(2015,2022),
     [{"tanim":"1.2 TCe 130","yakit":"Regular Gasoline"},{"tanim":"1.3 TCe 140","yakit":"Regular Gasoline"}],
     YAG_RN_ESK,[10000,7500])
ekle("Renault","Kadjar",range(2015,2022),
     [{"tanim":"1.5 dCi 110","yakit":"Diesel"},{"tanim":"1.6 dCi 130","yakit":"Diesel"}],
     YAG_RN_DIZ,[10000,7000])

ekle("Renault","Captur",range(2019,2025),
     [{"tanim":"1.0 TCe 100","yakit":"Regular Gasoline"},{"tanim":"1.3 TCe 130","yakit":"Regular Gasoline"},{"tanim":"1.6 E-Tech Hybrid","yakit":"Regular Gasoline"}],
     YAG_RN_YENI,[10000,7500])

ekle("Renault","Talisman",range(2016,2023),
     [{"tanim":"1.3 TCe 140","yakit":"Regular Gasoline"},{"tanim":"1.8 TCe 225","yakit":"Regular Gasoline"},{"tanim":"1.5 dCi 110","yakit":"Diesel"},{"tanim":"1.6 dCi 130","yakit":"Diesel"}],
     YAG_RN_YENI,[10000,7500])

ekle("Renault","Koleos",range(2017,2024),
     [{"tanim":"1.3 TCe 160","yakit":"Regular Gasoline"},{"tanim":"1.6 dCi 130","yakit":"Diesel"},{"tanim":"2.0 dCi 175","yakit":"Diesel"}],
     YAG_RN_YENI,[10000,7500])

ekle("Renault","Latitude",range(2010,2016),
     [{"tanim":"2.0 16V 139","yakit":"Regular Gasoline"}],
     YAG_RN_ESK,[10000,7000])
ekle("Renault","Latitude",range(2010,2016),
     [{"tanim":"1.5 dCi 110","yakit":"Diesel"},{"tanim":"2.0 dCi 150","yakit":"Diesel"}],
     YAG_RN_DIZ,[10000,7000])

# ─── DACIA ────────────────────────────────────────────────────────────────────
YAG_DA = {
    "viskozite": "5W-40", "onaylar": ["Renault RN0710", "ACEA A3/B4"],
    "onay_aciklamalari": {"Renault RN0710": "Dacia/Renault paylaşımlı motor standardı.", "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."},
    "kapasite": 4.0,
}

ekle("Dacia","Duster",range(2010,2025),
     [{"tanim":"1.0 TCe 90","yakit":"Regular Gasoline"},{"tanim":"1.3 TCe 130","yakit":"Regular Gasoline"},{"tanim":"1.5 dCi 90","yakit":"Diesel"},{"tanim":"1.5 Blue dCi 115","yakit":"Diesel"}],
     YAG_DA,[10000,7000])
ekle("Dacia","Sandero",range(2013,2025),
     [{"tanim":"0.9 TCe 90","yakit":"Regular Gasoline"},{"tanim":"1.0 SCe 65","yakit":"Regular Gasoline"},{"tanim":"1.0 TCe 90","yakit":"Regular Gasoline"},{"tanim":"1.5 dCi 75","yakit":"Diesel"}],
     YAG_DA,[10000,7000])
ekle("Dacia","Logan",range(2013,2025),
     [{"tanim":"0.9 TCe 90","yakit":"Regular Gasoline"},{"tanim":"1.0 SCe 65","yakit":"Regular Gasoline"},{"tanim":"1.5 dCi 75","yakit":"Diesel"},{"tanim":"1.5 dCi 90","yakit":"Diesel"}],
     YAG_DA,[10000,7000])
ekle("Dacia","Jogger",range(2022,2025),
     [{"tanim":"1.0 TCe 100","yakit":"Regular Gasoline"},{"tanim":"1.0 TCe 100 ECO-G","yakit":"Regular Gasoline"},{"tanim":"1.6 Hybrid 140","yakit":"Regular Gasoline"}],
     YAG_DA,[10000,7000])

# ─── PEUGEOT ──────────────────────────────────────────────────────────────────
YAG_PSA_B = {
    "viskozite": "5W-30", "onaylar": ["PSA B71 2300", "ACEA A5/B5"],
    "onay_aciklamalari": {"PSA B71 2300": "PSA benzinli motor standardı.", "ACEA A5/B5": "Yakıt tasarruflu Avrupa sınıfı."},
    "kapasite": 4.5,
}
YAG_PSA_D = {
    "viskozite": "5W-30", "onaylar": ["PSA B71 2290", "ACEA C2"],
    "onay_aciklamalari": {"PSA B71 2290": "PSA BlueHDi dizel DPF/SCR uyumlu standart.", "ACEA C2": "Yakıt tasarruflu düşük küllü Avrupa dizel sınıfı."},
    "kapasite": 4.0,
}

ekle("Peugeot","208",range(2015,2025),
     [{"tanim":"1.2 PureTech 75","yakit":"Regular Gasoline"},{"tanim":"1.2 PureTech 100","yakit":"Regular Gasoline"},{"tanim":"1.2 PureTech 130","yakit":"Regular Gasoline"}],
     YAG_PSA_B,[10000,7000])
ekle("Peugeot","208",range(2015,2024),
     [{"tanim":"1.5 BlueHDi 75","yakit":"Diesel"},{"tanim":"1.5 BlueHDi 100","yakit":"Diesel"}],
     YAG_PSA_D,[10000,7000],["ACEA C2 gerekiyor (C3 değil)"])
ekle("Peugeot","308",range(2015,2025),
     [{"tanim":"1.2 PureTech 110","yakit":"Regular Gasoline"},{"tanim":"1.2 PureTech 130","yakit":"Regular Gasoline"},{"tanim":"1.6 THP 205","yakit":"Premium Gasoline"}],
     YAG_PSA_B,[10000,7000])
ekle("Peugeot","308",range(2015,2024),
     [{"tanim":"1.5 BlueHDi 100","yakit":"Diesel"},{"tanim":"1.6 BlueHDi 120","yakit":"Diesel"},{"tanim":"2.0 BlueHDi 150","yakit":"Diesel"}],
     YAG_PSA_D,[10000,7000],["ACEA C2 gerekiyor (C3 değil)"])
ekle("Peugeot","2008",range(2013,2025),
     [{"tanim":"1.2 PureTech 100","yakit":"Regular Gasoline"},{"tanim":"1.2 PureTech 130","yakit":"Regular Gasoline"}],
     YAG_PSA_B,[10000,7000])
ekle("Peugeot","2008",range(2013,2024),
     [{"tanim":"1.5 BlueHDi 100","yakit":"Diesel"},{"tanim":"1.6 BlueHDi 100","yakit":"Diesel"}],
     YAG_PSA_D,[10000,7000])
ekle("Peugeot","3008",range(2017,2025),
     [{"tanim":"1.2 PureTech 130","yakit":"Regular Gasoline"},{"tanim":"1.6 PureTech 180","yakit":"Premium Gasoline"},{"tanim":"1.6 Hybrid 225","yakit":"Regular Gasoline"}],
     YAG_PSA_B,[10000,7000])
ekle("Peugeot","3008",range(2017,2024),
     [{"tanim":"1.5 BlueHDi 130","yakit":"Diesel"},{"tanim":"2.0 BlueHDi 150","yakit":"Diesel"},{"tanim":"2.0 BlueHDi 180","yakit":"Diesel"}],
     YAG_PSA_D,[10000,7000])
ekle("Peugeot","508",range(2018,2024),
     [{"tanim":"1.6 PureTech 180","yakit":"Premium Gasoline"},{"tanim":"1.6 PureTech 225","yakit":"Premium Gasoline"},{"tanim":"1.6 Hybrid 225","yakit":"Regular Gasoline"}],
     YAG_PSA_B,[10000,7000])
ekle("Peugeot","508",range(2018,2024),
     [{"tanim":"1.5 BlueHDi 130","yakit":"Diesel"},{"tanim":"2.0 BlueHDi 160","yakit":"Diesel"},{"tanim":"2.0 BlueHDi 180","yakit":"Diesel"}],
     YAG_PSA_D,[10000,7000])

# ─── CITROEN ──────────────────────────────────────────────────────────────────
ekle("Citroen","C3",range(2017,2025),
     [{"tanim":"1.2 PureTech 83","yakit":"Regular Gasoline"},{"tanim":"1.2 PureTech 110","yakit":"Regular Gasoline"}],
     YAG_PSA_B,[10000,7000])
ekle("Citroen","C3",range(2017,2024),
     [{"tanim":"1.5 BlueHDi 75","yakit":"Diesel"},{"tanim":"1.5 BlueHDi 100","yakit":"Diesel"}],
     YAG_PSA_D,[10000,7000])
ekle("Citroen","C4",range(2020,2025),
     [{"tanim":"1.2 PureTech 100","yakit":"Regular Gasoline"},{"tanim":"1.2 PureTech 130","yakit":"Regular Gasoline"},{"tanim":"ë-C4 Electric","yakit":"Electricity"}],
     YAG_PSA_B,[10000,7000])
ekle("Citroen","C5 Aircross",range(2018,2025),
     [{"tanim":"1.2 PureTech 130","yakit":"Regular Gasoline"},{"tanim":"1.6 PureTech 180","yakit":"Premium Gasoline"},{"tanim":"1.6 Hybrid 225","yakit":"Regular Gasoline"}],
     YAG_PSA_B,[10000,7000])
ekle("Citroen","C5 Aircross",range(2018,2024),
     [{"tanim":"1.5 BlueHDi 130","yakit":"Diesel"},{"tanim":"2.0 BlueHDi 150","yakit":"Diesel"},{"tanim":"2.0 BlueHDi 180","yakit":"Diesel"}],
     YAG_PSA_D,[10000,7000])
ekle("Citroen","Berlingo",range(2018,2025),
     [{"tanim":"1.2 PureTech 110","yakit":"Regular Gasoline"},{"tanim":"1.5 BlueHDi 100","yakit":"Diesel"},{"tanim":"1.5 BlueHDi 130","yakit":"Diesel"}],
     YAG_PSA_B,[10000,7000])

# ─── OPEL ─────────────────────────────────────────────────────────────────────
YAG_OPEL = {
    "viskozite": "5W-30", "onaylar": ["GM dexos2", "ACEA C3"],
    "onay_aciklamalari": {"GM dexos2": "General Motors/Opel lisanslı motor yağı standardı.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 4.5,
}

ekle("Opel","Astra",range(2015,2025),
     [{"tanim":"1.0 Turbo 105","yakit":"Regular Gasoline"},{"tanim":"1.2 Turbo 110","yakit":"Regular Gasoline"},{"tanim":"1.4 Turbo 150","yakit":"Regular Gasoline"},{"tanim":"1.5 CDTi 105","yakit":"Diesel"},{"tanim":"1.6 CDTi 110","yakit":"Diesel"}],
     YAG_OPEL,[10000,7000])
ekle("Opel","Corsa",range(2019,2025),
     [{"tanim":"1.2 PureTech 75","yakit":"Regular Gasoline"},{"tanim":"1.2 PureTech 100","yakit":"Regular Gasoline"},{"tanim":"1.2 Turbo 130","yakit":"Regular Gasoline"},{"tanim":"1.5 CDTi 102","yakit":"Diesel"}],
     YAG_OPEL,[10000,7000])
ekle("Opel","Insignia",range(2017,2025),
     [{"tanim":"1.5 Turbo 140","yakit":"Regular Gasoline"},{"tanim":"2.0 Turbo 200","yakit":"Premium Gasoline"},{"tanim":"1.6 CDTi 110","yakit":"Diesel"},{"tanim":"2.0 CDTi 170","yakit":"Diesel"}],
     YAG_OPEL,[10000,7000])
ekle("Opel","Mokka",range(2020,2025),
     [{"tanim":"1.2 PureTech 100","yakit":"Regular Gasoline"},{"tanim":"1.2 Turbo 130","yakit":"Regular Gasoline"},{"tanim":"1.5 CDTi 110","yakit":"Diesel"}],
     YAG_OPEL,[10000,7000])
ekle("Opel","Grandland",range(2017,2025),
     [{"tanim":"1.2 PureTech 130","yakit":"Regular Gasoline"},{"tanim":"1.6 PureTech 180","yakit":"Premium Gasoline"},{"tanim":"1.5 BlueHDi 130","yakit":"Diesel"},{"tanim":"2.0 BlueHDi 177","yakit":"Diesel"}],
     YAG_OPEL,[10000,7000])

# ─── SKODA ────────────────────────────────────────────────────────────────────
YAG_VAG_B = {
    "viskozite": "5W-30", "onaylar": ["VW 504.00", "ACEA C3"],
    "onay_aciklamalari": {"VW 504.00": "VAG grubu benzinli motorlar için uzun ömürlü standart.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 4.5,
}
YAG_VAG_D = {
    "viskozite": "5W-30", "onaylar": ["VW 507.00", "ACEA C3"],
    "onay_aciklamalari": {"VW 507.00": "VAG grubu DPF'li dizel motorlar için uzun ömürlü standart.", "ACEA C3": "Düşük küllü Avrupa standardı."},
    "kapasite": 4.3,
}

ekle("Skoda","Octavia",range(2013,2025),
     [{"tanim":"1.0 TSI 110","yakit":"Regular Gasoline"},{"tanim":"1.5 TSI 150","yakit":"Regular Gasoline"},{"tanim":"2.0 TSI 190","yakit":"Premium Gasoline"}],
     YAG_VAG_B,[15000,10000],["504.00 onaysız yağ uzun ömürlü servis aralığını geçersiz kılar"])
ekle("Skoda","Octavia",range(2013,2024),
     [{"tanim":"1.6 TDI 115","yakit":"Diesel"},{"tanim":"2.0 TDI 150","yakit":"Diesel"},{"tanim":"2.0 TDI 184","yakit":"Diesel"}],
     YAG_VAG_D,[15000,10000],["DPF hassas — 507.00 altı yağ DPF'yi tıkar"])
ekle("Skoda","Fabia",range(2015,2025),
     [{"tanim":"1.0 MPI 65","yakit":"Regular Gasoline"},{"tanim":"1.0 TSI 95","yakit":"Regular Gasoline"},{"tanim":"1.0 TSI 110","yakit":"Regular Gasoline"}],
     YAG_VAG_B,[15000,10000])
ekle("Skoda","Superb",range(2015,2025),
     [{"tanim":"1.5 TSI 150","yakit":"Regular Gasoline"},{"tanim":"2.0 TSI 190","yakit":"Premium Gasoline"},{"tanim":"1.6 TDI 120","yakit":"Diesel"},{"tanim":"2.0 TDI 150","yakit":"Diesel"},{"tanim":"2.0 TDI 190","yakit":"Diesel"}],
     YAG_VAG_B,[15000,10000])
ekle("Skoda","Karoq",range(2017,2025),
     [{"tanim":"1.0 TSI 115","yakit":"Regular Gasoline"},{"tanim":"1.5 TSI 150","yakit":"Regular Gasoline"},{"tanim":"2.0 TDI 115","yakit":"Diesel"},{"tanim":"2.0 TDI 150","yakit":"Diesel"}],
     YAG_VAG_B,[15000,10000])
ekle("Skoda","Kodiaq",range(2017,2025),
     [{"tanim":"1.5 TSI 150","yakit":"Regular Gasoline"},{"tanim":"2.0 TSI 190","yakit":"Premium Gasoline"},{"tanim":"2.0 TDI 150","yakit":"Diesel"},{"tanim":"2.0 TDI 190","yakit":"Diesel"}],
     YAG_VAG_B,[15000,10000])
ekle("Skoda","Kamiq",range(2019,2025),
     [{"tanim":"1.0 TSI 95","yakit":"Regular Gasoline"},{"tanim":"1.0 TSI 115","yakit":"Regular Gasoline"},{"tanim":"1.5 TSI 150","yakit":"Regular Gasoline"}],
     YAG_VAG_B,[15000,10000])

# ─── SEAT ─────────────────────────────────────────────────────────────────────
ekle("Seat","Leon",range(2013,2025),
     [{"tanim":"1.0 TSI 110","yakit":"Regular Gasoline"},{"tanim":"1.5 TSI 130","yakit":"Regular Gasoline"},{"tanim":"2.0 TSI 190","yakit":"Premium Gasoline"},{"tanim":"1.6 TDI 115","yakit":"Diesel"},{"tanim":"2.0 TDI 150","yakit":"Diesel"}],
     YAG_VAG_B,[15000,10000])
ekle("Seat","Ibiza",range(2017,2025),
     [{"tanim":"1.0 MPI 65","yakit":"Regular Gasoline"},{"tanim":"1.0 TSI 95","yakit":"Regular Gasoline"},{"tanim":"1.0 TSI 115","yakit":"Regular Gasoline"},{"tanim":"1.5 TSI 150","yakit":"Regular Gasoline"}],
     YAG_VAG_B,[15000,10000])
ekle("Seat","Ateca",range(2016,2025),
     [{"tanim":"1.0 TSI 115","yakit":"Regular Gasoline"},{"tanim":"1.5 TSI 150","yakit":"Regular Gasoline"},{"tanim":"2.0 TSI 190","yakit":"Premium Gasoline"},{"tanim":"1.6 TDI 115","yakit":"Diesel"},{"tanim":"2.0 TDI 150","yakit":"Diesel"}],
     YAG_VAG_B,[15000,10000])
ekle("Seat","Arona",range(2017,2025),
     [{"tanim":"1.0 TSI 95","yakit":"Regular Gasoline"},{"tanim":"1.0 TSI 110","yakit":"Regular Gasoline"},{"tanim":"1.5 TSI 150","yakit":"Regular Gasoline"}],
     YAG_VAG_B,[15000,10000])


def main():
    # Elektrikli araçları filtrele
    araclar = [a for a in AVRUPA_ARACLARI if "lectricit" not in a.get("yakit_tipi","").lower()]

    if not CIKTI.exists():
        mevcut = []
    else:
        with open(CIKTI, encoding="utf-8") as f:
            mevcut = json.load(f)

    # Mevcut ID'leri topla
    mevcut_idler = {a["id"] for a in mevcut}

    yeni = [a for a in araclar if a["id"] not in mevcut_idler]
    mevcut.extend(yeni)

    # Yıla göre sırala (yeni → eski), sonra marka/model
    mevcut.sort(key=lambda x: (-x["yil_aralik"][0], x["marka"], x["model"]))

    with open(CIKTI, "w", encoding="utf-8") as f:
        json.dump(mevcut, f, ensure_ascii=False, indent=2)

    marka_sayac: dict = {}
    for a in yeni:
        marka_sayac[a["marka"]] = marka_sayac.get(a["marka"], 0) + 1

    print(f"✅ {len(yeni)} Avrupa aracı eklendi (toplam: {len(mevcut)})")
    for mk, say in sorted(marka_sayac.items()):
        print(f"  {mk}: {say} araç")


if __name__ == "__main__":
    main()
