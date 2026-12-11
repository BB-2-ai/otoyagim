"use client";

import type { TrYagKayit } from "@/lib/tr_data";
import { trKaynakBilgi } from "@/lib/tr_data";

export default function TrKart({ kayit }: { kayit: TrYagKayit }) {
  const kaynak =
    trKaynakBilgi(kayit.kaynak) ?? { ad: kayit.kaynak, url: "" };

  return (
    <article className="glass rounded-2xl p-5 space-y-4">
      <div className="flex items-start justify-between gap-2">
        <div>
          <div className="gold-rule w-8 mb-3" aria-hidden="true" />
          <h2 className="text-lg font-black text-[var(--color-ink)]">{kayit.marka}</h2>
          <p className="text-sm text-[var(--color-ink-2)]">{kayit.motor}</p>
        </div>
        {kayit.dogrulandi ? (
          <span className="shrink-0 text-[10px] font-semibold px-2 py-0.5 rounded-full bg-[rgba(52,211,153,0.1)] text-[var(--color-ok)] border border-[rgba(52,211,153,0.25)]">
            Doğrulandı
          </span>
        ) : (
          <span className="shrink-0 text-[10px] font-semibold px-2 py-0.5 rounded-full bg-[rgba(251,191,36,0.1)] text-[var(--color-warn)] border border-[rgba(251,191,36,0.25)]">
            Doğrulanmadı
          </span>
        )}
      </div>

      <div className="divide-y divide-[var(--color-rule)]">
        <div className="flex gap-3 py-2">
          <span className="label-caps w-24 shrink-0 pt-0.5">Viskozite</span>
          <span className="text-sm font-bold text-[var(--color-gold)] break-words">
            {kayit.yag.viskozite}
          </span>
        </div>
        <div className="flex gap-3 py-2">
          <span className="label-caps w-24 shrink-0 pt-0.5">Onay / Norm</span>
          <span className="text-sm font-bold text-[var(--color-ink)] break-words">{kayit.yag.onay}</span>
        </div>
        <div className="flex gap-3 py-2">
          <span className="label-caps w-24 shrink-0 pt-0.5">Kapasite</span>
          <span className="text-sm font-bold text-[var(--color-ink)]">
            {kayit.yag.kapasite_litre !== null
              ? `${kayit.yag.kapasite_litre} L`
              : "—"}
          </span>
        </div>
      </div>

      <p className="text-[11px] text-[var(--color-ink-3)]">
        Modeller: {kayit.modeller.join(", ")}
      </p>

      <div className="pt-2 border-t border-[var(--color-rule)]">
        <p className="text-[11px] text-[var(--color-ink-3)]">
          Kaynak:{" "}
          <a
            href={kaynak.url}
            target="_blank"
            rel="noopener noreferrer"
            className="text-[var(--color-gold)] hover:underline"
          >
            {kaynak.ad}
          </a>
        </p>
      </div>
    </article>
  );
}
