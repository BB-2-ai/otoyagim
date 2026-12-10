"""
fueleconomy.gov'un toplu CSV dosyasından araç listesi çeker,
yağ bilgilerini üretici dokümanlarından tamamlar.

Kullanım:
  python scripts/veri_guncelle.py

Önce çalıştır:
  Invoke-WebRequest -Uri "https://fueleconomy.gov/feg/epadata/vehicles.csv.zip" -OutFile "data/vehicles_fe.zip"
  Expand-Archive data/vehicles_fe.zip -DestinationPath data/ -Force

Çıktı:
  data/vehicles.json  — yağ bilgileriyle zenginleştirilmiş nihai veri
"""

import csv
import json
from pathlib import Path

CSV_DOSYA = Path(__file__).parent.parent / "data" / "vehicles.csv"
CIKTI_DOSYA = Path(__file__).parent.parent / "data" / "vehicles.json"

# Türkiye'de yaygın markalar ve popüler modeller
HEDEF_MARKALAR = {
    "Volkswagen":    ["Golf", "Passat", "Polo", "Tiguan", "Jetta", "T-Roc", "Caddy", "Touareg"],
    "Renault":       ["Megane", "Clio", "Kadjar", "Captur", "Symbol", "Fluence", "Talisman", "Koleos"],
    "Toyota":        ["Corolla", "Yaris", "RAV4", "C-HR", "Camry", "Auris", "Prius", "Hilux"],
    "Ford":          ["Focus", "Fiesta", "Kuga", "EcoSport", "Mondeo", "Puma", "Transit", "Explorer"],
    "Fiat":          ["Egea", "500", "Tipo", "Doblo", "Panda", "Bravo", "Punto"],
    "Hyundai":       ["i20", "i30", "Tucson", "Santa Fe", "Elantra", "Kona", "i10", "Ioniq"],
    "Dacia":         ["Duster", "Sandero", "Logan", "Jogger", "Spring"],
    "Opel":          ["Astra", "Corsa", "Insignia", "Mokka", "Crossland", "Grandland"],
    "Peugeot":       ["208", "308", "2008", "3008", "508", "Partner", "Rifter"],
    "Citroen":       ["C3", "C4", "C5", "Berlingo", "Spacetourer"],
    "BMW":           ["3 Series", "5 Series", "1 Series", "X3", "X5", "2 Series", "X1", "7 Series"],
    "Mercedes-Benz": ["C-Class", "E-Class", "A-Class", "GLC", "GLE", "CLA", "GLA", "S-Class"],
    "Honda":         ["Civic", "CR-V", "Jazz", "HR-V", "Accord"],
    "Kia":           ["Sportage", "Ceed", "Stonic", "Niro", "Sorento", "Picanto", "Rio"],
    "Skoda":         ["Octavia", "Fabia", "Superb", "Karoq", "Kodiaq", "Kamiq"],
    "Seat":          ["Leon", "Ibiza", "Ateca", "Arona", "Tarraco"],
    "Audi":          ["A3", "A4", "A6", "Q3", "Q5", "A1", "Q7"],
    "Nissan":        ["Qashqai", "Juke", "X-Trail", "Micra", "Leaf"],
    "Mitsubishi":    ["ASX", "Outlander", "Eclipse Cross", "L200", "Colt"],
    "Suzuki":        ["Swift", "Vitara", "S-Cross", "Jimny", "Baleno"],
}

YIL_MIN = 2010
YIL_MAX = 2025

