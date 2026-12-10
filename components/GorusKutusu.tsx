"use client";

import { useState } from "react";

type Durum = "bos" | "gonderiliyor" | "gonderildi" | "hata";

export default function GorusKutusu() {
  const [mesaj, setMesaj] = useState("");
  const [iletisim, setIletisim] = useState("");
  const [web, setWeb] = useState(""); // gizlenmiş spam tuzağı
  const [durum, setDurum] = useState<Durum>("bos");
  const [hataMetni, setHataMetni] = useState("");

  async function gonder(e: React.FormEvent) {
    e.preventDefault();
    if (mesaj.trim().length < 3) {
      setDurum("hata");
      setHataMetni("Lütfen önce görüşünüzü yazın.");
      return;
    }
    setDurum("gonderiliyor");
    setHataMetni("");
    try {
      const yanit = await fetch("/api/geri-bildirim", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ mesaj, iletisim, web }),
      });
      const veri = await yanit.json();
      if (veri.ok) {
        setDurum("gonderildi");
        setMesaj("");
        setIletisim("");
      } else {
        setDurum("hata");
        setHataMetni(veri.hata ?? "Gönderilemedi; sonra deneyin.");
      }
    } catch {
      setDurum("hata");
      setHataMetni("Bağlantı hatası; sonra deneyin.");
    }
  }

  return (
    <section className="glass rounded-2xl p-5">
      <div className="gold-rule w-8 mb-3" aria-hidden="true" />
      <h2 className="label-caps mb-1">Görüş Bildir</h2>
      <p className="text-sm text-[var(--color-ink-2)] mb-4">
        Beğendiniz mi, ne eksik, ne olsun? Yazın — görüşünüz siteyi
        geliştirmemiz için bize kayıtlı olarak ulaşır.
      </p>

      {durum === "gonderildi" ? (
        <div
          role="status"
          className="rounded-lg px-4 py-3 text-sm text-[var(--color-ok)] bg-[rgba(52,211,153,0.08)] border border-[rgba(52,211,153,0.25)]"
        >
          Teşekkürler, görüşünüz kaydedildi. ✅
        </div>
      ) : (
        <form onSubmit={gonder} className="space-y-3">
          <textarea
            value={mesaj}
            onChange={(e) => setMesaj(e.target.value)}
            rows={3}
            maxLength={2000}
            placeholder="Görüşünüzü, isteğinizi veya önerinizi yazın..."
            aria-label="Görüşünüz"
            className="w-full px-3 py-2.5 rounded-xl bg-white/[0.04] border border-[var(--color-rule-strong)] text-[var(--color-ink)] placeholder-[var(--color-ink-3)] text-sm focus:outline-none focus:border-[rgba(245,166,35,0.6)] transition-colors duration-150 resize-none"
          />
          <div className="flex flex-wrap items-center gap-2">
            <input
              type="text"
              value={iletisim}
              onChange={(e) => setIletisim(e.target.value)}
              placeholder="İletişim (isteğe bağlı — telefon veya e-posta)"
              aria-label="İletişim bilgisi (isteğe bağlı)"
              className="flex-1 min-w-[200px] px-3 py-2 rounded-xl bg-white/[0.04] border border-[var(--color-rule-strong)] text-[var(--color-ink)] placeholder-[var(--color-ink-3)] text-sm focus:outline-none focus:border-[rgba(245,166,35,0.6)] transition-colors duration-150"
            />
            <input
              type="text"
              value={web}
              onChange={(e) => setWeb(e.target.value)}
              tabIndex={-1}
              autoComplete="off"
              aria-hidden="true"
              className="hidden"
            />
            <button
              type="submit"
              disabled={durum === "gonderiliyor"}
              className="px-5 py-2 rounded-xl bg-[var(--color-gold)] text-[#0A0B0D] font-bold text-sm hover:bg-[#FFB733] active:translate-y-px transition-colors duration-150 disabled:opacity-50 disabled:cursor-wait focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--color-gold)]"
            >
              {durum === "gonderiliyor" ? "Gönderiliyor..." : "Gönder"}
            </button>
          </div>
          {durum === "hata" && (
            <p role="alert" className="text-xs text-[var(--color-danger)]">
              {hataMetni}
            </p>
          )}
        </form>
      )}
    </section>
  );
}
