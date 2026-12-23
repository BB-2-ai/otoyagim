import trRaw from "@/data/yag_tr.json";

export interface TrYagKayit {
  id: string;
  marka: string;
  motor: string;
  modeller: string[];
  yag: {
    viskozite: string;
    onay: string;
    kapasite_litre: number | null;
  };
  kaynak: string;
  dogrulandi: boolean;
}

export interface TrYagVeri {
  aciklama: string;
  guncelleme: string;
  kaynaklar: Record<string, { ad: string; url: string }>;
  kayitlar: TrYagKayit[];
}

export const trYagVeri: TrYagVeri = trRaw as unknown as TrYagVeri;

// Türkiye filosu kayıtlarını listele
export function getTrKayitlar(): TrYagKayit[] {
  return trYagVeri.kayitlar;
}

// Marka + model aramasına göre TR kayıtları
export function trAra(marka: string, model: string): TrYagKayit[] {
  const m = model.trim().toLowerCase();
  return trYagVeri.kayitlar.filter(
    (k) =>
      k.marka.toLowerCase().includes(marka.toLowerCase()) &&
      (m === "" || k.modeller.some((x) => x.toLowerCase().includes(m)))
  );
}

// Kaynak bilgisi getir
export function trKaynakBilgi(kaynakAnahtar: string): { ad: string; url: string } | undefined {
  return trYagVeri.kaynaklar[kaynakAnahtar] ??
    ({ ad: kaynakAnahtar, url: "" } as { ad: string; url: string });
}
