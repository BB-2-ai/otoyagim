"use client";

import type { TrYagKayit } from "@/lib/tr_data";
import { trKaynakBilgi } from "@/lib/tr_data";
import YagMarkaSecimi from "@/components/YagMarkaSecimi";
import { Droplets, BadgeCheck, CircleCheck, Fuel, Car, Info, Cog } from "lucide-react";
import { useSayac, litreYaz } from "@/lib/useSayac";

// Viskozite metnini ayristirir: ana deger, alternatif ve kaynak notu.
// Ornek: "0W-20 (tercih) / 5W-30 (alternatif)" -> ana "0W-20", alt "5W-30"
function viskoziteAyristir(s: string): { ana: string; alt: string | null; not: string | null } {
  const desen = /\d+W-\d+/g;
  const bulunanlar = s.match(desen);
  const ana = bulunanlar?.[0] ?? s;
  const alt = bulunanlar && bulunanlar.length > 1 ? bulunanlar[1] : null;
  const kalan = s
    .replace(desen, "")
    .replace(/[()/]/g, " ")
    .replace(/\b(tercih|alternatif)\b/gi, "")
    .replace(/\s+/g, " ")
    .trim();
  return { ana, alt, not: kalan.length >= 3 ? kalan : null };
}

export default function TrKart({ kayit }: { kayit: TrYagKayit }) {
  const kaynak = trKaynakBilgi(kayit.kaynak) ?? { ad: kayit.kaynak, url: "" };
  const visk = viskoziteAyristir(kayit.yag.viskozite);
  const kapasite = useSayac(kayit.yag.kapasite_litre);

  return (
    <article className="glass rounded-2xl p-5 space-y-4">
      {/* Ust kimlik */}
      <div style={{ "--i": 0 } as React.CSSProperties} className="reveal">
        <span
          className={`inline-flex items-center gap-1.5 text-[10px] font-semibold px-2.5 py-1 rounded-full border ${
            kayit.dogrulandi
              ? "bg-[rgba(52,211,153,0.1)] text-[var(--color-ok)] border-[rgba(52,211,153,0.25)]"
              : "bg-[rgba(251,191,36,0.1)] text-[var(--color-warn)] border-[rgba(251,191,36,0.25)]"
          }`}
        >
          <BadgeCheck size={12} />
          {kayit.dogrulandi ? "DOĞRULANMIŞ VERİ" : "DOĞRULANMAMIŞ VERİ"}
        </span>

        <div className="mt-3 flex flex-wrap items-center gap-2">
          <h2 className="text-xl font-black text-[var(--color-ink)]">{kayit.marka}</h2>
          {kayit.dogrulandi && (
            <span className="inline-flex items-center gap-1 text-[10px] font-semibold px-2 py-0.5 rounded-full bg-[rgba(52,211,153,0.12)] text-[var(--color-ok)] border border-[rgba(52,211,153,0.3)]">
              <CircleCheck size={11} />
              Doğrulandı
            </span>
          )}
        </div>
        <p className="mt-0.5 flex items-center gap-1.5 text-sm text-[var(--color-ink-2)]">
          <Cog size={13} className="shrink-0 text-[var(--color-ink-3)]" />
          {kayit.motor}
        </p>
      </div>

      {/* Bento grid: solda buyuk viskozite, sagda onay + kapasite */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
        {/* Viskozite — buyuk kutu */}
        <div style={{ "--i": 1 } as React.CSSProperties} className="sweep reveal md:row-span-2 rounded-xl border border-[var(--color-rule)] p-4 flex flex-col bento gold-glow">
          <p className="label-caps flex items-center gap-1.5">
            <Droplets size={13} />
            Viskozite
          </p>
          <div className="flex-1 flex flex-col justify-center py-3">
            <p className="gold-text text-5xl md:text-6xl font-black tracking-tight break-words">
              {visk.ana}
            </p>
            <span className="mt-2 self-start text-[11px] font-semibold px-2.5 py-0.5 rounded-full border border-[rgba(245,166,35,0.4)] bg-[rgba(245,166,35,0.1)] text-[var(--color-gold)]">
              Önerilen (Tercih)
            </span>
          </div>
          {visk.alt && (
            <div className="flex items-center gap-2 rounded-lg bg-white/[0.04] border border-[var(--color-rule)] px-3 py-2">
              <Info size={13} className="shrink-0 text-[var(--color-ink-3)]" />
              <p className="text-xs text-[var(--color-ink-2)]">
                Alternatif: <span className="font-bold text-[var(--color-ink)]">{visk.alt}</span>
              </p>
            </div>
          )}
          {visk.not && (
            <p className="mt-2 text-[11px] text-[var(--color-ink-3)]">Not: {visk.not}</p>
          )}
        </div>

        {/* Onay / Norm */}
        <div style={{ "--i": 2 } as React.CSSProperties} className="reveal rounded-xl border border-[var(--color-rule)] bg-white/[0.03] p-4 flex flex-col bento">
          <p className="label-caps flex items-center gap-1.5">
            <BadgeCheck size={13} />
            Onay / Norm
          </p>
          <p className="mt-2 flex-1 text-sm font-bold text-[var(--color-ink)] break-words">
            {kayit.yag.onay}
          </p>
          <p className="mt-2 flex items-center gap-1 text-[11px] text-[var(--color-ink-3)]">
            <CircleCheck size={11} />
            Üretici / endüstri normu
          </p>
        </div>

        {/* Kapasite */}
        <div style={{ "--i": 3 } as React.CSSProperties} className="reveal rounded-xl border border-[var(--color-rule)] bg-white/[0.03] p-4 flex flex-col bento">
          <p className="label-caps flex items-center gap-1.5">
            <Fuel size={13} />
            Kapasite
          </p>
          <p ref={kapasite.ref} className="mt-2 flex-1 text-3xl font-black tracking-tight text-[var(--color-ink)]">
            {kapasite.deger !== null ? (
              <>
                {litreYaz(Math.round(kapasite.deger * 10) / 10)}
                <span className="text-base font-semibold text-[var(--color-ink-2)] ml-1">L</span>
              </>
            ) : (
              "—"
            )}
          </p>
        </div>
      </div>

      {/* Marka tercihi — müşteri marka seçince uyumlu ürünler listelenir */}
      <YagMarkaSecimi viskoziteMetni={kayit.yag.viskozite} onayMetni={kayit.yag.onay} />

      {/* Uyumlu modeller */}
      <div style={{ "--i": 4 } as React.CSSProperties} className="reveal">
        <div className="flex items-center gap-2 mb-2">
          <Car size={15} className="text-[var(--color-gold)]" />
          <h3 className="text-xs font-black uppercase tracking-widest text-[var(--color-ink)]">
            Uyumlu Modeller
          </h3>
          <span className="text-[10px] font-semibold px-1.5 py-0.5 rounded-full bg-[var(--color-gold-soft)] text-[var(--color-gold)] border border-[rgba(245,166,35,0.25)]">
            {kayit.modeller.length}
          </span>
        </div>
        <div className="flex flex-wrap gap-1.5">
          {kayit.modeller.map((m) => (
            <span
              key={m}
              className="chip-lift inline-flex items-center gap-1.5 rounded-full border border-[var(--color-rule)] bg-white/[0.03] px-3 py-1 text-xs text-[var(--color-ink-2)]"
            >
              <Car size={11} className="text-[var(--color-ink-3)]" />
              {m}
            </span>
          ))}
        </div>
      </div>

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
