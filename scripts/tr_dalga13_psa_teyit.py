# -*- coding: utf-8 -*-
"""
DALGA 13 (2026-12-17) — PSA/Opel kritik teyit turu (dalga 10'dan kalan
dogrulandi=False kayıtları için resmî kaynak araması).

SONUÇLAR:
- opel-grandland-1.2-yeni-nesil: RESMÎ KAYNAK BULUNDU. Opel Grandland
  (Grandland B) Kullanım Kılavuzu TÜRKÇE baskı 2026.05
  (public-servicebox.opel.com, OGRANBO2605tr-1; kanıt:
  _SISTEM/kaynak_pdf/opel_grandland_b_2026_tr.pdf), "Motor Sıvıları ve
  Yağlayıcıları" tablosu s.245 (baskı no):
    EB2LTDH2 (1.2 Hybrid 48V): SAE 0W-20, STLA özelliği 955535/01,
    önerilen ürün Quartz FPW01; Kapasiteler: Yağ 3,5 L.
  Not: kılavuzun yağ tablosu yalnız EB2LTDH2 ve EP6LTCHPD motorlarını
  listeliyor; 2021-2023 ilk üretim 1.2 PureTech 130 (EB2ADTS) bu tabloda
  yok (o motor için resmî tablo dalga 10'daki Crossland/Grandland X
  kılavuzlarındadır: Türkiye=ülke grubu 4, B71 2302/B71 2297).
  => dogrulandi=True, kapasite 3,5 L.

- peugeot-208-1.2-vti (EB2F): RESMÎ KAYNAK BULUNAMADI. PSA marka
  e-kılavuzları (208 I dâhil) yağ spesifikasyonunu servis föyüne havale
  ediyor (indirilen kılavuzlarda sadece Total Quartz reklamı var);
  Stellantis'in resmî "Recommended Engine Oils" listesi (Şubat/Temmuz
  2024 güncellemeleri) halka açık bir resmî URL'de yok. dogrulandi=False
  KALDI (secundar: PSA B71 2290 5W-30).

- peugeot-308-3nesil-1.2-puretech: RESMÎ KAYNAK BULUNAMADI. 308 III
  e-kılavuzu (eGuide_p512_ed01-23) ve yeni nesil 3008 P64 kılavuzu
  (eGuide_p64_ed01-24, kontrol edildi) da spesifikasyonu servis föyüne
  havale ediyor. Stellantis'in FPW9.55535/03 (5W-30, tüm EB2xxxx, EB2LTxx
  hariç) yönlendirmesi yalnız secundar kanallardan (MPM Oil vb.)
  doğrulanabiliyor. dogrulandi=False KALDI.

Idempotent: aynı id yoksa hiçbir şey yapmaz. Çalıştırmak kullanıcının
kararıdır.
"""

import json
from pathlib import Path

DOSYA = Path(__file__).parent.parent / "data" / "yag_tr.json"

KAYNAKLAR = {
    "opel_grandland_b_2026_tr": {
        "ad": "Opel Grandland Kullanım Kılavuzu, Türkçe baskı 2026.05 (resmî, OGRANBO2605tr-1) — s.245 Motor Sıvıları ve Yağlayıcıları + Kapasiteler",
        "url": "https://public-servicebox.opel.com/OVddb/OV/tr_TR/Grandland_B/2024_2029/2026_05/manual_user/OGRANBO2605tr-1_online.pdf",
    },
}

GUNCELLEMELER = {
    "opel-grandland-1.2-yeni-nesil": {
        "motor": "1.2 Hybrid 48V (EB2LTDH2, Grandland B; resmî TR kılavuzu yağ tablosunda yalnız bu benzinli motor listeleniyor)",
        "viskozite": "0W-20",
        "onay": "Stellantis 955535/01 / FPW9.55535/01 (önerilen ürün: Quartz FPW01) — resmî TR kılavuzu s.245",
        "kapasite_litre": 3.5,
        "kaynak": "opel_grandland_b_2026_tr",
        "dogrulandi": True,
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

    d["guncelleme"] = "2026-12-17"
    DOSYA.write_text(
        json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"guncellenen={guncel} toplam={len(d['kayitlar'])}")


if __name__ == "__main__":
    main()
