import type { Vehicle, Industrial, SearchResult } from "./types";
import vehiclesData from "@/data/vehicles.json";
import industrialData from "@/data/industrial.json";
import { trYagVeri } from "./tr_data";

// BANU KURALI (2026-12-17): kullaniciya asla ornek/demo veri gosterilmez.
// ornek_veri:true kayitlari diskte kalir (gercek veri programi icin referans),
// ama hicbir liste/arama/sayac bu dosyalardan beslemez.
export const vehicles: Vehicle[] = (vehiclesData as unknown as Vehicle[]).filter(
  (v) => !v.ornek_veri
);
export const industrials: Industrial[] = (
  industrialData as unknown as Industrial[]
).filter((i) => !i.ornek_veri);

// Araç markalarını getir
export function getMarkas(): string[] {
  return [...new Set(vehicles.map((v) => v.marka))].sort();
}

// Markaya göre modelleri getir
export function getModels(marka: string): string[] {
  return [
    ...new Set(
      vehicles.filter((v) => v.marka === marka).map((v) => v.model)
    ),
  ].sort();
}

// Marka + modele göre motorları getir
export function getMotors(
  marka: string,
  model: string
): { id: string; label: string }[] {
  return vehicles
    .filter((v) => v.marka === marka && v.model === model)
    .map((v) => ({
      id: v.id,
      label: `${v.motor_tanimi} (${v.yil_aralik[0]}–${v.yil_aralik[1]})`,
    }));
}

// ID ile araç getir
export function getVehicleById(id: string): Vehicle | undefined {
  return vehicles.find((v) => v.id === id);
}

// Sanayi kategorilerini getir
export function getIndustrialKategoriler(): { value: string; label: string }[] {
  const map = new Map<string, string>();
  industrials.forEach((i) => map.set(i.kategori, i.kategori_label));
  return [...map.entries()].map(([value, label]) => ({ value, label }));
}

// Kategoriye göre sanayi ekipmanlarını getir
export function getIndustrialByKategori(kategori: string): Industrial[] {
  return industrials.filter((i) => i.kategori === kategori);
}

// ID ile sanayi getir
export function getIndustrialById(id: string): Industrial | undefined {
  return industrials.find((i) => i.id === id);
}

// Hızlı arama — tüm veride arama yapar
export function quickSearch(query: string): SearchResult[] {
  if (!query || query.trim().length < 2) return [];
  const q = query.toLowerCase().trim();
  const results: SearchResult[] = [];

  vehicles.forEach((v) => {
    const haystack = [
      v.marka,
      v.model,
      v.motor_kodu,
      v.motor_tanimi,
      v.nesil,
      v.yag.viskozite,
      ...v.yag.onaylar,
    ]
      .join(" ")
      .toLowerCase();

    if (haystack.includes(q)) {
      results.push({ type: "vehicle", data: v });
    }
  });

  industrials.forEach((i) => {
    const haystack = [
      i.kategori_label,
      i.uygulama,
      i.yag.viskozite_sinifi,
      ...i.yag.standartlar,
    ]
      .join(" ")
      .toLowerCase();

    if (haystack.includes(q)) {
      results.push({ type: "industrial", data: i });
    }
  });

  // Türkiye filosu gerçek verisi de aranır
  trYagVeri.kayitlar.forEach((k) => {
    const haystack = [
      k.marka,
      k.motor,
      ...k.modeller,
      k.yag.viskozite,
      k.yag.onay,
    ]
      .join(" ")
      .toLowerCase();

    if (haystack.includes(q)) {
      results.push({ type: "tr", data: k });
    }
  });

  return results;
}
