# PROGRESS — YBS (Yağ Bilgi Sistemi)

> **Aktif Adım:** YAYINDA (2026-12-10: GitHub BB-2-ai/dogruyag + https://dogruyag.vercel.app). Marka adı DoğruYağ. Sıradaki: 2b veri genişletme. 3 numara — arayüz modernleştirme KODLANDI (2026-12-10: koyu grafit + altın tema, gerçek araba fotoğraflı hero, cam panel kartlar; sayfa 200, foto 200). Banu onayı alındı (2026-12-10 'harika'). Ada netliği eklendi: hero etiketi 'Oto motor yağı rehberi', sekme başlığı güncellendi.

## Amaç
Araç → model → tavsiye edilen yağ. Kapsam (Banu, 2026-12-09): site yalnız bununla ilgilenir; sanayi, yağ ürünü, fiyat yok. Genişleme = daha fazla araç ve modelin yağ verisi.

## Görev Havuzu (2026-12-09 planı, _SISTEM/AKTIF_ISLER.md ile aynı)

- [x] Next.js 16 + Tailwind kurulumu, temel akış (Marka → Model → Motor)
- [x] 3228 araç verisi (fueleconomy.gov CSV + Avrupa markaları), güncelleme scriptleri
- [x] **1. VERİ:** Türkiye filosu gerçek yağ verisi (üretici kataloglarından) — yag_tr.json 16 kayıt (Renault/Dacia, Fiat Egea, Ford, Hyundai, VW grubu, Togg; kaynak URL + doğrulandı etiketi); lib/tr_data.ts + TrFilo.tsx ana sayfaya bağlandı. **Doğrulandı: build 2026-12-09'da temiz geçti** (TEST_SONUCLARI 2026-12-09 19:48, GEÇTİ).
- [x] 2. VERİ: POMATCH marka-model-motor ağacı; 3228 US aracı Türkiye filosuyla birleştirildi — lib/agac.ts: tek ağaç (21 marka, Togg dahil); motor listesinde TR gerçek kayıtlar önce, US örnek verisi sonra; TR seçilince TrKart (kaynak linkli) açılır; hızlı arama TR kayıtlarını da bulur. Grup çözümlemesi: "Renault / Dacia" ve "VW/Audi/Seat/Skoda" kayıtları gerçek markalara ayrıştırıldı.
- [ ] **2b. VERİ GENİŞLETME (kapsam kararı, 2026-12-09):** eksik marka grubu kalmayıncaya kadar yeni TR yağ kayıtları eklenir:
  - [ ] Toyota / Honda / Suzuki / Nissan (Corolla, Yaris, Civic, Swift, Micra, Qashqai, Hilux...)
  - [ ] Opel / Peugeot / Citroën (Astra, Corsa, 208, 301, C3, C4, Berlingo...)
  - [ ] Kia / Mercedes / BMW (Ceed, Sportage, A-Class, C-Class, Vito, 1.6-2.0 dizel/benzinli...)
  - [ ] Ticari araçlar (Ford Transit, VW Crafter/Transporter, Renault Kangoo/Master, Sprinter...)
- [ ] 3. ARAYÜZ: mevcut iskelet korunarak modernleştirme (tema, kart tasarımı, mobil) — 2026-12-10'da kodlandı; modern-ui-design + hallmark kurallarıyla. Banu onayladı (2026-12-10 'harika'); adım 3 tamam.
- [ ] 4. DOĞRULAMA: her yağ kaydı kaynak dosya:satır ile doğrulanır
- [ ] 5. TEST + KAYIT: her adım sonunda build + kayıt
- [ ] GitHub repo + Vercel deploy (onay sonrası)

---
**Genel İlerleme: %60** (MVP + veri altyapısı bitti; Türkiye verisi ve arayüz yenilemesi sürüyor)
- 2026-12-17 17:15 Sahadan gelen istekler (WhatsApp sesi, Whisper ile döküldü) işlendi: (1) 10 yeni Türkiye motor kaydı tr_dalga3.py ile eklendi (Golf 1.4/2.0 TSI, 0.9 TCe, Corolla 1.33, Tucson 1.6 TGDI/CRDi, Focus 1.6 Ti-VCT, Kuga 1.5, Astra K 1.4, 308 PureTech); hepsi doğrulanmadı etiketli, kapasitesi belirsiz olanlar null. (2) Yağ marka tercihi: lib/yag_markalari.ts (5 marka ürün tablosu) + YagMarkaSecimi bileşeni TrKart'a bağlandı; onay-uyumlu / viskozite-uyumlu ayrımı, uyumsuzda dürüst mesaj. (3) Motor listesinde US kayıtlarına 'ABD örnek verisi' etiketi. Doğrulama: tsc temiz, next build başarılı, matcher testi tsx ile 5 senaryo geçti, dev 3000 ayakta. CANLIYA PUSH EDİLMEDİ — Banu onayı bekliyor.
- 2026-12-17 17:35 Banu kuralı koda sabitlendi: "yanlış bilgi asla, eksiklik işaretli, güncelleme tek dosyadan". Marka ürün tablosu data/yag_markalari.json'a taşındı (kod değişmeden güncellenir). scripts/veri_saglam.py eklendi: id tekrarı, tanımsız kaynak, boş onay, biçim hatası kontrolü; HATA varsa çıkış kodu 1 (canlıya çıkılmaz), doğrulanmamışlar UYARI sayılır. İlk çalıştırmada gerçek hata yakaladı: Togg kaydının tanımsız kaynağı togg_resmi olarak düzeltildi. tsc+build temiz, matcher JSON'dan çalışıyor (28 ürün). Push hâlâ yok — canlı onayı bekliyor.
