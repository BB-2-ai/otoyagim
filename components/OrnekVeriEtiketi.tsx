"use client";

export default function OrnekVeriEtiketi() {
  return (
    <div className="flex items-center gap-2 bg-[rgba(251,191,36,0.07)] border border-[rgba(251,191,36,0.25)] rounded-lg px-4 py-2.5 text-sm text-[var(--color-warn)]">
      <svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true" className="shrink-0">
        <path d="M8 1.5L15 14H1L8 1.5Z" stroke="currentColor" strokeWidth="1.5" strokeLinejoin="round" />
        <path d="M8 6V9.5" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
        <circle cx="8" cy="11.8" r="0.9" fill="currentColor" />
      </svg>
      <span>
        <strong>ABD örnek verisi</strong> — Bu kayıt ABD pazarından alınan
        örnektir; Türkiye'de satılan aynı adlı motordan farklı olabilir.
        Türkiye kaydımız yoksa yalnızca referans olarak gösterilir.
      </span>
    </div>
  );
}
