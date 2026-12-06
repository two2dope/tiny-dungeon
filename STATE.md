# STATE: Tiny Dungeon — The Ember Measure

**Data de Atualização:** 2026-12-06  
**Status do Projeto:** v1.3.0 Publicado (tag `v1.3.0` enviada a `origin/main`)  
**Repositório Remoto:** [https://github.com/two2dope/tiny-dungeon](https://github.com/two2dope/tiny-dungeon)  
**Branch Ativa:** `main` (sincronizada com `origin/main` + tag `v1.3.0`)

---

## 1. Visão Geral e Propósito

Adaptação digital tática de *Paper Dungeons* em 3D isométrico (*React Three Fiber / Three.js*) com **seletor de temas** (**Sengoku & Nanquim** ⇄ **Vesperfall Obsidian**), economia fiel de 3 dados por rodada, 7 mapas canônicos em múltiplas dimensões (`4×4`, `5×5`, `6×5`, `6×6`), retratos e miniaturas 2.5D do Google Flow, ambiente 360° em paralaxe, pipeline modular `.glb`, áudio procedural WebAudio e PWA offline-first.

---

## 2. Subsistemas Implementados e Verificados

| Subsistema | Módulo Principal | Testes / Validação | Status |
|---|---|---|---|
| **RNG Determinístico & Dados** | `src/engine/rng.ts`, `src/engine/dice.ts`, `src/engine/types.ts` | `tests/engine/dice.test.ts` | Concluído |
| **Comitiva, Poções & Afinidade** | `src/engine/heroes.ts` | `tests/engine/heroes.test.ts` | Concluído |
| **7 Mapas Multi-Dimensão & BFS** | `src/engine/dungeon.ts` (`4×4`, `5×5`, `6×5`, `6×6`) | `tests/engine/dungeon.test.ts` | Concluído |
| **Combate, Missões & Glória** | `src/engine/combat.ts`, `src/engine/scoring.ts` | `tests/engine/combat.test.ts`, `tests/engine/scoring.test.ts` | Concluído |
| **Store, Economia 3 Dados & Save** | `src/store/gameStore.ts` | `tests/store/gameStore.test.ts`, `tests/integration/gameLoop.test.ts` | Concluído |
| **Cena 3D, Biomas 7×2 & Câmera** | `src/components/canvas/DungeonCanvas.tsx`, `mapBiomes.ts`, `Environment360.tsx`, `Walls3D.tsx`, `proceduralTextures.ts` | `tests/components/DungeonCanvas.test.tsx`, `tests/engine/mapBiomes.test.ts` | Concluído |
| **Standees 2.5D & Pipeline `.glb`** | `standeeTextures.ts`, `glbRegistry.ts`, `public/assets/*`, `public/models/*.glb` | `tests/engine/standeeTextures.test.ts`, `tests/engine/glbRegistry.test.ts` | Concluído |
| **HUD 720p, Retratos & Skins UI** | `src/components/ui/*`, `src/styles/gui-skin.css`, `src/App.tsx` (`React.lazy`) | `tests/components/UI.test.tsx`, QA Chrome DevTools | Concluído |
| **Áudio Procedural (WebAudio)** | `src/audio/soundEngine.ts` | `npm run build` | Concluído |
| **PWA Offline-First & Contrato** | `public/manifest.webmanifest`, `public/sw.js`, `ARCHITECTURE.md`, `release.md` | `check_project_surface.py --offline --mobile` | Concluído |

---

## 3. Métricas de Validação e Saúde

- **Vitest Suite (`node ./node_modules/vitest/vitest.mjs run --maxWorkers=2`):** `15` arquivos de teste, `56/56` testes passando (`tests/components/DungeonCanvas.test.tsx` emite aviso `Multiple instances of Three.js being imported` no JSDOM).
- **TypeScript + Vite Build (`npm run build`):** `tsc` com `0` erros e **0 warnings de chunk**; shell inicial em `index` (`142.03 kB`), `vendor-react` (`155.35 kB`), e cena 3D carregada sob demanda via `React.lazy` em `DungeonCanvas` (`84.58 kB`), `vendor-r3f` (`156.37 kB`) e `vendor-three` (`690.41 kB`).
- **Segurança (`npm audit`):** `0` vulnerabilidades (`vitest` `^4.1.12`).
- **Surface Check (`game-over` `--offline --mobile`):** `[PASS]` com `0 finding(s)`.
- **Evidência Visual / Browser (Chrome DevTools MCP):** Validado ao vivo em `http://localhost:4173` (`1280×720` desktop e `390×844` mobile) para ambos os temas (**Sengoku** `M1`–`M7` e **Vesperfall Obsidian** `M1`/`M3`/`M4`/`M7` + Victory mobile), com `0` erros JS/WebGL/404 e `scrollHeight <= clientHeight` na sidebar.

---

## 4. Artefatos de Governança e Expansão

- Contrato arquitetural: [ARCHITECTURE.md](ARCHITECTURE.md)
- Regras web congeladas: [docs/web-guidance-rules.md](docs/web-guidance-rules.md)
- Receita de publicação: [release.md](release.md)
- Central de Prompts Flow: [docs/reference/google-flow-asset-prompts-ptbr.html](docs/reference/google-flow-asset-prompts-ptbr.html)
- Frente visual preservada: `assets/gerar-assets.ps1` e `assets/Gemini_Generated_Image_19k19i19k19i19k1.jpeg`
