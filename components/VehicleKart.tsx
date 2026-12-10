"use client";

import type { Vehicle } from "@/lib/types";
import OrnekVeriEtiketi from "./OrnekVeriEtiketi";

interface Props {
  vehicle: Vehicle;
}

const FILTRE_LABEL: Record<string, string> = {
  yag_filtresi: "Yağ Filtresi",
  hava_filtresi: "Hava Filtresi",
  yakit_filtresi: "Yakıt Filtresi",
  pollen_filtresi: "Polen Filtresi",
};

export default function VehicleKart({ vehicle: v }: Props) {
  return (
    <div className="space-y-4">
      {/* Örnek veri etiketi */}
      {v.ornek_veri && <OrnekVeriEtiketi />}

      {/* Başlık */}
      <div className="glass rounded-2xl p-5">
        <div className="flex flex-wrap items-start justify-between gap-3">
          <div>
            <h2 className="text-xl font-bold text-[var(--color-ink)]">
              {v.marka} {v.model} {v.nesil}
            </h2>
            <p className="text-[var(--color-ink-2)] text-sm mt-0.5">
              {v.motor_tanimi} &bull; {v.motor_kodu} &bull;{" "}
              {v.yil_aralik[0]}–{v.yil_aralik[1]}
            </p>
          </div>
          <span className="bg-[var(--color-gold-soft)] text-[var(--color-gold)] text-sm font-bold px-3 py-1 rounded-full border border-[rgba(245,166,35,0.3)]">
            {v.yag.viskozite}
          </span>
        </div>
      </div>

      {/* 1 — Yağ ve Onaylar */}
      <Section baslik="Önerilen Yağ ve Onay Standartları">
        <div className="space-y-3">
          <div className="flex items-center gap-3">
            <span className="text-2xl font-black text-[var(--color-gold)]">
              {v.yag.viskozite}
            </span>
            <span className="text-sm text-[var(--color-ink-2)]">viskozite sınıfı</span>
          </div>

          <div className="space-y-2">
            {v.yag.onaylar.map((onay) => (
              <div
                key={onay}
                className="bg-white/[0.03] rounded-lg p-3 border border-[var(--color-rule)]"
              >
                <span className="font-semibold text-[var(--color-ink)] text-sm">
                  {onay}
                </span>
                {v.yag.onay_aciklamalari[onay] && (
                  <p className="text-xs text-[var(--color-ink-2)] mt-1">
                    {v.yag.onay_aciklamalari[onay]}
                  </p>
                )}
              </div>
            ))}
          </div>
        </div>
      </Section>

      {/* 2 — Dolum Kapasitesi */}
      <Section baslik="Dolum Kapasitesi">
        <div className="flex items-baseline gap-2">
          <span className="text-3xl font-black text-[var(--color-ink)]">
            {v.yag.kapasite_litre}
          </span>
          <span className="text-[var(--color-ink-2)]">litre</span>
          {v.yag.filtre_dahil && (
            <span className="text-xs bg-[rgba(52,211,153,0.1)] text-[var(--color-ok)] px-2 py-0.5 rounded-full ml-1 border border-[rgba(52,211,153,0.25)]">
              filtre dahil
            </span>
          )}
        </div>
      </Section>

      {/* 3 — Filtreler */}
      <Section baslik="Filtre Referansları">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
          {Object.entries(v.filtreler).map(([key, ref]) => (
            <div
              key={key}
              className="flex justify-between items-center bg-white/[0.03] rounded-lg px-3 py-2 border border-[var(--color-rule)]"
            >
              <span className="text-sm text-[var(--color-ink-2)]">
                {FILTRE_LABEL[key] ?? key}
              </span>
              <span className="font-mono text-sm font-semibold text-[var(--color-ink)]">
                {ref}
              </span>
            </div>
          ))}
        </div>
      </Section>

      {/* 4 — Diğer Sıvılar */}
      {Object.keys(v.diger_sivilar).length > 0 && (
        <Section baslik="Diğer Sıvılar ve Yağlar">
          <div className="space-y-2">
            {Object.entries(v.diger_sivilar).map(([key, val]) => (
              <div key={key} className="bg-white/[0.03] rounded-lg p-3 border border-[var(--color-rule)]">
                <span className="label-caps">
                  {key.replace("_", " ")}
                </span>
                <p className="text-sm text-[var(--color-ink)] mt-0.5">{val}</p>
              </div>
            ))}
          </div>
        </Section>
      )}

      {/* 5 — Uyarılar */}
      {v.uyarilar.length > 0 && (
        <Section baslik="Kritik Uyarılar">
          <ul className="space-y-2">
            {v.uyarilar.map((u, i) => (
              <li
                key={i}
                className="flex gap-2 text-sm text-[var(--color-danger)] bg-[rgba(248,113,113,0.07)] rounded-lg px-3 py-2.5 border border-[rgba(248,113,113,0.2)]"
              >
                <span className="mt-0.5 shrink-0">•</span>
                <span>{u}</span>
              </li>
            ))}
          </ul>
        </Section>
      )}

      {/* 6 — Bakım ve Değişim */}
      <Section baslik="Bakım ve Değişim Aralıkları">
        <div className="grid grid-cols-2 gap-3">
          <div className="bg-white/[0.03] rounded-lg p-3 border border-[var(--color-rule)] text-center">
            <p className="label-caps mb-1">Normal Şart</p>
            <p className="text-xl font-bold text-[var(--color-ink)]">
              {v.degisim_km.normal.toLocaleString("tr-TR")}
              <span className="text-sm font-normal text-[var(--color-ink-2)] ml-1">km</span>
            </p>
          </div>
          <div className="bg-[var(--color-gold-soft)] rounded-lg p-3 border border-[rgba(245,166,35,0.25)] text-center">
            <p className="label-caps !text-[var(--color-gold)] mb-1">Ağır Şart</p>
            <p className="text-xl font-bold text-[var(--color-gold)]">
              {v.degisim_km.agir_sart.toLocaleString("tr-TR")}
              <span className="text-sm font-normal ml-1">km</span>
            </p>
          </div>
        </div>
        <p className="text-xs text-[var(--color-ink-2)] mt-2 italic">{v.degisim_km.not}</p>
      </Section>
    </div>
  );
}

function Section({
  baslik,
  children,
}: {
  baslik: string;
  children: React.ReactNode;
}) {
  return (
    <div className="glass rounded-2xl p-5">
      <div className="gold-rule w-8 mb-3" aria-hidden="true" />
      <h3 className="label-caps mb-3">{baslik}</h3>
      {children}
    </div>
  );
}
