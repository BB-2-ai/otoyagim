"use client";

import { useEffect, useRef, useState } from "react";

// Sayı belirmesi: kutu görünür olunca 0'dan hedefe sayar.
// prefers-reduced-motion'da doğrudan hedefi gösterir.
export function useSayac(hedef: number | null) {
  const ref = useRef<HTMLParagraphElement | null>(null);
  const [deger, setDeger] = useState<number | null>(hedef === null ? null : 0);

  useEffect(() => {
    if (hedef === null) return;
    const el = ref.current;
    if (!el) return;

    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      setDeger(hedef);
      return;
    }

    let raf = 0;
    const observer = new IntersectionObserver(
      (girdiler) => {
        if (!girdiler[0].isIntersecting) return;
        observer.disconnect();
        const bas = performance.now();
        const sure = 900;
        const adim = (t: number) => {
          const p = Math.min(1, (t - bas) / sure);
          setDeger(hedef * (1 - Math.pow(1 - p, 3))); // ease-out
          if (p < 1) raf = requestAnimationFrame(adim);
        };
        raf = requestAnimationFrame(adim);
      },
      { threshold: 0.4 }
    );
    observer.observe(el);
    return () => {
      observer.disconnect();
      cancelAnimationFrame(raf);
    };
  }, [hedef]);

  return { ref, deger };
}

// Kapasiteyi guzel bicimlendir: tam sayi ya da 1 hane
export function litreYaz(d: number): string {
  return Number.isInteger(d) ? String(d) : d.toFixed(1);
}
