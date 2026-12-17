# -*- coding: utf-8 -*-
"""
VERİ SAĞLAM KONTROLÜ (2026-12-17, Banu kuralı):
   yanlış bilgi asla, eksiklik işaretli, güncelleme tek dosyadan.

Canlıya çıkmadan ÖNCE çalıştırılır:
  python scripts/veri_saglam.py

Kontroller:
  yag_tr.json    — her kayıtta id (tekil), marka, motor, modeller, viskozite,
                   onay, dogrulandi alanı; kaynak anahtarı tanımlı olmalı.
  yag_markalari.json — her üründe urun, viskozite (XW-YY biçimi), onaylar;
                   aynı markada tekrar eden ürün adı olmamalı.

Kural:
  HATA  = eksik/yanlış alan → düzeltilmeden canlıya çıkılmaz (çıkış kodu 1).
  UYARI = doğrulanmamış kayıt sayısı → engellemez, ekranda sayılır.
"""

import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).parent.parent / "data"
VISC_DESEN = re.compile(r"^\d+W-\d+$")

hata = []
uyari = []


def kontrol_tr():
    d = json.loads((DATA / "yag_tr.json").read_text(encoding="utf-8"))
    kaynaklar = set(d.get("kaynaklar", {}).keys())
    gorulen = set()
    for k in d.get("kayitlar", []):
        kid = k.get("id", "")
        if not kid:
            hata.append("yag_tr: id'siz kayıt var")
            continue
        if kid in gorulen:
            hata.append(f"yag_tr: id tekrarı: {kid}")
        gorulen.add(kid)
        if not k.get("marka"):
            hata.append(f"yag_tr[{kid}]: marka boş")
        if not k.get("motor"):
            hata.append(f"yag_tr[{kid}]: motor boş")
        if not k.get("modeller"):
            hata.append(f"yag_tr[{kid}]: modeller boş")
        yag = k.get("yag", {})
        if not yag.get("viskozite"):
            hata.append(f"yag_tr[{kid}]: viskozite boş")
        if not yag.get("onay"):
            hata.append(f"yag_tr[{kid}]: onay boş")
        if "kapasite_litre" in yag and yag["kapasite_litre"] is not None:
            if not (0 < yag["kapasite_litre"] < 20):
                hata.append(f"yag_tr[{kid}]: kapasite şüpheli: {yag['kapasite_litre']}")
        if k.get("kaynak") not in kaynaklar:
            hata.append(f"yag_tr[{kid}]: kaynak tanımsız: {k.get('kaynak')}")
        if not isinstance(k.get("dogrulandi"), bool):
            hata.append(f"yag_tr[{kid}]: dogrulandi alanı yok")
        elif not k["dogrulandi"]:
            uyari.append(f"yag_tr[{kid}]: doğrulanmadı — teyit bekliyor")
    return len(gorulen)


def kontrol_markalar():
    d = json.loads((DATA / "yag_markalari.json").read_text(encoding="utf-8"))
    if not d.get("guncelleme"):
        hata.append("yag_markalari: guncelleme tarihi yok")
    toplam = 0
    for marka, bolum in d.get("markalar", {}).items():
        gorulen = set()
        for u in bolum.get("urunler", []):
            toplam += 1
            ad = u.get("urun", "")
            if not ad:
                hata.append(f"yag_markalari[{marka}]: isimsiz ürün")
                continue
            if ad in gorulen:
                hata.append(f"yag_markalari[{marka}]: ürün tekrarı: {ad}")
            gorulen.add(ad)
            if not VISC_DESEN.match(u.get("viskozite", "")):
                hata.append(f"yag_markalari[{marka}/{ad}]: viskozite biçimi bozuk: {u.get('viskozite')}")
            if not u.get("onaylar"):
                hata.append(f"yag_markalari[{marka}/{ad}]: onaylar boş")
    return toplam


def main():
    n_tr = kontrol_tr()
    n_urun = kontrol_markalar()
    print(f"yag_tr kayıt: {n_tr}, marka ürünü: {n_urun}")
    for u in uyari:
        print(f"UYARI: {u}")
    for h in hata:
        print(f"HATA: {h}")
    if hata:
        print("SONUÇ: SAĞLAM DEĞİL — düzeltilmeden canlıya çıkılmaz.")
        sys.exit(1)
    print("SONUÇ: SAĞLAM.")
    sys.exit(0)


if __name__ == "__main__":
    main()
