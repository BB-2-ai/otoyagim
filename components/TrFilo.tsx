"use client";

import { useMemo, useState } from "react";
import { getTrKayitlar, trYagVeri } from "@/lib/tr_data";

export default function TrFilo() {
  const [arama, setArama] = useState("");
  const kayitlar = useMemo(() => {
    const q = arama.trim().toLowerCase();
    if (!q) return getTrKayitlar();
    return getTrKayitlar().filter((k) =>
      [k.marka, k.motor, ...k.modeller, k.yag.viskozite, k.yag.onay]
        .join(" ")
        .toLowerCase()
        .includes(q)
    );
  }, [arama]);

  return (
    <section className="glass rounded-2xl p-5 space-y-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <div className="gold-rule w-8 mb-3" aria-hidden="true" />
          <h2 className="text-base font-black uppercase tracking-[0.12em] text-[var(--color-ink)]">
            Türkiye Filosu
          </h2>
          <p className="text-xs text-[var(--color-ink-3)] mt-0.5">
            Gerçek üretici/servis verisi &middot; Son güncelleme: {trYagVeri.guncelleme}
          </p>
        </div>
        <input
          type="text"
          value={arama}
          onChange={(e) => setArama(e.target.value)}
          placeholder="Marka, motor veya model ara... (örn: Clio, TDI, Fiat)"
          className="w-full sm:w-72 px-3 py-2 rounded-xl bg-white/[0.04] border border-[var(--color-rule)] text-[var(--color-ink)] placeholder-[var(--color-ink-3)] text-sm focus:outline-none focus:border-[rgba(245,166,35,0.5)] transition-colors duration-150"
        />
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
        {kayitlar.map((k) => (
          <article
            key={k.id}
            className="glass glass-hover rounded-xl p-4 cursor-pointer"
          >
            <div className="flex items-start justify-between gap-2">
              <div>
                <h3 className="text-sm font-bold text-[var(--color-ink)]">{k.marka}</h3>
                <p className="text-xs text-[var(--color-ink-2)]">{k.motor}</p>
              </div>
              {k.dogrulandi ? (
                <span className="shrink-0 text-[10px] font-semibold px-2 py-0.5 rounded-full bg-[rgba(52,211,153,0.1)] text-[var(--color-ok)] border border-[rgba(52,211,153,0.25)]">
                  Doğrulandı
                </span>
              ) : (
                <span className="shrink-0 text-[10px] font-semibold px-2 py-0.5 rounded-full bg-[rgba(251,191,36,0.1)] text-[var(--color-warn)] border border-[rgba(251,191,36,0.25)]">
                  Doğrulanmadı
                </span>
              )}
            </div>

            <div className="mt-3 grid grid-cols-3 gap-2 text-center">
              <div className="rounded-lg bg-white/[0.03] border border-[var(--color-rule)] py-2">
                <p className="label-caps">Viskozite</p>
                <p className="text-xs font-bold text-[var(--color-gold)]">{k.yag.viskozite}</p>
              </div>
              <div className="rounded-lg bg-white/[0.03] border border-[var(--color-rule)] py-2">
                <p className="label-caps">Onay / Norm</p>
                <p className="text-xs font-bold text-[var(--color-ink)]">{k.yag.onay}</p>
              </div>
              <div className="rounded-lg bg-white/[0.03] border border-[var(--color-rule)] py-2">
                <p className="label-caps">Kapasite</p>
                <p className="text-xs font-bold text-[var(--color-ink)]">
                  {k.yag.kapasite_litre !== null ? `${k.yag.kapasite_litre} L` : "—"}
                </p>
              </div>
            </div>

            <p className="mt-2 text-[11px] text-[var(--color-ink-3)]">
              Modeller: {k.modeller.join(", ")}
            </p>
          </article>
        ))}
      </div>

      <div className="pt-2 border-t border-[var(--color-rule)]">
        <p className="text-[11px] text-[var(--color-ink-3)]">
          Kaynaklar:{" "}
          {Object.entries(trYagVeri.kaynaklar).map(([anahtar, k], i, dizi) => (
            <span key={anahtar}>
              <a
                href={k.url}
                target="_blank"
                rel="noopener noreferrer"
                className="text-[var(--color-gold)] hover:underline"
              >
                {k.ad}
              </a>
              {i < dizi.length - 1 ? " · " : ""}
            </span>
          ))}
        </p>
      </div>
    </section>
  );
}
