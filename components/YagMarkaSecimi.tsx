"use client";

import { useState } from "react";
import {
  MARKALAR,
  urunleriEslestir,
  type MarkaSonuc,
} from "@/lib/yag_markalari";
import { BadgeCheck, Tag, TriangleAlert } from "lucide-react";

// Marka tercihi (2026-12-17, sahadan gelen istek):
// müşteri motorunu seçtikten sonra yağ markası da seçebilir.
// Kaydın viskozite + onay bilgisiyle uyumlu ürünler listelenir;
// uyumlu ürün yoksa dürüstçe söylenir. Onaylar kutu üzerinden de teyit edilmeli.

export default function YagMarkaSecimi({
  viskoziteMetni,
  onayMetni,
}: {
  viskoziteMetni: string;
  onayMetni: string;
}) {
  const [marka, setMarka] = useState<string>("");

  const secili = marka ? urunleriEslestir(viskoziteMetni, onayMetni, marka) : [];

  return (
    <section className="reveal" style={{ "--i": 5 } as React.CSSProperties}>
      <div className="flex items-center gap-2 mb-2">
        <Tag size={15} className="text-[var(--color-gold)]" />
        <h3 className="text-xs font-black uppercase tracking-widest text-[var(--color-ink)]">
          Marka Tercihi
        </h3>
        <span className="text-[10px] text-[var(--color-ink-3)] normal-case tracking-normal">
          (istediğin markayı seç, uygun ürünleri gör)
        </span>
      </div>

      <div className="flex flex-wrap gap-1.5 mb-3">
        {MARKALAR.map((m) => (
          <button
            key={m}
            onClick={() => setMarka(marka === m ? "" : m)}
            aria-pressed={marka === m}
            className={`inline-flex items-center rounded-full border px-3.5 py-1.5 text-xs font-semibold transition-colors duration-150 ${
              marka === m
                ? "border-[rgba(245,166,35,0.5)] bg-[rgba(245,166,35,0.14)] text-[var(--color-gold)]"
                : "border-[var(--color-rule)] bg-white/[0.03] text-[var(--color-ink-2)] hover:bg-white/[0.07]"
            }`}
          >
            {m}
          </button>
        ))}
      </div>

      {marka && secili.length > 0 && (
        <ul className="space-y-1.5">
          {secili.map(({ urun, durum }: MarkaSonuc) => (
            <li
              key={urun.urun}
              className="flex flex-wrap items-center gap-2 rounded-lg border border-[var(--color-rule)] bg-white/[0.03] px-3 py-2"
            >
              <span className="text-sm font-bold text-[var(--color-ink)]">
                {urun.urun}
              </span>
              {durum === "onay-uyumlu" ? (
                <span className="inline-flex items-center gap-1 text-[10px] font-semibold px-2 py-0.5 rounded-full bg-[rgba(52,211,153,0.12)] text-[var(--color-ok)] border border-[rgba(52,211,153,0.3)]">
                  <BadgeCheck size={11} />
                  onay uyumlu
                </span>
              ) : (
                <span className="inline-flex items-center gap-1 text-[10px] font-semibold px-2 py-0.5 rounded-full bg-[rgba(251,191,36,0.1)] text-[var(--color-warn)] border border-[rgba(251,191,36,0.25)]">
                  <TriangleAlert size={11} />
                  viskozite uyuyor, onayı teyit et
                </span>
              )}
              <span className="text-[11px] text-[var(--color-ink-3)] ml-auto">
                {urun.onaylar.join(" · ")}
              </span>
            </li>
          ))}
        </ul>
      )}

      {marka && secili.length === 0 && (
        <p className="rounded-lg border border-[var(--color-rule)] bg-white/[0.03] px-3 py-2.5 text-xs text-[var(--color-ink-2)]">
          Bu motor için {marka} ürünlerinde uyumlu bulamadık. Kutu üzerindeki
          viskozite ve onay yazısından başka bir ürün kontrol edebilir veya
          başka marka seçebilirsin.
        </p>
      )}

      {!marka && (
        <p className="text-[11px] text-[var(--color-ink-3)]">
          Ürün listesi yaygın ürünlerden derlenmiştir; formülasyonlar
          değişebilir. Satın almadan önce kutu üzerindeki onay yazısını kontrol
          et.
        </p>
      )}
    </section>
  );
}
