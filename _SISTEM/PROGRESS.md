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
- 17:18 GOREV_CLAUDE.md yazildi (Otoyagim arayuz modernizasyonu: elestiri + guzellestirme; veri katmani dokunulmaz, push onaya tabi).
- [x] 3b. UI ELESTIRI + SADELESTIRME (2026-12-17, GOREV_CLAUDE.md): sonuc karti yukari alindi, hero kisaltildi, kucuk yazilar buyutuldu. Yerel onizleme; canli dokunulmadi. Acik: tarayici tiklama testi, Banu onayi.
- 17:37 OrnekVeriEtiketi metni duzeltildi: 'gelistirme/demo' yerine 'ABD ornek verisi' aciklamasi (Banu itirazi uzerine). TR kayitlarinda bu etiket hic cikmaz.
- 17:39 BANU YENİ YASA: örnek veri kullanıcıya asla gösterilmez. lib/data.ts sınır filtresi kondu (ornek_veri:true kayıtlar tüm liste/arama/sayaç dışında). tsc+build temiz. ABD örnek kayıtlar diskte referans kaldı. GOREV_CLAUDE.md'e DATA MANDATE eklendi.
- 17:46 İlk sürüm kapsamı Banu kararı: TÜRKİYE tam ve doğru. Kapsam ölçüldü: 72 TR kayıt (62 doğrulanmış, 10 bekleyen), eksik marka/model listesi çıkarıldı, dalga planı GOREV_CLAUDE.md'e yazıldı.
- 17:50 DALGA 4 (Fiat Egea) tamam: resmi kilavuz PDF (fiat.com.tr, 2016, s.191-193) indirildi ve okundu; 6 kayit dogrulandi=True eklendi (1.4 Fire, 1.6 E.TorQ, 1.4 T-Jet LPG, 1.3 MJT E5/E6, 1.6 MJT). Eski cluboto kaynakli 4 Egea kaydi resmi kilavuzla CELISTI (0W-20 vs kilavuz 0W-30/5W-30) -> kaldirildi. Toplam TR kayit 74. veri_saglam SAGLAM, tsc temiz.
- 18:08 DALGA 6-8: Renault (Taliant/Ardıç/Kangoo III + 4 kayıt katalog hizalaması), Ford (Ranger 2.0/3.0, Tourneo Custom/PHEV resmî kılavuzdan 4 kayıt), VW grubu (14 model-spec kaydı + 2 golf kaydı norm doğrulandı, kapasiteler null). Toplam TR kayıt 95. veri_saglam SAGLAM, tsc+build temiz. Kalan dalgalar: Fiat Doblo/Fiorino/Panda/500, Toyota/Hyundai/Kia, Opel, Peugeot/Citroen, kalan teyitler.
- 19:03 EKİP TURU TAMAM: 4 çocuk ajan (fiat-dalga5, asya-dalga9, avrupa-dalga10, kalan-dalga11) resmî kaynaklarla 49 yeni kayıt betiği yazdı, koordinatör çalıştırdı. Fiat Doblo/Fiorino/Panda/500 (8, dogrulandi), Asya 18+5, Avrupa 18+6, Kalan 6+2. Eski cararac Doblo dup kaldırıldı. TOPLAM TR KAYIT 144 (128 dogrulanmis, 16-17 bekleyen). veri_saglam SAGLAM, tsc+build temiz. Yedek: _SISTEM/yag_tr_yedek_20261217.json.
- 19:10 PUSH OK: commit 6dbe55d main -> otoyagim.vercel.app (Banu okey ile). Claude'un UI degisiklikleri hala yerelde, incelenmeden canliya gitmedi. Canli 200.
- 19:47 KRİTİK TEYİT TURU: Opel Grandland resmi kılavuzla dogrulandi (0W-20, 3.5 L); 10 VW kaydinin normu model kılavuzlarıyla doğrulandı (kapasite üretici yayınlamıyor). 138/144 = %96 tam doğrulanmış; bekleyen 6 (T-Roc x2, Caddy x2, 208 VTI, 308 III — resmî tablo yok, kılavuz servise havale ediyor). package.json'a 'npm run veri-kontrol' eklendi. Commit 92d3a99 push edildi, canlı 200.
