"use client";

import { useEffect, useState } from "react";

function Sayaclar() {
  const [arac, setArac] = useState(0);
  const [marka, setMarka] = useState(0);

  useEffect(() => {
    const azalt = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (azalt) {
      setArac(3228);
      setMarka(21);
      return;
    }
    let iptal = false;
    const sure = 1300;
    const baslangic = performance.now();
    function adim(t: number) {
      if (iptal) return;
      const x = Math.min(1, (t - baslangic) / sure);
      const ease = 1 - Math.pow(1 - x, 3); // ease-out
      setArac(Math.round(3228 * ease));
      setMarka(Math.round(21 * ease));
      if (x < 1) requestAnimationFrame(adim);
    }
    requestAnimationFrame(adim);
    return () => {
      iptal = true;
    };
  }, []);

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
