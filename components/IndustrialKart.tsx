"use client";

import type { Industrial } from "@/lib/types";
import OrnekVeriEtiketi from "./OrnekVeriEtiketi";

interface Props {
  industrial: Industrial;
}

export default function IndustrialKart({ industrial: i }: Props) {
  return (
    <div className="space-y-4">
      {/* Örnek veri etiketi */}
      {i.ornek_veri && <OrnekVeriEtiketi />}

      {/* Başlık */}
      <div className="bg-white rounded-xl border border-slate-200 p-5">
        <div className="flex flex-wrap items-start justify-between gap-3">
          <div>
            <h2 className="text-xl font-bold text-slate-800">
              {i.kategori_label}
            </h2>
            <p className="text-slate-500 text-sm mt-0.5">{i.uygulama}</p>
          </div>
          <span className="bg-blue-100 text-blue-700 text-sm font-semibold px-3 py-1 rounded-full">
            {i.yag.viskozite_sinifi}
          </span>
        </div>
      </div>

      {/* 1 — Viskozite ve Standartlar */}
      <Section baslik="🔵 Viskozite Sınıfı ve Standartlar">
        <div className="space-y-3">
          <div>
            <span className="text-2xl font-bold text-blue-600">
              {i.yag.viskozite_sinifi}
            </span>
            <p className="text-sm text-slate-600 mt-1">
              {i.yag.viskozite_aciklama}
            </p>
          </div>

          <div className="space-y-2 mt-3">
            {i.yag.standartlar.map((std) => (
              <div
                key={std}
                className="bg-slate-50 rounded-lg p-3 border border-slate-100"
              >
                <span className="font-semibold text-slate-800 text-sm">
                  {std}
                </span>
                {i.yag.standart_aciklamalari[std] && (
                  <p className="text-xs text-slate-500 mt-1">
                    {i.yag.standart_aciklamalari[std]}
                  </p>
                )}
              </div>
            ))}
          </div>
        </div>
      </Section>

      {/* 2 — Çalışma Koşulları */}
      <Section baslik="🌡️ Çalışma Koşulları">
        <div className="grid grid-cols-2 gap-3">
          <div className="bg-slate-50 rounded-lg p-3 border border-slate-100 text-center">
            <p className="text-xs text-slate-500 mb-1">Min. Sıcaklık</p>
            <p className="text-xl font-bold text-blue-600">
              {i.sicaklik_araligi[0]}°C
            </p>
          </div>
          <div className="bg-slate-50 rounded-lg p-3 border border-slate-100 text-center">
            <p className="text-xs text-slate-500 mb-1">Maks. Sıcaklık</p>
            <p className="text-xl font-bold text-orange-600">
              {i.sicaklik_araligi[1]}°C
            </p>
          </div>
        </div>
      </Section>

      {/* 3 — Kapasite ve Değişim */}
      <Section baslik="🔧 Kapasite ve Değişim">
        <div className="space-y-2">
          <div className="bg-slate-50 rounded-lg p-3 border border-slate-100">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wide">
              Kapasite
            </span>
            <p className="text-sm text-slate-700 mt-0.5">{i.kapasite_not}</p>
          </div>
          {i.degisim_saat && (
            <div className="bg-slate-50 rounded-lg p-3 border border-slate-100">
              <span className="text-xs font-semibold text-slate-500 uppercase tracking-wide">
                Değişim Aralığı
              </span>
              <p className="text-lg font-bold text-slate-800 mt-0.5">
                {i.degisim_saat.toLocaleString("tr-TR")}
                <span className="text-sm font-normal text-slate-500 ml-1">
                  çalışma saati
                </span>
              </p>
            </div>
          )}
        </div>
      </Section>

      {/* 4 — Uyarılar */}
      {i.uyarilar.length > 0 && (
        <Section baslik="⚠️ Kritik Uyarılar">
          <ul className="space-y-2">
            {i.uyarilar.map((u, idx) => (
              <li
                key={idx}
                className="flex gap-2 text-sm text-red-700 bg-red-50 rounded-lg px-3 py-2.5 border border-red-100"
              >
                <span className="mt-0.5 shrink-0">•</span>
                <span>{u}</span>
              </li>
            ))}
          </ul>
        </Section>
      )}

      {/* 5 — Bakım Notları */}
      <Section baslik="📅 Bakım Notları">
        <p className="text-sm text-slate-700">{i.bakim_notlari}</p>
      </Section>
    </div>
  );
}

function Section({
  baslik,
  children,
}: {
  baslik: string;
  children: React.ReactNode;
}) {
  return (
    <div className="bg-white rounded-xl border border-slate-200 p-5">
      <h3 className="font-semibold text-slate-700 mb-3 text-sm">{baslik}</h3>
      {children}
    </div>
  );
}