# ---------------------------------------------------------------------------
# Yağ bilgisi tablosu — üretici dokümanları ve teknik bültenlerden derlendi.
# ÖRNEK VERİ: servis onayı için üretici kaynaklarını doğrulayın.
# ---------------------------------------------------------------------------
YAG_TABLOSU = [
    # VW/Skoda/Seat/Audi dizel (VAG TDI)
    {
        "eslesen": lambda m, mdl, f, y: m in ("Volkswagen","Skoda","Seat","Audi") and "diesel" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["VW 507.00", "ACEA C3"],
        "onay_aciklamalari": {
            "VW 507.00": "VAG grubu DPF'li dizel motorlar için uzun ömürlü standart. Bu onay olmadan DPF tıkanabilir.",
            "ACEA C3": "Düşük küllü Avrupa dizel/benzinli motor standardı."
        },
        "kapasite_litre": 4.3,
        "degisim_km": {"normal": 15000, "agir_sart": 10000},
        "uyarilar": ["DPF hassas — 507.00 altı yağ DPF'yi tıkar", "Garanti için VW onaylı yağ zorunlu"],
    },
    # VW/Skoda/Seat/Audi benzinli TSI
    {
        "eslesen": lambda m, mdl, f, y: m in ("Volkswagen","Skoda","Seat","Audi") and "gasoline" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["VW 504.00", "ACEA C3"],
        "onay_aciklamalari": {
            "VW 504.00": "VAG grubu benzinli motorlar için uzun ömürlü standart.",
            "ACEA C3": "Düşük küllü Avrupa standardı."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 15000, "agir_sart": 10000},
        "uyarilar": ["504.00 onaysız yağ uzun ömürlü servis aralığını geçersiz kılar"],
    },
    # Toyota hibrit
    {
        "eslesen": lambda m, mdl, f, y: m == "Toyota" and ("hybrid" in mdl.lower() or "prius" in mdl.lower()),
        "viskozite": "0W-20",
        "onaylar": ["Toyota 08880-10705", "API SP", "ILSAC GF-6A"],
        "onay_aciklamalari": {
            "Toyota 08880-10705": "Toyota hibrit motorlar için özel orijinal yağ onayı.",
            "API SP": "En güncel API benzinli motor kalite sınıfı (2020+).",
            "ILSAC GF-6A": "Yakıt tasarruflu Amerikan standardı."
        },
        "kapasite_litre": 4.2,
        "degisim_km": {"normal": 10000, "agir_sart": 7500},
        "uyarilar": ["0W-20'den kalın yağ hibrit verimliliğini düşürür", "CVT'ye standart ATF koymayın"],
    },
    # Toyota benzinli
    {
        "eslesen": lambda m, mdl, f, y: m == "Toyota" and "gasoline" in f.lower(),
        "viskozite": "0W-20",
        "onaylar": ["Toyota 08880-10705", "API SP"],
        "onay_aciklamalari": {
            "Toyota 08880-10705": "Toyota orijinal motor yağı onayı.",
            "API SP": "En güncel API benzinli motor kalite sınıfı."
        },
        "kapasite_litre": 4.2,
        "degisim_km": {"normal": 10000, "agir_sart": 7500},
        "uyarilar": [],
    },
    # Renault benzinli yeni (2019+)
    {
        "eslesen": lambda m, mdl, f, y: m == "Renault" and "gasoline" in f.lower() and y >= 2019,
        "viskozite": "0W-20",
        "onaylar": ["Renault RN17FE", "ACEA C5"],
        "onay_aciklamalari": {
            "Renault RN17FE": "Renault yeni nesil yakıt tasarruflu motor standardı.",
            "ACEA C5": "Çok düşük viskoziteli yakıt tasarruflu Avrupa sınıfı."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 10000, "agir_sart": 7500},
        "uyarilar": ["RN17FE olmayan yağ garanti kapsamını çıkarır"],
    },
    # Renault/Dacia benzinli eski
    {
        "eslesen": lambda m, mdl, f, y: m in ("Renault","Dacia") and "gasoline" in f.lower(),
        "viskozite": "5W-40",
        "onaylar": ["Renault RN0710", "ACEA A3/B4"],
        "onay_aciklamalari": {
            "Renault RN0710": "Renault/Dacia paylaşımlı motor standardı.",
            "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Renault/Dacia dizel
    {
        "eslesen": lambda m, mdl, f, y: m in ("Renault","Dacia") and "diesel" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["Renault RN0720", "ACEA C4"],
        "onay_aciklamalari": {
            "Renault RN0720": "Renault/Dacia dizel motor standardı.",
            "ACEA C4": "Düşük küllü Avrupa dizel sınıfı."
        },
        "kapasite_litre": 4.0,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Ford dizel
    {
        "eslesen": lambda m, mdl, f, y: m == "Ford" and "diesel" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["Ford WSS-M2C948-B1", "ACEA C2/C3"],
        "onay_aciklamalari": {
            "Ford WSS-M2C948-B1": "Ford EcoBlue dizel motor standardı; düşük SAPS içeriği zorunlu.",
            "ACEA C2/C3": "Düşük küllü Avrupa dizel standardı."
        },
        "kapasite_litre": 5.0,
        "degisim_km": {"normal": 20000, "agir_sart": 12000},
        "uyarilar": ["DPF var — WSS-M2C948-B1 onayı olmayan yağ DPF ömrünü kısaltır"],
    },
    # Ford benzinli
    {
        "eslesen": lambda m, mdl, f, y: m == "Ford" and "gasoline" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["Ford WSS-M2C946-B1", "API SN"],
        "onay_aciklamalari": {
            "Ford WSS-M2C946-B1": "Ford EcoBoost turbo benzinli motor standardı.",
            "API SN": "Amerikan benzinli motor kalite sınıfı."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 10000, "agir_sart": 7500},
        "uyarilar": [],
    },
    # Hyundai/Kia benzinli
    {
        "eslesen": lambda m, mdl, f, y: m in ("Hyundai","Kia") and "gasoline" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["Hyundai 00232-19011", "API SN Plus"],
        "onay_aciklamalari": {
            "Hyundai 00232-19011": "Hyundai/Kia GDI ve T-GDI motorlar için onaylı yağ.",
            "API SN Plus": "Yüksek sıcaklık tortu önleyici gelişmiş standart."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Hyundai/Kia dizel
    {
        "eslesen": lambda m, mdl, f, y: m in ("Hyundai","Kia") and "diesel" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["Hyundai 00232-19011", "ACEA C3"],
        "onay_aciklamalari": {
            "Hyundai 00232-19011": "Hyundai/Kia dizel motorlar için onaylı yağ.",
            "ACEA C3": "Düşük küllü Avrupa standardı."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 15000, "agir_sart": 10000},
        "uyarilar": [],
    },
    # BMW dizel
    {
        "eslesen": lambda m, mdl, f, y: m == "BMW" and "diesel" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["BMW Longlife-04", "ACEA C3"],
        "onay_aciklamalari": {
            "BMW Longlife-04": "BMW DPF'li dizel motorlar için uzun ömürlü standart.",
            "ACEA C3": "Düşük küllü Avrupa standardı."
        },
        "kapasite_litre": 5.0,
        "degisim_km": {"normal": 25000, "agir_sart": 15000},
        "uyarilar": ["BMW CBS sistemi değişim zamanını hesaplar; 25.000 km üstüne çıkmayın"],
    },
    # BMW benzinli
    {
        "eslesen": lambda m, mdl, f, y: m == "BMW" and "gasoline" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["BMW Longlife-01 FE", "ACEA C2"],
        "onay_aciklamalari": {
            "BMW Longlife-01 FE": "BMW yakıt tasarruflu benzinli motor standardı.",
            "ACEA C2": "Düşük küllü yakıt tasarruflu sınıf."
        },
        "kapasite_litre": 5.0,
        "degisim_km": {"normal": 20000, "agir_sart": 12000},
        "uyarilar": [],
    },
    # Mercedes dizel
    {
        "eslesen": lambda m, mdl, f, y: m == "Mercedes-Benz" and "diesel" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["MB 229.52", "ACEA C3"],
        "onay_aciklamalari": {
            "MB 229.52": "Mercedes DPF'li dizel motor uzun ömürlü standardı.",
            "ACEA C3": "Düşük küllü Avrupa standardı."
        },
        "kapasite_litre": 6.5,
        "degisim_km": {"normal": 20000, "agir_sart": 12000},
        "uyarilar": ["MB 229.52 olmayan yağ garantiyi geçersiz kılar"],
    },
    # Mercedes benzinli
    {
        "eslesen": lambda m, mdl, f, y: m == "Mercedes-Benz" and "gasoline" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["MB 229.51", "ACEA C3"],
        "onay_aciklamalari": {
            "MB 229.51": "Mercedes benzinli motor uzun ömürlü standardı.",
            "ACEA C3": "Düşük küllü Avrupa standardı."
        },
        "kapasite_litre": 6.0,
        "degisim_km": {"normal": 20000, "agir_sart": 12000},
        "uyarilar": [],
    },
    # Peugeot/Citroen dizel
    {
        "eslesen": lambda m, mdl, f, y: m in ("Peugeot","Citroen") and "diesel" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["PSA B71 2290", "ACEA C2"],
        "onay_aciklamalari": {
            "PSA B71 2290": "PSA BlueHDi dizel DPF/SCR uyumlu standart.",
            "ACEA C2": "Yakıt tasarruflu düşük küllü Avrupa dizel sınıfı."
        },
        "kapasite_litre": 4.0,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": ["ACEA C3 DEĞİL — C2 gerekiyor; fark önemli"],
    },
    # Peugeot/Citroen benzinli
    {
        "eslesen": lambda m, mdl, f, y: m in ("Peugeot","Citroen") and "gasoline" in f.lower(),
        "viskozite": "5W-30",
        "onaylar": ["PSA B71 2300", "ACEA A5/B5"],
        "onay_aciklamalari": {
            "PSA B71 2300": "PSA benzinli motor standardı.",
            "ACEA A5/B5": "Yakıt tasarruflu benzinli/dizel Avrupa sınıfı."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Honda benzinli
    {
        "eslesen": lambda m, mdl, f, y: m == "Honda" and "gasoline" in f.lower(),
        "viskozite": "0W-20",
        "onaylar": ["Honda HTO-06", "API SP"],
        "onay_aciklamalari": {
            "Honda HTO-06": "Honda orijinal motor yağı standardı.",
            "API SP": "En güncel API benzinli motor standardı."
        },
        "kapasite_litre": 3.5,
        "degisim_km": {"normal": 7500, "agir_sart": 5000},
        "uyarilar": ["Turbo VTEC: sıcakken aniden kapatmayın"],
    },
    # Fiat dizel
    {
        "eslesen": lambda m, mdl, f, y: m == "Fiat" and "diesel" in f.lower(),
        "viskozite": "5W-40",
        "onaylar": ["Fiat 9.55535-S3", "ACEA B4"],
        "onay_aciklamalari": {
            "Fiat 9.55535-S3": "Fiat dizel motor tam sentetik standardı.",
            "ACEA B4": "Dizel motor tam sentetik Avrupa standardı."
        },
        "kapasite_litre": 4.0,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Fiat benzinli
    {
        "eslesen": lambda m, mdl, f, y: m == "Fiat" and "gasoline" in f.lower(),
        "viskozite": "5W-40",
        "onaylar": ["Fiat 9.55535-S1", "ACEA A3/B4"],
        "onay_aciklamalari": {
            "Fiat 9.55535-S1": "Fiat benzinli motor tam sentetik standardı.",
            "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı."
        },
        "kapasite_litre": 4.0,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Opel/GM
    {
        "eslesen": lambda m, mdl, f, y: m == "Opel",
        "viskozite": "5W-30",
        "onaylar": ["GM dexos2", "ACEA C3"],
        "onay_aciklamalari": {
            "GM dexos2": "General Motors/Opel lisanslı motor yağı standardı.",
            "ACEA C3": "Düşük küllü Avrupa standardı."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Nissan
    {
        "eslesen": lambda m, mdl, f, y: m == "Nissan",
        "viskozite": "5W-30",
        "onaylar": ["Nissan MS535-H2", "API SN"],
        "onay_aciklamalari": {
            "Nissan MS535-H2": "Nissan motor yağı standart onayı.",
            "API SN": "Amerikan benzinli motor standardı."
        },
        "kapasite_litre": 4.0,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Suzuki
    {
        "eslesen": lambda m, mdl, f, y: m == "Suzuki",
        "viskozite": "5W-30",
        "onaylar": ["Suzuki 99000-22B30", "API SN"],
        "onay_aciklamalari": {
            "Suzuki 99000-22B30": "Suzuki orijinal motor yağı standardı.",
            "API SN": "Amerikan benzinli motor standardı."
        },
        "kapasite_litre": 3.3,
        "degisim_km": {"normal": 7500, "agir_sart": 5000},
        "uyarilar": [],
    },
    # Mitsubishi
    {
        "eslesen": lambda m, mdl, f, y: m == "Mitsubishi",
        "viskozite": "5W-30",
        "onaylar": ["Mitsubishi MZ320283", "API SN"],
        "onay_aciklamalari": {
            "Mitsubishi MZ320283": "Mitsubishi motor yağı standardı.",
            "API SN": "Amerikan benzinli motor standardı."
        },
        "kapasite_litre": 4.0,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
    # Genel fallback
    {
        "eslesen": lambda m, mdl, f, y: True,
        "viskozite": "5W-30",
        "onaylar": ["ACEA A3/B4", "API SN"],
        "onay_aciklamalari": {
            "ACEA A3/B4": "Tam sentetik Avrupa genel motor standardı.",
            "API SN": "Amerikan genel motor standardı."
        },
        "kapasite_litre": 4.5,
        "degisim_km": {"normal": 10000, "agir_sart": 7000},
        "uyarilar": [],
    },
]


def yag_bul(marka, model, yakit, yil):
    for bilgi in YAG_TABLOSU:
        try:
            if bilgi["eslesen"](marka, model, yakit, yil):
                return bilgi
        except Exception:
            continue
    return YAG_TABLOSU[-1]


def model_eslesiyor(api_model, hedef_liste):
    al = api_model.lower()
    for h in hedef_liste:
        if h.lower() in al:
            return True
    return False


def arac_id(marka, model, yil, motor):
    p = f"{marka}-{model}-{yil}-{motor}".lower()
    for c in " /(),&;":
        p = p.replace(c, "-")
    while "--" in p:
        p = p.replace("--", "-")
    return p[:80].strip("-")


def main():
    if not CSV_DOSYA.exists():
        print(f"❌ CSV bulunamadı: {CSV_DOSYA}")
        print("Önce çalıştır:")
        print('  Invoke-WebRequest -Uri "https://fueleconomy.gov/feg/epadata/vehicles.csv.zip" -OutFile "data/vehicles_fe.zip"')
        print("  Expand-Archive data/vehicles_fe.zip -DestinationPath data/ -Force")
        return

    print(f"📂 CSV okunuyor: {CSV_DOSYA}")

    sonuclar = []
    gorulmus = set()
    satir_sayisi = 0
    eslesen = 0

    with open(CSV_DOSYA, encoding="utf-8", errors="replace") as f:
        reader = csv.DictReader(f)
        for row in reader:
            satir_sayisi += 1
            marka = row.get("make", "").strip()
            model = row.get("model", "").strip()
            yil_str = row.get("year", "").strip()
            motor = row.get("eng_dscr", row.get("trany", "")).strip()
            yakit = row.get("fuelType1", "").strip()
            sanziman = row.get("trany", "").strip()
            cekis = row.get("drive", "").strip()

            # Hedef marka kontrolü
            if marka not in HEDEF_MARKALAR:
                continue

            # Yıl filtresi
            try:
                yil = int(yil_str)
            except ValueError:
                continue
            if not (YIL_MIN <= yil <= YIL_MAX):
                continue

            # Hedef model kontrolü
            if not model_eslesiyor(model, HEDEF_MARKALAR[marka]):
                continue

            # Elektrikli araçları atla (yağ gerekmez)
            if any(x in yakit.lower() for x in ["electricity", "electric", "hydrogen"]):
                continue

            # Tekilleştir: aynı marka+model+yıl+yakıt kombinasyonunu bir kez al
            anahtar = f"{marka}|{model}|{yil}|{yakit}"
            if anahtar in gorulmus:
                continue
            gorulmus.add(anahtar)

            yag = yag_bul(marka, model, yakit, yil)

            # Motor tanımı oluştur
            displ = row.get("displ", "").strip()
            cylinders = row.get("cylinders", "").strip()
            motor_tanimi = model
            if displ:
                motor_tanimi += f" {displ}L"
            if cylinders:
                motor_tanimi += f" {cylinders}sil"
            if yakit and yakit not in ("Regular Gasoline", "Premium Gasoline"):
                motor_tanimi += f" ({yakit})"

            kayit = {
                "id": arac_id(marka, model, yil, motor_tanimi),
                "fe_id": row.get("id", ""),
                "marka": marka,
                "model": model,
                "nesil": "",
                "yil_aralik": [yil, yil],
                "motor_kodu": "",
                "motor_tanimi": motor_tanimi,
                "yakit_tipi": yakit,
                "sanziman": sanziman,
                "cekis": cekis,
                "ornek_veri": True,
                "yag": {
                    "viskozite": yag["viskozite"],
                    "onaylar": yag["onaylar"],
                    "onay_aciklamalari": yag["onay_aciklamalari"],
                    "kapasite_litre": yag["kapasite_litre"],
                    "filtre_dahil": True,
                },
                "filtreler": {},
                "diger_sivilar": {},
                "uyarilar": yag.get("uyarilar", []),
                "degisim_km": {
                    **yag["degisim_km"],
                    "not": "Üretici önerisi; ağır şart = kısa mesafe/şehir içi/sık soğuk çalıştırma.",
                },
            }
            sonuclar.append(kayit)
            eslesen += 1

    # Yıla göre sırala (yeni → eski), sonra marka/model
    sonuclar.sort(key=lambda x: (-x["yil_aralik"][0], x["marka"], x["model"]))

    print(f"📊 {satir_sayisi} satır okundu, {eslesen} araç eşleşti.")
    print(f"💾 Kaydediliyor → {CIKTI_DOSYA}")

    with open(CIKTI_DOSYA, "w", encoding="utf-8") as f:
        json.dump(sonuclar, f, ensure_ascii=False, indent=2)

    print(f"✅ Tamamlandı! {len(sonuclar)} araç kaydedildi.")
    print()

    # Marka özeti
    marka_sayac: dict = {}
    for a in sonuclar:
        marka_sayac[a["marka"]] = marka_sayac.get(a["marka"], 0) + 1
    for mk, say in sorted(marka_sayac.items()):
        print(f"  {mk}: {say} araç")

    print()
    print("⚠️  Not: Yağ bilgileri ÖRNEK VERİDİR — üretici dokümanlarıyla doğrulayın.")


if __name__ == "__main__":
    main()
