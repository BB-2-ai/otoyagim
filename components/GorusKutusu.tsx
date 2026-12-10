"use client";

import { useEffect, useState } from "react";

type Durum = "bos" | "gonderiliyor" | "gonderildi" | "hata";

interface Gorus {
  mesaj: string;
  tarih: string;
}

export default function GorusKutusu() {
  const [mesaj, setMesaj] = useState("");
  const [iletisim, setIletisim] = useState("");
  const [web, setWeb] = useState(""); // gizlenmiş spam tuzağı
  const [durum, setDurum] = useState<Durum>("bos");
  const [hataMetni, setHataMetni] = useState("");
  const [gorusler, setGorusler] = useState<Gorus[]>([]);

  function gorusleriCek() {
    fetch("/api/geri-bildirim")
      .then((r) => r.json())
      .then((v) => {
        if (v.ok && Array.isArray(v.gorusler)) setGorusler(v.gorusler);
      })
      .catch(() => {});
  }

  useEffect(() => {
    gorusleriCek();
  }, []);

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
        gorusleriCek();
        setTimeout(() => setDurum("bos"), 4000);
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
    <section className="glass rounded-2xl p-5 lg:sticky lg:top-20">
      <div className="gold-rule w-8 mb-3" aria-hidden="true" />
      <h2 className="label-caps mb-1">Görüş Bildir</h2>
      <p className="text-sm text-[var(--color-ink-2)] mb-4">
        Ne eksik, ne olsun? Görüşünüz bize kayıtlı ulaşır.
      </p>

      {durum === "gonderildi" ? (
        <div
          role="status"
          className="mb-3 rounded-lg px-4 py-3 text-sm text-[var(--color-ok)] bg-[rgba(52,211,153,0.08)] border border-[rgba(52,211,153,0.25)]"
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
            placeholder="Görüşünüzü yazın..."
            aria-label="Görüşünüz"
            className="w-full px-3 py-2.5 rounded-xl bg-white/[0.04] border border-[var(--color-rule-strong)] text-[var(--color-ink)] placeholder-[var(--color-ink-3)] text-sm focus:outline-none focus:border-[rgba(245,166,35,0.6)] transition-colors duration-150 resize-none"
          />
          <div className="space-y-2">
            <input
              type="text"
              value={iletisim}
              onChange={(e) => setIletisim(e.target.value)}
              placeholder="İletişim (isteğe bağlı)"
              aria-label="İletişim bilgisi (isteğe bağlı)"
              className="w-full px-3 py-2 rounded-xl bg-white/[0.04] border border-[var(--color-rule-strong)] text-[var(--color-ink)] placeholder-[var(--color-ink-3)] text-sm focus:outline-none focus:border-[rgba(245,166,35,0.6)] transition-colors duration-150"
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
              className="w-full px-5 py-2 rounded-xl bg-[var(--color-gold)] text-[#0A0B0D] font-bold text-sm hover:bg-[#FFB733] active:translate-y-px transition-colors duration-150 disabled:opacity-50 disabled:cursor-wait focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[var(--color-gold)]"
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

      {/* Son gelen görüşler */}
      {gorusler.length > 0 && (
        <div className="mt-5 pt-4 border-t border-[var(--color-rule)]">
          <p className="label-caps mb-3">Son Görüşler</p>
          <ul className="space-y-2.5">
            {gorusler.map((g, i) => (
              <li
                key={i}
                className="text-xs text-[var(--color-ink-2)] bg-white/[0.03] border border-[var(--color-rule)] rounded-lg px-3 py-2"
              >
                <span className="line-clamp-3">{g.mesaj}</span>
                {g.tarih && (
                  <span className="block mt-1 text-[10px] text-[var(--color-ink-3)]">
                    {g.tarih}
                  </span>
                )}
              </li>
            ))}
          </ul>
        </div>
      )}
    </section>
  );
}
