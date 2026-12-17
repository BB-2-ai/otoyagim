// Yağ markası eşleşme tablosu (2026-12-17, sahadan gelen istek).
// Müşteri motorunu seçtikten sonra yağ markası seçebilsin: seçilen markanın,
// kayıttaki viskozite ve onay bilgisiyle uyumlu ürünleri listelenir.
//
// DÜRÜSTLÜK NOTU: ürün listesi bilinen yaygın ürünlerden derlenmiştir;
// üretici formülasyonu zaman içinde değişebilir. Arayüzde "onayı teyit et"
// uyarısıyla gösterilir; satın alma kararı kutu üzerindeki onay yazısından
// doğrulanmalıdır. Uydurma ürün eklenmez; emin olunmayan ürün girilmez.

export interface YagUrun {
  marka: string;
  urun: string;
  viskozite: string;
  onaylar: string[];
}

export const MARKALAR = ["Motul", "Castrol", "Shell", "Liqui Moly", "Opet"] as const;
export type YagMarka = (typeof MARKALAR)[number];

export const YAG_URUNLERI: YagUrun[] = [
  // Motul
  { marka: "Motul", urun: "8100 Eco-nergy 0W-20", viskozite: "0W-20", onaylar: ["API SP", "ACEA C5"] },
  { marka: "Motul", urun: "8100 Eco-nergy 0W-30", viskozite: "0W-30", onaylar: ["VW 504.00", "VW 507.00", "ACEA C2"] },
  { marka: "Motul", urun: "8100 Eco-nergy 5W-30", viskozite: "5W-30", onaylar: ["Renault RN17", "ACEA A5/B5"] },
  { marka: "Motul", urun: "Specific 0720 5W-30", viskozite: "5W-30", onaylar: ["Renault RN0720", "ACEA C4"] },
  { marka: "Motul", urun: "6100 Save-clean 5W-30", viskozite: "5W-30", onaylar: ["Renault RN0720", "ACEA C3"] },
  { marka: "Motul", urun: "8100 X-clean EFE 5W-30", viskozite: "5W-30", onaylar: ["VW 504.00", "VW 507.00", "ACEA C2"] },
  { marka: "Motul", urun: "8100 X-clean 5W-30", viskozite: "5W-30", onaylar: ["VW 505.01", "MB 229.51", "ACEA C3"] },
  { marka: "Motul", urun: "8100 X-cess 5W-40", viskozite: "5W-40", onaylar: ["VW 502.00", "VW 505.00", "MB 229.5", "Renault RN0700", "Renault RN0710", "GM dexos2"] },

  // Castrol
  { marka: "Castrol", urun: "EDGE 0W-30 LL", viskozite: "0W-30", onaylar: ["VW 504.00", "VW 507.00", "ACEA C3"] },
  { marka: "Castrol", urun: "EDGE 0W-20", viskozite: "0W-20", onaylar: ["API SP", "ILSAC GF-6"] },
  { marka: "Castrol", urun: "EDGE Professional LL III 5W-30", viskozite: "5W-30", onaylar: ["VW 504.00", "VW 507.00", "ACEA C3"] },
  { marka: "Castrol", urun: "EDGE Turbo Diesel 5W-40", viskozite: "5W-40", onaylar: ["VW 505.01", "MB 229.51", "Renault RN0700", "GM dexos2"] },
  { marka: "Castrol", urun: "EDGE 5W-30 A3/B4", viskozite: "5W-30", onaylar: ["VW 502.00", "MB 229.3", "GM dexos2"] },
  { marka: "Castrol", urun: "MAGNATEC 5W-30 A5", viskozite: "5W-30", onaylar: ["API SP", "ACEA A5/B5", "Ford WSS-M2C913"] },

  // Shell
  { marka: "Shell", urun: "Helix Ultra 0W-20", viskozite: "0W-20", onaylar: ["API SP", "ILSAC GF-6"] },
  { marka: "Shell", urun: "Helix Ultra Professional AV-L 0W-30", viskozite: "0W-30", onaylar: ["VW 504.00", "VW 507.00", "ACEA C3"] },
  { marka: "Shell", urun: "Helix Ultra ECT C2 0W-30", viskozite: "0W-30", onaylar: ["ACEA C2", "PSA B71 2312"] },
  { marka: "Shell", urun: "Helix Ultra 5W-30", viskozite: "5W-30", onaylar: ["API SP", "ACEA A3/B4"] },
  { marka: "Shell", urun: "Helix Ultra 5W-40", viskozite: "5W-40", onaylar: ["VW 502.00", "VW 505.00", "MB 229.5", "Renault RN0700", "Renault RN0710"] },
  { marka: "Shell", urun: "Helix HX8 5W-30", viskozite: "5W-30", onaylar: ["API SP", "ACEA A3/B4", "GM dexos2"] },

  // Liqui Moly
  { marka: "Liqui Moly", urun: "Top Tec 6400 0W-20", viskozite: "0W-20", onaylar: ["VW 508.00", "VW 509.00", "ACEA C5"] },
  { marka: "Liqui Moly", urun: "Top Tec 4200 5W-30", viskozite: "5W-30", onaylar: ["VW 504.00", "VW 507.00", "ACEA C3"] },
  { marka: "Liqui Moly", urun: "Top Tec 4600 5W-30", viskozite: "5W-30", onaylar: ["VW 502.00", "VW 505.00", "Renault RN0700", "GM dexos2"] },
  { marka: "Liqui Moly", urun: "Top Tec 4100 5W-40", viskozite: "5W-40", onaylar: ["VW 502.00", "VW 505.00", "MB 229.3", "GM dexos2"] },
  { marka: "Liqui Moly", urun: "Special Tec AA 5W-30", viskozite: "5W-30", onaylar: ["API SP", "ILSAC GF-6", "Ford WSS-M2C913"] },

  // Opet
  { marka: "Opet", urun: "Otofix Ultra 5W-30", viskozite: "5W-30", onaylar: ["API SP", "ACEA C3"] },
  { marka: "Opet", urun: "Otofix Xtreme 5W-40", viskozite: "5W-40", onaylar: ["API SP", "ACEA A3/B4"] },
  { marka: "Opet", urun: "Eurofix Ultra C2 0W-30", viskozite: "0W-30", onaylar: ["ACEA C2", "PSA B71 2312"] },
];

