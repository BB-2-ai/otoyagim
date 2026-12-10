import type { Metadata, Viewport } from "next";
import "./globals.css";
import Sayaclar from "@/components/Sayaclar";

export const metadata: Metadata = {
  title: "OtoYağım — Oto motor yağı rehberi",
  description:
    "Aracınızın markasını, modelini ve motorunu seçin; doğru yağ, viskozite, kapasite ve bakım bilgisine anında ulaşın. 3.228 araç, 21 marka.",
  keywords: [
    "oto motor yağı",
    "araç yağı rehberi",
    "viskozite",
    "yağ kapasitesi",
    "5W-30",
    "araba motor yağı",
  ],
  openGraph: {
    title: "OtoYağım — Oto motor yağı rehberi",
    description:
      "3.228 araç, 21 marka: marka-model-motor seçin, doğru yağ ve bakım bilgisi anında gelsin.",
    type: "website",
    locale: "tr_TR",
    images: ["/hero-araba.jpg"],
  },
};

const SITE_JSONLD = {
  "@context": "https://schema.org",
  "@type": "WebSite",
  name: "OtoYağım",
  alternateName: "Oto motor yağı rehberi",
  description:
    "Araç marka, model ve motoruna göre doğru motor yağı, viskozite, kapasite ve bakım aralığı rehberi. 3.228 araç, 21 marka.",
  inLanguage: "tr",
  about: { "@type": "Thing", name: "Oto motor yağı" },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="tr">
      <body className="min-h-screen">
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(SITE_JSONLD) }}
        />
        {/* Header — koyu cam */}
        <header className="sticky top-0 z-40 border-b border-[var(--color-rule)] bg-[rgba(10,11,13,0.72)] backdrop-blur-md">
          <div className="max-w-5xl mx-auto px-4 h-14 flex items-center justify-between">
            <div className="flex items-center gap-2.5">
              <svg width="18" height="22" viewBox="0 0 18 22" fill="none" aria-hidden="true">
                <path
                  d="M9 1C9 1 2 9.2 2 13.6C2 17.7 5.1 21 9 21C12.9 21 16 17.7 16 13.6C16 9.2 9 1 9 1Z"
                  fill="var(--color-gold)"
                />
                <path
                  d="M6 13.5C6 15.9 7.3 17.6 9.2 18.1"
                  stroke="#0A0B0D"
                  strokeWidth="1.6"
                  strokeLinecap="round"
                  fill="none"
                />
              </svg>
              <span className="text-[13px] font-black uppercase tracking-[0.18em] text-[var(--color-ink)] leading-tight">
                Oto<span className="text-[var(--color-gold)]">Yağım</span>
              </span>
            </div>
            <span className="label-caps hidden sm:block">
              Araç yağ rehberi
            </span>
          </div>
        </header>

        {/* Hero — gerçek araba fotoğrafı, alttan sayfa zeminine eriyen karartma */}
        <section className="relative overflow-hidden">
          <div
            className="absolute inset-0 bg-cover bg-center"
            style={{ backgroundImage: "url('/hero-araba.jpg')" }}
            aria-hidden="true"
          />
          <div
            className="absolute inset-0"
            style={{
              background:
                "linear-gradient(180deg, rgba(10,11,13,0.55) 0%, rgba(10,11,13,0.35) 40%, rgba(10,11,13,0.92) 82%, var(--color-bg) 100%)",
            }}
            aria-hidden="true"
          />
          <div className="relative max-w-5xl mx-auto px-4 pt-16 pb-20 sm:pt-24 sm:pb-28">
            <Sayaclar />
            <h1 className="text-4xl sm:text-6xl font-black tracking-tight text-white leading-[1.05] [overflow-wrap:anywhere]">
              Oto<span className="text-[var(--color-gold)]">Yağım</span>
            </h1>
            <p className="mt-4 text-sm sm:text-base text-[var(--color-ink-2)] max-w-md">
              Doğru yağ, iki tıklamada. Marka, model, motor — gerisi hazır.
            </p>
          </div>
        </section>

        {/* Main */}
        <main className="max-w-5xl mx-auto px-4 pb-6 -mt-6 relative z-10">
          {children}
        </main>

        {/* Footer */}
        <footer className="mt-12 border-t border-[var(--color-rule)]">
          <div className="max-w-5xl mx-auto px-4 py-6 text-center text-xs text-[var(--color-ink-3)]">
            <p>
              Veriler <strong className="text-[var(--color-ink-2)]">üretici dokümanları ve servis kaynaklarından doğrulanmıştır</strong>;
              işlem öncesi yine de aracınızın resmi kullanım kılavuzunu kontrol edin.
            </p>
            <p className="mt-1">
              <a href="mailto:bb.studio.909@gmail.com" className="hover:text-[var(--color-gold)] underline decoration-dotted underline-offset-4">
                bb.studio.909@gmail.com
              </a>
            </p>
            <p className="mt-1">
              OtoYağım &copy; {new Date().getFullYear()} — <strong className="text-[var(--color-ink-2)]">Banu Baki</strong> tarafından <strong className="text-[var(--color-ink-2)]">B&amp;B Studio</strong>'da yapıldı.
            </p>
          </div>
        </footer>
      </body>
    </html>
  );
}
