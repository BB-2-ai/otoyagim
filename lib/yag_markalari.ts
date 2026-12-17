// Yağ markası eşleşme tablosu (2026-12-17, sahadan gelen istek).
// KURAL (Banu buyruğu): yanlış bilgi asla, eksiklik işaretli, güncelleme
// tek dosyadan. Ürün tablosu data/yag_markalari.json'da tutulur; kod
// değiştirmeden güncellenir. emin olmadığın ürün JSON'a eklenmez.

import markaRaw from "@/data/yag_markalari.json";

export interface YagUrun {
  marka: string;
  urun: string;
  viskozite: string;
  onaylar: string[];
}

interface MarkaJson {
  aciklama: string;
  guncelleme: string;
  markalar: Record<string, { urunler: Omit<YagUrun, "marka">[] }>;
}

const veri = markaRaw as unknown as MarkaJson;

export const MARKA_GUNCELLEME = veri.guncelleme;
export const MARKA_ACIKLAMA = veri.aciklama;
export const MARKALAR = Object.keys(veri.markalar);
export type YagMarka = string;

export const YAG_URUNLERI: YagUrun[] = Object.entries(veri.markalar).flatMap(
  ([marka, { urunler }]) =>
    urunler.map((u) => ({ ...u, marka }))
);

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
