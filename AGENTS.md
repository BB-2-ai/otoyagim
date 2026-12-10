# Proje Açılış Talimatı

Yeni oturumda işe başlamadan önce şu dosyaları sırayla oku:

1. `../../AGENTS.md` — ortak BEYİN kuralları.
2. `_SISTEM/PROGRESS.md` — bu projenin güncel adımı.
3. `_SISTEM/SOHBET_LOG/bellek.md` — projenin kararları ve teknik geçmişi.

## Proje ve BEYİN kayıtlarını ayrı tut

- Projeye özel kararları ve teknik geçmişi yalnızca bu projenin `_SISTEM/SOHBET_LOG/bellek.md` dosyasına yaz.
- Sistem genelindeki kararları BEYİN'e yaz; proje teknik geçmişini oraya kopyalama.
- BEYİN bu proje belleğine kısa bir yönlendirme tutabilir.

<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

<!-- BEGIN:nextjs-agent-upgrade -->

## Next.js upgrade reminders

Upgrade reminders emitted by this project's installed Next.js CLI during `next dev` or `next build` are part of the `experimental.agentUpgrade` workflow. Follow these reminders' instructions while respecting user instructions declining upgrades.

<!-- END:nextjs-agent-upgrade -->
