import { vehicles } from "./data";
import { trYagVeri, type TrYagKayit } from "./tr_data";

// TR kayıtlarındaki çok-markalı grupları gerçek markalara çözer.
// Grup içindeki her model hangi markaya bağlıysa o listede yazılır.
const TR_GRUP_MARKA: Record<string, Record<string, string[]>> = {
  "Renault / Dacia": {
    Renault: ["Clio", "Captur", "Megane", "Ardıç", "Taliant"],
    Dacia: ["Duster", "Sandero"],
  },
  "Volkswagen / Audi / Seat / Skoda": {
    Volkswagen: ["Polo", "Golf", "T-Roc", "Passat"],
    Audi: ["A1", "A3"],
    Seat: ["Ibiza", "Leon"],
    Skoda: ["Fabia", "Octavia"],
  },
};

export interface AgacMotor {
  id: string; // "tr:<kayitId>" veya vehicles.json araç id'si
  label: string;
  kaynak: "tr" | "us";
  dogrulandi?: boolean;
}

// Bir TR kaydını marka -> modeller çözümlemesine çevirir
function trKayitCoz(k: TrYagKayit): Record<string, string[]> {
  const cozum = TR_GRUP_MARKA[k.marka];
  if (cozum) return cozum;
  return { [k.marka]: k.modeller };
}

// marka -> model -> o modeldeki TR kayıtları
function trIndeksi(): Map<string, Map<string, TrYagKayit[]>> {
  const indeks = new Map<string, Map<string, TrYagKayit[]>>();
  for (const k of trYagVeri.kayitlar) {
    for (const [marka, modeller] of Object.entries(trKayitCoz(k))) {
      if (!indeks.has(marka)) indeks.set(marka, new Map());
      const modelHarita = indeks.get(marka)!;
      for (const model of modeller) {
        if (!modelHarita.has(model)) modelHarita.set(model, []);
        modelHarita.get(model)!.push(k);
      }
    }
  }
  return indeks;
}

// Ağaç markaları: US/EU araç markaları + TR kayıtlarının markaları (örn. Togg)
export function getAgacMarkalar(): string[] {
  const indeks = trIndeksi();
  const markalar = new Set(vehicles.map((v) => v.marka));
  for (const marka of indeks.keys()) markalar.add(marka);
  return [...markalar].sort();
}

// Ağaç modelleri: seçilen markanın US modelleri + TR modelleri
export function getAgacModeller(marka: string): string[] {
  const indeks = trIndeksi();
  const modeller = new Set(
    vehicles.filter((v) => v.marka === marka).map((v) => v.model)
  );
  for (const model of indeks.get(marka)?.keys() ?? []) modeller.add(model);
  return [...modeller].sort();
}

// Motor listesi: önce TR gerçek kayıtları, sonra US/EU örnek verisi
export function getAgacMotorlar(marka: string, model: string): AgacMotor[] {
  if (!marka || !model) return [];
  const indeks = trIndeksi();
  const motorlar: AgacMotor[] = [];

  const trKayitlari = indeks.get(marka)?.get(model) ?? [];
  for (const k of trKayitlari) {
    motorlar.push({
      id: `tr:${k.id}`,
      label: k.dogrulandi
        ? `${k.motor} · gerçek veri`
        : `${k.motor} · doğrulanmadı`,
      kaynak: "tr",
      dogrulandi: k.dogrulandi,
    });
  }

  for (const v of vehicles.filter(
    (x) => x.marka === marka && x.model === model
  )) {
    motorlar.push({
      id: v.id,
      label: `${v.motor_tanimi} (${v.yil_aralik[0]}–${v.yil_aralik[1]}) · ABD örnek verisi`,
      kaynak: "us",
    });
  }

  return motorlar;
}

// "tr:<kayitId>" biçimindeki id'den TR kaydını getirir
export function agacTrKayit(id: string): TrYagKayit | undefined {
  if (!id.startsWith("tr:")) return undefined;
  const kayitId = id.slice(3);
  return trYagVeri.kayitlar.find((k) => k.id === kayitId);
}

// Hızlı arama sonucu tıklanınca ağaçta konumlandırmak için ilk marka/model
export function agacTrKonum(k: TrYagKayit): { marka: string; model: string } {
  const cozum = trKayitCoz(k);
  const marka = Object.keys(cozum)[0];
  return { marka, model: cozum[marka][0] };
}
