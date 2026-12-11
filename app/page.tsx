"use client";

import { useState, useMemo } from "react";
import { quickSearch, getVehicleById } from "@/lib/data";
import {
  getAgacMarkalar,
  getAgacModeller,
  getAgacMotorlar,
  agacTrKayit,
  agacTrKonum,
} from "@/lib/agac";
import type { SearchResult } from "@/lib/types";
import VehicleKart from "@/components/VehicleKart";
import TrKart from "@/components/TrKart";
import TrFilo from "@/components/TrFilo";
import UstaNotlari from "@/components/UstaNotlari";
import GorusKutusu from "@/components/GorusKutusu";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

const YOK = "__none";

export default function Home() {
  const [searchQuery, setSearchQuery] = useState("");
  const [showSearchResults, setShowSearchResults] = useState(false);

  const [marka, setMarka] = useState("");
  const [model, setModel] = useState("");
  const [motorId, setMotorId] = useState("");

  const markas = getAgacMarkalar();
  const models = useMemo(() => (marka ? getAgacModeller(marka) : []), [marka]);
  const motors = useMemo(
    () => (marka && model ? getAgacMotorlar(marka, model) : []),
    [marka, model]
  );

  const selectedVehicle =
    motorId && !motorId.startsWith("tr:") ? getVehicleById(motorId) : undefined;
  const seciliTr = motorId.startsWith("tr:") ? agacTrKayit(motorId) : undefined;

  const searchResults = useMemo<SearchResult[]>(() => {
    if (!searchQuery || searchQuery.trim().length < 2) return [];
    return quickSearch(searchQuery).filter(
      (r) => r.type === "vehicle" || r.type === "tr"
    );
  }, [searchQuery]);

  function handleSearchBlur() {
    setTimeout(() => setShowSearchResults(false), 150);
  }

  function handleSearchResultClick(result: SearchResult) {
    setSearchQuery("");
    setShowSearchResults(false);
    if (result.type === "vehicle") {
      const v = result.data;
      setMarka(v.marka);
      setModel(v.model);
      setMotorId(v.id);
    } else if (result.type === "tr") {
      const k = result.data;
      const konum = agacTrKonum(k);
      setMarka(konum.marka);
      setModel(konum.model);
      setMotorId(`tr:${k.id}`);
    }
  }

  return (
    <div className="space-y-6">
      {/* Hızlı Arama */}
      <div className="relative">
        <div className="relative">
          <svg
            className="absolute left-4 top-1/2 -translate-y-1/2 text-[var(--color-ink-3)]"
            width="16"
            height="16"
            viewBox="0 0 16 16"
            fill="none"
            aria-hidden="true"
          >
            <circle cx="7" cy="7" r="5" stroke="currentColor" strokeWidth="1.8" />
            <path d="M11 11L14.5 14.5" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" />
          </svg>
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            onFocus={() => setShowSearchResults(true)}
            onBlur={handleSearchBlur}
            placeholder="Araç veya motor kodu ara... (örn: Golf, 5W-30, CRBC)"
            className="w-full pl-11 pr-4 py-4 rounded-2xl glass input-lit text-[var(--color-ink)] placeholder-[var(--color-ink-3)] text-sm focus:outline-none"
          />
        </div>

        {/* Arama Sonuçları Dropdown */}
        {showSearchResults && searchResults.length > 0 && (
          <div className="absolute top-full left-0 right-0 mt-1.5 rounded-2xl glass !bg-[rgba(23,27,33,0.97)] shadow-2xl z-50 overflow-hidden">
            <div className="p-2 max-h-64 overflow-y-auto space-y-1">
              {searchResults.map((result) => {
                if (result.type === "tr") {
                  const k = result.data;
                  return (
                    <button
                      key={`tr-${k.id}`}
                      onClick={() => handleSearchResultClick(result)}
                      className="w-full text-left px-3 py-2.5 rounded-lg hover:bg-white/[0.07] transition-colors duration-150"
                    >
                      <span className="text-sm font-semibold text-[var(--color-ink)]">
                        {k.marka} — {k.motor}
                      </span>
                      <span className="text-xs text-[var(--color-ok)] font-medium ml-2">
                        {k.yag.viskozite}
                      </span>
                      <span className="text-xs text-[var(--color-ink-3)] ml-2">
                        gerçek veri
                      </span>
                    </button>
                  );
                }
                if (result.type !== "vehicle") return null;
                const v = result.data;
                return (
                  <button
                    key={v.id}
                    onClick={() => handleSearchResultClick(result)}
                    className="w-full text-left px-3 py-2.5 rounded-lg hover:bg-white/[0.07] transition-colors duration-150"
                  >
                    <span className="text-sm font-semibold text-[var(--color-ink)]">
                      {v.marka} {v.model} {v.motor_tanimi}
                    </span>
                    <span className="text-xs text-[var(--color-gold)] font-medium ml-2">
                      {v.yag.viskozite}
                    </span>
                    <span className="text-xs text-[var(--color-ink-3)] ml-2">
                      {v.yil_aralik[0]}–{v.yil_aralik[1]}
                    </span>
                  </button>
                );
              })}
            </div>
          </div>
        )}

        {showSearchResults &&
          searchQuery.trim().length >= 2 &&
          searchResults.length === 0 && (
            <div className="absolute top-full left-0 right-0 mt-1.5 rounded-2xl glass !bg-[rgba(23,27,33,0.97)] shadow-2xl z-50 p-4 text-center text-sm text-[var(--color-ink-3)]">
              Sonuç bulunamadı
            </div>
          )}
      </div>

      {/* İki sütun: sol içerik + sağ görüş paneli */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 items-start">
        <div className="lg:col-span-2 space-y-6">
          {/* Seçim Alanları */}
          <div>
            <p className="text-sm text-[var(--color-ink-2)] mb-3">
              Marka, model ve motoru seçin — yağ bilgisi anında görünsün.
            </p>
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
              <div>
                <label className="label-caps block mb-1.5">Marka</label>
                <Select
                  value={marka || YOK}
                  onValueChange={(v) => {
                    setMarka(v === YOK ? "" : v);
                    setModel("");
                    setMotorId("");
                  }}
                >
                  <SelectTrigger className="w-full h-auto min-h-[42px] py-2.5 glass text-[var(--color-ink)] text-sm focus:ring-[rgba(245,166,35,0.5)] focus:ring-1 border-[var(--color-rule-strong)]">
                    <SelectValue placeholder="— Seçin —" />
                  </SelectTrigger>
                  <SelectContent className="!bg-[rgba(23,27,33,0.98)] border-[var(--color-rule-strong)] text-[var(--color-ink)]">
                    <SelectItem value={YOK} className="text-[var(--color-ink-3)]">
                      — Seçin —
                    </SelectItem>
                    {markas.map((m) => (
                      <SelectItem key={m} value={m}>
                        {m}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>

              <div>
                <label className="label-caps block mb-1.5">Model</label>
                <Select
                  value={model || YOK}
                  onValueChange={(v) => {
                    setModel(v === YOK ? "" : v);
                    setMotorId("");
                  }}
                  disabled={!marka}
                >
                  <SelectTrigger className="w-full h-auto min-h-[42px] py-2.5 glass text-[var(--color-ink)] text-sm focus:ring-[rgba(245,166,35,0.5)] focus:ring-1 border-[var(--color-rule-strong)] disabled:opacity-40">
                    <SelectValue placeholder="— Seçin —" />
                  </SelectTrigger>
                  <SelectContent className="!bg-[rgba(23,27,33,0.98)] border-[var(--color-rule-strong)] text-[var(--color-ink)]">
                    <SelectItem value={YOK} className="text-[var(--color-ink-3)]">
                      — Seçin —
                    </SelectItem>
                    {models.map((m) => (
                      <SelectItem key={m} value={m}>
                        {m}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>

              <div>
                <label className="label-caps block mb-1.5">Motor / Yıl</label>
                <Select
                  value={motorId || YOK}
                  onValueChange={(v) => setMotorId(v === YOK ? "" : v)}
                  disabled={!model}
                >
                  <SelectTrigger className="w-full h-auto min-h-[42px] py-2.5 glass text-[var(--color-ink)] text-sm focus:ring-[rgba(245,166,35,0.5)] focus:ring-1 border-[var(--color-rule-strong)] disabled:opacity-40">
                    <SelectValue placeholder="— Seçin —" />
                  </SelectTrigger>
                  <SelectContent className="!bg-[rgba(23,27,33,0.98)] border-[var(--color-rule-strong)] text-[var(--color-ink)]">
                    <SelectItem value={YOK} className="text-[var(--color-ink-3)]">
                      — Seçin —
                    </SelectItem>
                    {motors.map((m) => (
                      <SelectItem key={m.id} value={m.id}>
                        {m.label}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>
            </div>
          </div>

          {/* Türkiye Filosu — gerçek veri */}
          <TrFilo />

          {/* Ustaların dikkat ettiği noktalar */}
          <UstaNotlari />

          {/* Sonuç */}
          {seciliTr ? (
            <TrKart kayit={seciliTr} />
          ) : selectedVehicle ? (
            <VehicleKart vehicle={selectedVehicle} />
          ) : (
            <div className="glass rounded-2xl p-10 text-center">
              <svg className="mx-auto mb-3 text-[var(--color-ink-3)]" width="36" height="36" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M3 13L5 7.5C5.3 6.6 6.1 6 7 6H17C17.9 6 18.7 6.6 19 7.5L21 13" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
                <rect x="2.5" y="13" width="19" height="5" rx="1.5" stroke="currentColor" strokeWidth="1.6" />
                <circle cx="6.5" cy="18" r="1.6" fill="currentColor" />
                <circle cx="17.5" cy="18" r="1.6" fill="currentColor" />
              </svg>
              <p className="text-sm text-[var(--color-ink-3)] max-w-xs mx-auto">
                Araç bilgilerini görmek için yukarıdan marka, model ve motor seçin.
              </p>
            </div>
          )}
        </div>

        {/* Sağ panel — Görüş Bildir */}
        <aside className="lg:col-span-1">
          <GorusKutusu />
        </aside>
      </div>
    </div>
  );
}
