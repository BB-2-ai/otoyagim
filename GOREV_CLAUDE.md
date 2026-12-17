# CLAUDE GÖREVİ — OtoYağım arayüz modernizasyonu

## handoff (Banu copies this line as-is; machine-to-machine, English only)
Read 04_projeler/22_ybs/GOREV_CLAUDE.md and execute the task; the functional work described in "current state" is already done, merged and live — do not redo it; your job is the UI review + modernization.

## approved
yes, for local development and review. Do NOT push to main / do NOT touch the live site (otoyagim.vercel.app) until Banu says "okey" explicitly.

## project
OtoYağım — Next.js app in this folder (`04_projeler/22_ybs`), live at https://otoyagim.vercel.app.
What it does: a car owner selects make/model/engine and gets the correct engine oil spec; with the latest update she can also pick which oil brands to be recommended (e.g. only Motul or Castrol), and the site answers honestly when a brand does not fit.

## current state (already implemented on 2026-12-17; treat as done, do not regress it)
- 10 new Turkey-market engine records added (VW Türkiye sold engines; US engine mixing fixed). US-sourced records are explicitly labeled "ABD örnek verisi".
- Oil brand selection: `lib/yag_markalari.ts` + `components/YagMarkaSecimi.tsx`, wired into `TrKart`; per-brand fit checked, incompatible combinations get an honest "does not fit" message instead of a forced recommendation.
- Brand/product data lives in `data/yag_markalari.json` (28 products, `guncelleme: 2026-12-17`) so it can be updated WITHOUT code changes.
- Integrity gate: `scripts/veri_saglam.py` — HATA means exit 1 (never ship to live), unverified records produce UYARI. Unverified TR records must stay visibly flagged until confirmed against owner's manuals.
- BANU'S DATA LAWS (absolute, break nothing below): no wrong information ever; missing info is better than wrong info; all data must be updatable without code edits.
- 2 commits already pushed to main by Banu's approval (live 200 OK). Work on a branch or locally as you prefer; only the UI is yours to change.

## your task
1. Open and use the site (local dev server; then optionally compare with live). Review the CURRENT interface like a design critic: what looks dated, cluttered, unclear, or untrustworthy. Be honest and specific — Banu asked for criticism first, beautification second.
2. Then modernize the UI. Goals: feel modern and trustworthy (this site sells CORRECTNESS — the interface must radiate that), clean mobile experience, fast, Turkish-language copy stays natural.
3. Scope guard: change presentation (components, styles, layout, micro-interactions), not the data layer. Do not modify `data/yag_markalari.json`, `lib/`, `scripts/` logic, or the verification labels. If a UI change would require touching data rules, stop and note it in the report instead.
4. Run `npx tsc -b` (or the project's build) and the dev server; verify no regression in the selection flow (make/model/engine -> oil -> brand choice -> honest incompatible message).

## what this site must deliver (Banu's expectations — design toward these)
- A car owner gets the right oil spec in under a minute, on a phone, without knowing jargon.
- Trust: every piece of info traceable; unverified data visibly flagged; no invented compatibility.
- Brand choice is a first-class feature, not a hidden option.
- Maintenance/updates must stay possible without a developer (data file discipline).

## rules
- Free exploration: you may read any file under `04_projeler/`.
- Work only inside `04_projeler/22_ybs`.
- Keep `_SISTEM/PROGRESS.md` and `_SISTEM/SOHBET_LOG/bellek.md` updated as you work.
- Final say on design belongs to Banu; leave the site previewable locally and tell her how to open it.

## report
Key-value, English, max 8 lines: UI criticism list, what you changed, how to preview, what is left open.

## DATA MANDATE (Banu's new order, 2026-12-17, applies on top of everything above)
Banu saw the "Örnek Veri / demo" banner and ruled: EXAMPLE DATA MUST NEVER REACH ANY USER. This app will be used worldwide; every vehicle must eventually carry REAL, sourced data. The system must never break.
- Already enforced by Vibe in `lib/data.ts`: `vehicles` and `industrials` are filtered at the boundary — `ornek_veri: true` records never feed any list, search or counter. Do not undo this filter.
- The US/EU example records stay on disk in `data/` ONLY as reference for the real-data program; they must not be re-exposed anywhere in the UI.
- Your UI work continues on top of this: with example data hidden, some sections (industrial, non-TR models) may be empty or sparse — design honest empty states ("bu model için kayıt hazırlanıyor" style), never fake content.
- Real-data program (next stage, after UI approval): build the pipeline for adding real, sourced, per-market records into the TR-data structure (`kaynak`/`dogrulandi` discipline, `scripts/veri_saglam.py` gate stays). Do NOT invent data; a record enters only with a source.

## STAGE: TR COMPLETENESS (first release scope, 2026-12-17)
Banu's decision: first release = TURKEY complete and correct. Worldwide comes later.
- Goal: every make/model/engine sold new in Türkiye (focus 2015–2026, plus the most common older fleet like Doblo, Kangoo, Master, Transit, Sprinter) has a real oil record with a source.
- Priority order (by Turkish market share): 1) Fiat/Tofaş (Egea, Doblo, Fiorino, 500), 2) Renault/Dacia (add Taliant — missing today), 3) Ford (add Tourneo, Ranger, Territory), 4) VW group (add Tiguan, Caddy, Amarok, Kamiq, Karoq, Superb, Arona, Tarraco, Q3, A4), 5) Toyota/Hyundai/Kia (add i30, Kona, Elantra, Stonic, Aygo X, Corolla HB variants), 6) Opel (Crossland, Grandland, Combo), 7) Peugeot/Citroen (Partner, Rifter, C4 Cactus, C5 Aircross), 8) Mercedes B-Class + remaining engines, 9) remaining brands (Honda CR-V, Suzuki Vitara, Nissan Navara, MG, Chery if sourced).
- Wave discipline (same as tr_dalga3.py): one wave = one brand group; each record carries kaynak (owner's manual / official document) and dogrulandi:false until confirmed; run scripts/veri_saglam.py after every wave — HATA blocks release.
- Unverified records may appear in the UI ONLY with the visible "· doğrulanmadı" label (existing behavior). No record without a source.
- Do not break the lib/data.ts example-data filter. Do not push without Banu's "okey".