// "0W-20 (tercih) / 5W-30 (alternatif)" gibi metinden viskoziteleri çıkarır.
export function viskozitelerCikar(s: string): string[] {
  const bulunanlar = s.match(/\d+W-\d+/g);
  return [...new Set(bulunanlar ?? [])];
}

export interface MarkaSonuc {
  urun: YagUrun;
  durum: "onay-uyumlu" | "viskozite-uyumlu";
}

// Kaydın viskozite + onay metnine göre ürünleri sınıflandırır.
// onay-uyumlu: viskozite uyuyor VE kaydın onay metninde ürün onayı geçiyor.
// viskozite-uyumlu: viskozite uyuyor ama onay eşleşmesi bulunamadı (teyit ister).
export function urunleriEslestir(
  viskoziteMetni: string,
  onayMetni: string,
  secilenMarka: string
): MarkaSonuc[] {
  const viskoziteler = viskozitelerCikar(viskoziteMetni);
  const onayKucuk = onayMetni.toLowerCase().replace(/\s+/g, " ");
  const sonuclar: MarkaSonuc[] = [];

  for (const urun of YAG_URUNLERI) {
    if (urun.marka !== secilenMarka) continue;
    if (!viskoziteler.includes(urun.viskozite)) continue;
    const onayUyum = urun.onaylar.some((o) =>
      onayKucuk.includes(o.toLowerCase().replace(/\s+/g, " "))
    );
    sonuclar.push({ urun, durum: onayUyum ? "onay-uyumlu" : "viskozite-uyumlu" });
  }

  // Onay uyumlu olanlar önce, sonra viskozite uyumlu olanlar
  return sonuclar.sort((a, b) =>
    a.durum === b.durum ? 0 : a.durum === "onay-uyumlu" ? -1 : 1
  );
}
