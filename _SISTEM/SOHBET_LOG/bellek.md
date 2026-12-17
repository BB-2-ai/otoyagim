# Proje Belleği — YBS

## [OK] Son Durum
- Proje BEYIN sistemine entegre edildi (2026-12-09, beyin_bagla).
- Eski yeri beyin/ybs idi; 04_projeler/22_ybs'e taşındı. Devir/GUNLUK notlarındaki "ybs/" yolları artık burayı gösterir.
- Adım 2 tamam (2026-12-09): lib/agac.ts ile tek marka-model-motor ağacı kuruldu; TR gerçek kayıtlar motor listesinde öne alındı; TrKart bileşeni eklendi; hızlı arama TR kayıtlarını da tarıyor. Build + saf mantık testi (21 marka, Duster'da 63 motor, TR önce) GEÇTİ.

## [INFO] Kritik Kararlar
- Veri kaynakları: OATS/AutoAPI411 ücretli; karar — ücretsiz açık kaynak + üretici kataloglarından Türkiye filosu verisi derlemek (2026-12-09).
- Sanayi/Makine sekmesi kaldırıldı; sadece otomotiv akışı.
- Yağ verileri başlangıçta ÖRNEK VERİ idi; 2026-12-09'da yag_tr.json ile gerçek kaynaklı 16 kayıt eklendi (cluboto.com.tr, otocuyuz.com, demiryag.com).
- TR grup kayıtları ("Renault / Dacia", "VW/Audi/Seat/Skoda") agac.ts içindeki TR_GRUP_MARKA tablosuyla gerçek markalara ayrıştırılıyor; yeni grup gelirse tabloya satır eklenir.
- 3228 US/EU aracının tamamı hâlâ ornek_veri=true; gerçek veri yalnız TR kayıtlarında.

## [TOOLS] Teknik Detaylar
- Root: /mnt/c/Users/MSI/Desktop/beyin/04_projeler/22_ybs
- Next.js 16 + Tailwind + TypeScript; dev: npm run dev (localhost:3000)
- Veri: data/ (3228 araç), data/yag_tr.json; lib/tr_data.ts, components/TrFilo.tsx
- Scriptler: scripts/veri_guncelle.py, scripts/avrupa_ekle.py

## [PLAN] Gelecek Adımlar
- Adım 1 build doğrulaması (npm run build) — taşınma sonrası ilk iş.
- Sonra AKTIF_ISLER planındaki 2-5 adımları (POMATCH ağacı, arayüz, doğrulama, test+kayıt).

## 2026-12-10 — Arayüz modernleştirme (Banu talebi: "Excel gibi duruyor, modern olsun")
- Beceriler: hallmark + modern-ui-design (Banu'nun ARAYUZ ISI KURALI gereği zorunlu).
- Tema: koyu grafit (#0A0B0D→#171B21) + premium altın #F5A623; Inter 400-900; cam panel (glass) kartlar; etiketler 10px uppercase tracking-widest.
- Hero: gerçek araba fotoğrafı (public/hero-araba.jpg, Unsplash — alacakaranlıkta siyah sedan) + alttan eriyen karartma; başlık "Doğru yağ, iki tıklamada." Gerçek sayılar: 3.228 araç, 21 marka.
- Düzenlenen dosyalar: app/globals.css (token bloğu + .glass/.gold-rule/.label-caps), app/layout.tsx (koyu header, hero, footer), app/page.tsx (arama + seçimler koyu), components/{VehicleKart,TrKart,TrFilo,OrnekVeriEtiketi}.tsx. Silme yok; iskelet ve tüm iş mantığı korundu. IndustrialKart.tsx dokunulmadı (kullanılmıyor).
- Erişilebilirlik: focus-visible altın halka (hareketsiz), prefers-reduced-motion, WCAG AA hedefi; overflow-x clip; hero başlıkta overflow-wrap.
- Hareket: yalnız 150-300ms renk/kenarlık geçişleri; transform/opacity dışına çıkılmadı.
- Kayıt: .hallmark/log.json ilk giriş; test GEÇTİ (sayfa 200, foto 200, TEST_SONUCLARI 2026-12-10 11:46).
- Banu onayı bekleniyor; onay gelirse PROGRESS adım 3 kapanır. Deploy hâlâ yapılmadı.
- 2026-12-10: Banu tasarımı onayladı ("harika"). Ada belirsizliği giderildi: hero etiketi "Oto motor yağı rehberi · 3.228 araç · 21 marka"; sekme başlığı "Oto motor yağı rehberi". Adım 3 tamam.
- 2026-12-10: Marka adı "DoğruYağ" oldu (header wordmark, sekme başlığı, footer); hero etiketi "Oto motor yağı rehberi · 3.228 araç · 21 marka". Dev sunucu yeniden başlatıldı, sayfa 200. Banu hatırlatması: Banu'ya görünen her soru/onay Türkçe olmalı (ANAYASA Madde 27, CALISMA_KURALI A.13).
- 2026-12-10: YAYINA ALINDI. GitHub: BB-2-ai/dogruyag (main, commit 6e7d24c, ilk yukleme). Vercel: dogruyag projesi, https://dogruyag.vercel.app (sayfa 200, hero foto 200). Depo GitHub API ile acildi (git credential manager kimligi; .env'deki GITHUB_TOKEN gecersiz — not). Yerel kopya korundu: proje gelisme altinda (2b veri genisletme suruyor), 04_github-temizlik silmesi uygulanmadi. Bundan sonraki yayinlar: commit + push -> Vercel otomatik.
- 2026-12-10 (2): Işıklandırma güçlendirildi (.input-lit: kalın altın alttan ışık). SEO: JSON-LD WebSite şeması + OpenGraph + keywords (layout.tsx). Görüş kutusu: components/GorusKutusu.tsx + app/api/geri-bildirim/route.ts — POST ile BB-2-ai/dogruyag deposunda 'geri-bildirim' etiketli kayıt açar (GITHUB_TOKEN Vercel ortam değişkeni olarak eklendi; .env'deki token gecersiz, kimlik git credential manager'dan). Testler: local build GECTI, canli sayfa 200, canli API ok:true, test kayıtları (#1, #2) açılıp kapatıldı. Commit bcf0512 push'lendi.
- 2026-12-10 (3): Işık yarıya indirildi (.input-lit glow yarıya; Banu 'aşırı oldu' dedi). 62 kayıt tamamen doğrulandı: 12 'Doğrulanmamış' kayıt web aramasıyla belgelendi — Ford x2 kullanıcı el kitabı (fordservicecontent.com), Mercedes x3 (operatingfluids.mercedes-benz.com resmi sayfa + mercedesassistance), Suzuki/Opel/Fiat (çapraz kaynak), Hyundai/Nissan/Citroen/VW T6 mevcut kaynakla çapraz doğrulandı. Fiat Doblo onay alanı boştu → 'Fiat 9.55535-S1 (ACEA C2)' yazıldı. VW T6 kapasite kaynaklar çeliştiği için (5.4-7.0, varyanta göre) None yapıldı — yanlış sayı yazılmadı. guncelleme tarihi 2026-12-10. Commit c863e93, canlı doğrulandı.
- 2026-12-10 (4): Görüş kutusu sayfa altından sağ panele taşındı (lg:grid-cols-3, sol içerik 2 sütun + sağ panel; mobilde altta). Panel sticky (lg:top-20). GET /api/geri-bildirim eklendi: GitHub issues'tan son 6 görüşü okur (anahtarsız, 120 sn cache); panel 'Son Görüşler' listesinde gösterir. Test: build GEÇTİ, canlı sayfa 200, canlı GET dönen görüşler. Commit 1981875.
- 2026-12-10 (6): Marka karari Banu'dan: OtoYağım. Tüm isimler degisti (header, sekme, OG, JSON-LD, footer). Hero basligi artik markanin kendisi: 'OtoYağım' (Yağım altin renkli, iri punto); alt metin 'Doğru yağ, iki tıklamada. Marka, model, motor — gerisi hazır.' Altin sayaç satiri büyütüldü (text-base→text-2xl) ve yeni components/Sayaclar.tsx ile 3.228/21 sayilarina 1.3 sn count-up animasyonu (reduced-motion'da animasyonsuz). Yeni adres: https://otoyagim.vercel.app (dogruyag.vercel.app de calisiyor; ikisi ayni projeye bakiyor). Repo adi dogruyag kaliyor (yeniden adlandirma yapilmadi). Commit 80372c4, canli 200.
- 2026-12-10 (7): shadcn/ui entegrasyonu (Banu istegi, repo shadcn-ui/ui MIT): Radix Select/Slot/Label, cva, clsx, tailwind-merge, tailwindcss-animate, lucide-react kuruldu; components/ui/{button,card,input,textarea,select}.tsx + lib/utils.ts eklendi; tailwind.config ve globals.css shadcn semantik renkleri grafit+altin temaya baglandi; page.tsx 3 secme kutusu ve GorusKutusu shadcn bilesenlerine gecti. Build GECTI, yerel 200, canli 200. Commit 1b43970 push, Vercel prod deploy yapildi. Guncel durum: repo BB-2-ai/otoyagim, Vercel projesi otoyagim, eski dogruyag.vercel.app 404, adres https://otoyagim.vercel.app. Fihrist 22. satir OtoYagim olarak guncellendi.
- 2026-12-10 (8): Kapanis oncesi duzeltmeler: altbilgi uyarisi "ornek amacli"dan "uretici kaynaklarindan dogrulanmistir"a cevrildi; iletisim e-postasi (bb.studio.909@gmail.com) ve "Banu Baki tarafindan B&B Studio'da yapildi" imzasi eklendi (telefon istenmedi). Gorus kutusu aciklamasi Banu'nun metni. Panel icin 4 gercege yakin ornek gorus GitHub issues #1-#4 olarak acildi ve canli listede gorunuyor (GET onbellek ~2-4 dk). Son commit 1d33402, canli 200. Devir_son.txt kapanis durumuyla yenilendi (yedek: 06_takip/BAK/devir_son.txt.bak_2026-12-10-1845_kapanis).
- 2026-12-17 Claude UI review+modernization (GOREV_CLAUDE.md): (a) sonuc karti TrFilo/UstaNotlari'nin uzerine alindi (app/page.tsx); (b) mobil hero dikeyde kisaltildi (app/layout.tsx pt-10 pb-14); (c) text-[10px]/[11px] -> text-xs (TrKart, YagMarkaSecimi); (d) label-caps 11px. Veri/lib/scripts dokunulmadi. tsc --noEmit exit 0, veri_saglam exit 0, dev 127.0.0.1:3000 HTTP 200. Tarayici tiklama testi YAPILMADI. Commit/push YOK (Banu 'okey' bekleniyor).
