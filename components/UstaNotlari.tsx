"use client";

import { BadgeCheck, Scale, ShieldAlert, Droplets, Wrench, FlaskConical } from "lucide-react";

// Ustalarin ve servislerin yaygin uyarlari — genel geçer, kaynaksiz sova yok.
// Icerik kapali listeydi; kullanicilarin sosyal medyada paylastigi klasik
// hatalardan (fiyata bakmak, viskozite degistirmek, fazla doldurmak) derlendi.
const NOTLAR = [
  {
    ikon: Scale,
    baslik: "Fiyata değil, onaya bak",
    metin:
      "Piyasada en yaygın hata: rastgele ucuz yağ almak. Yağın kutusunda üretici onayı (ör. Renault RN17, VW 507.00, Ford WSS-M2C913) yazmıyorsa motor için tasarlanmamıştır. Onay numarası yoksa etiket ne derse desin güvenme.",
  },
  {
    ikon: ShieldAlert,
    baslik: "Viskoziteyi kendi kafana göre değiştirme",
    metin:
      "Motor, tasarlandığı viskoziteyle çalışır. İnce yağ eski/yüksek kilometreli motorda sızıntı ve yağ tüketimini artırır; kalın yağ yağ kanallarını zorlar. Yüksek kilometreli motora aniden çok ince (0W-20 gibi) yağ koymak usta işidir, kulaktan dolma değil.",
  },
  {
    ikon: Droplets,
    baslik: "DPF'li dizelde düşük küllü yağ şart",
    metin:
      "Partikül filtreli dizellere ACEA C2/C3/C4 (düşük küllü) yağ konur. Yanlış yağ partikül filtreyi zamanla tıkar: önce lamba yanar, sonra güç düşer, yakıt tüketimi fırlar. Ustaların en çok gördüğü pahalı hata budur.",
  },
  {
    ikon: FlaskConical,
    baslik: "Fazla yağ da zarardır, az yağ gibi",
    metin:
      "Kapasitenin üstüne yağ koymak krankın yağı köpürtmesine ve basıncın düşmesine yol açar; keçelerden sızdırır. Yağı azar azar ekle, her eklemede çubuğu ölç — 'biraz daha olsun' demek contaya mal olur.",
  },
  {
    ikon: Wrench,
    baslik: "Her yağ değişiminde filtre de değişsin",
    metin:
      "Ustanın ilk kuralı: yağ yeniyse filtre de yeni olmalı. Eskimiş filtrenin içinden kirli yağ döner; ucuz/çakma filtre ilk yağ değişiminde sızdırır. Filtre takarken conta yağlanır, fanili sıkılır.",
  },
  {
    ikon: BadgeCheck,
    baslik: "Renk ve kokuya bakıp yağ değiştirme",
    metin:
      "Yağın kararması normaldir, kirli demek değildir. Renk/koku değil, kilometresi ve onayı önemlidir. Emin olamıyorsan yağ analizi yaptırmak, ustanın '46 numara koy geç' deme çağından çıktığının göstergesidir.",
  },
];

export default function UstaNotlari() {
  return (
    <section className="space-y-3" aria-label="Ustaların dikkat ettiği noktalar">
      <div className="flex items-center gap-2">
        <Wrench size={16} className="text-[var(--color-gold)]" />
        <h2 className="text-xs font-black uppercase tracking-widest text-[var(--color-ink)]">
          Ustaların Dikkat Ettiği Noktalar
        </h2>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
        {NOTLAR.map((n, i) => (
          <div
            key={n.baslik}
            style={{ "--i": Math.min(i, 5) } as React.CSSProperties}
            className="reveal bento rounded-xl border border-[var(--color-rule)] bg-white/[0.03] p-4"
          >
            <div className="flex items-center gap-2 mb-1.5">
              <n.ikon size={14} className="shrink-0 text-[var(--color-gold)]" />
              <h3 className="text-sm font-bold text-[var(--color-ink)]">{n.baslik}</h3>
            </div>
            <p className="text-xs leading-relaxed text-[var(--color-ink-2)]">{n.metin}</p>
          </div>
        ))}
      </div>
    </section>
  );
}
