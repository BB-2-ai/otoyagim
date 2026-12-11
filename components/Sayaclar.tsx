"use client";

import { useEffect, useState } from "react";
import { getMarkas, vehicles } from "@/lib/data";

function Sayaclar() {
  const [arac, setArac] = useState(0);
  const [marka, setMarka] = useState(0);

  // Gerçek verilerden hesaplanır — yeni araç eklendiginde sayac otomatik güncellenir
  const hedefArac = vehicles.length;
  const hedefMarka = getMarkas().length;

  useEffect(() => {
    const azalt = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (azalt) {
      setArac(hedefArac);
      setMarka(hedefMarka);
      return;
    }
    let iptal = false;
    const sure = 1300;
    const baslangic = performance.now();
    function adim(t: number) {
      if (iptal) return;
      const x = Math.min(1, (t - baslangic) / sure);
      const ease = 1 - Math.pow(1 - x, 3); // ease-out
      setArac(Math.round(hedefArac * ease));
      setMarka(Math.round(hedefMarka * ease));
      if (x < 1) requestAnimationFrame(adim);
    }
    requestAnimationFrame(adim);
    return () => {
      iptal = true;
    };
  }, [hedefArac, hedefMarka]);

  return (
    <p className="mb-4 text-base sm:text-2xl font-black uppercase tracking-[0.14em] text-[var(--color-gold)]">
      Oto motor yağı rehberi &middot;{" "}
      <span className="tabular-nums text-white">{arac.toLocaleString("tr-TR")}</span>{" "}
      araç &middot;{" "}
      <span className="tabular-nums text-white">{marka}</span> marka
    </p>
  );
}

export default Sayaclar;
