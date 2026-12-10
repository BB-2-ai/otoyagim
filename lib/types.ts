// Otomotiv veri tipleri
export interface VehicleYag {
  viskozite: string;
  onaylar: string[];
  onay_aciklamalari: Record<string, string>;
  kapasite_litre: number;
  filtre_dahil: boolean;
}

export interface VehicleFiltreler {
  yag_filtresi?: string;
  hava_filtresi?: string;
  yakit_filtresi?: string;
  pollen_filtresi?: string;
  [key: string]: string | undefined;
}

export interface VehicleDegisimKm {
  normal: number;
  agir_sart: number;
  not: string;
}

export interface Vehicle {
  id: string;
  marka: string;
  model: string;
  nesil: string;
  yil_aralik: [number, number];
  motor_kodu: string;
  motor_tanimi: string;
  ornek_veri: boolean;
  yag: VehicleYag;
  filtreler: VehicleFiltreler;
  diger_sivilar: Record<string, string>;
  uyarilar: string[];
  degisim_km: VehicleDegisimKm;
}

// Sanayi veri tipleri
export interface IndustrialYag {
  viskozite_sinifi: string;
  viskozite_aciklama: string;
  standartlar: string[];
  standart_aciklamalari: Record<string, string>;
}

export interface Industrial {
  id: string;
  kategori: string;
  kategori_label: string;
  uygulama: string;
  ornek_veri: boolean;
  yag: IndustrialYag;
  sicaklik_araligi: [number, number];
  kapasite_lt: number | null;
  kapasite_not: string;
  degisim_saat: number | null;
  uyarilar: string[];
  bakim_notlari: string;
}

import type { TrYagKayit } from "./tr_data";

// Arama sonuç tipi
export type SearchResult =
  | { type: "vehicle"; data: Vehicle }
  | { type: "industrial"; data: Industrial }
  | { type: "tr"; data: TrYagKayit };
