# 🔮 Zoth Obsidian Tracker — Sovereign Second Brain & 72-Tool Verification Web App (`:8151`)

[![Sovereign Tier](https://img.shields.io/badge/Sovereign-Tier_0-D4AF37?style=for-the-badge&logo=shield&logoColor=black)](https://github.com/1nc0gn30)
[![Open Access](https://img.shields.io/badge/Access-100%25_Free_Unlocked-10B981?style=for-the-badge)](https://github.com/1nc0gn30)
[![Obsidian Vault](https://img.shields.io/badge/Vault-1%2C768%2B_Notes_%C2%B7_19_Canvases_%C2%B7_22_Bases-7C3AED?style=for-the-badge)](http://127.0.0.1:8151)
[![Verified Tools](https://img.shields.io/badge/Verified-72%2F72_PASS-38BDF8?style=for-the-badge)](http://127.0.0.1:8151)

**Zoth Obsidian Tracker (`zoth-obsidian-tracker`)** is the dedicated sovereign web workstation (`http://127.0.0.1:8151`) and Unicode `U+2800` Braille TUI harness engineered to inspect, verify, and navigate the **Obsidian Second Brain Vault** (`/home/zoth/Documents/Obsidian Vault`) across **1,768+ Markdown notes**, **19 JSON Canvas 1.0 boards (`.canvas`)**, **22 Obsidian Relational Bases (`.base`)**, and **72 verified open-access developer & security tools**.

---

## 🏛️ Architecture & Four Interactive Vault Modes

```mermaid
flowchart LR
    subgraph Vault["Obsidian Second Brain Vault (/home/zoth/Documents/Obsidian Vault)"]
        A["72 Tool Verification Notes (Studio/Tools/*.md)"]
        B["Canon & Karpathy LLM Wiki (00 Home.md, 06-Wiki/*.md)"]
        C["19 JSON Canvas 1.0 Boards (*.canvas, Maps/*.canvas)"]
        D["22 Obsidian Relational Bases (*.base, Maps/*.base)"]
    end
    subgraph Tracker["Zoth Obsidian Tracker (:8151 & CLI)"]
        E["server.py REST API (/api/tools, /api/canon, /api/canvases, /api/bases, /api/verify/:id)"]
        F["60fps U+2800 Braille + Bayer 8x8 Dither Stage"]
        G["6-Step Developer & User Screenshot Gallery Inspector"]
        H["zoth-obsidian-tracker & zoth-obsidian-tracker-tui"]
    end
    Vault --> E
    E --> F
    E --> G
    E --> H
```

### 1. 📁 Tools Explorer (`72/72 PASS`)
- **60fps Unicode `U+2800` 2×4 Sub-Pixel Braille + Ordered Bayer 8×8 Dither Stage**: Renders a deterministic mathematical SDF animation (`shield`, `dag`, `synapse`, `hex`, `quorum`, `tesseract`, `trefoil`, `metaballs`, `event_horizon`, `lissajous`, `dungeon_fov`, `globe_arcs`, `astrolabe`) tailored to each tool.
- **Live End-to-End Verification Runner (`/api/verify/:id`)**: Executes the real `/usr/local/bin/<tool> --help` binary, probes both the standalone workstation port and the Zoth Studio v2 God-Mode route (`:3000/tools/<id>`), and reads CPU thermal sensors.
- **6-Step Developer & User Visual Gallery**: Displays full-resolution captures for Step 1 (Install), Step 2 (CLI Discovery), Step 3 (TUI Execution), Step 4 (Standalone GUI), Step 5 (Active Task Execution), and Step 6 (Zoth Studio God-Mode).

### 2. 🏛️ Canon & Karpathy LLM Wiki Explorer (`/api/canon`)
- Browse and render root Canon documents (`00 Home.md`, `Zoth OS.md`, `Zoth Studio.md`, `30 Days of Linux Fundamentals.md`, `1nc0gn30 Sovereign Hub.md`, `ZothOS-Lite Web Desktop.md`, `Zoth Civilization & Pantheon 21.md`, `Adytum 22 Tarot 3D Engine.md`, `Public Surfaces.md`, `Repo vs Live OS.md`) and synthesized `06-Wiki/*.md` articles with 1-click `obsidian://open` deep-links.

### 3. 🧭 Spatial JSON Canvas 1.0 Inspector (`/api/canvases`)
- Inspect all 19 validated `.canvas` boards (`Canon.canvas`, `Rooms.canvas`, `Zoth Second Brain.canvas`, `Zoth 6 Mathematical Pillars.canvas`, `Vaelor Layer-1 Complete Architecture.canvas`, etc.) with node/edge counts, coordinates, and embedded Markdown/file links.

### 4. 📊 Obsidian Relational Bases Inspector (`/api/bases`)
- Inspect all 22 validated `.base` YAML database schemas (`Zoth 72 Sovereign Tools.base`, `Zoth Fleet & Daemons.base`, `Sovereign MCP Tools & Agent Catalog.base`, etc.) including filter rules, computed formulas, and view definitions.

---

## 🚀 Quickstart & ZothOS CLI Commands

```bash
# Check tracker daemon health & live Vault counts
zoth-obsidian-tracker --status

# Output machine-parseable JSON health payload
zoth-obsidian-tracker --json

# Launch the standalone web workstation on port 8151
zoth-obsidian-tracker --serve --port 8151

# Launch the 60fps Unicode U+2800 Braille TUI & Benchmark Harness
zoth-obsidian-tracker-tui
zoth-obsidian-tracker-tui --json

# Open the tracker dashboard in default browser
zoth-obsidian-tracker --open

# Trigger desktop Obsidian application to open the master tracker note
zoth-obsidian-tracker --obsidian
```

---

## 🔌 REST API Endpoints (`127.0.0.1:8151`)

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/health` or `/api/health` | `GET` | Daemon status, vault path, and verified tool count (`72`) |
| `/api/stats` or `/api/vault-summary` | `GET` | Complete vault statistics (`total_vault_notes`, `total_canvases`, `total_bases`, `total_screenshots`) |
| `/api/tools` | `GET` | Parsed YAML frontmatter + Markdown body for all 72 `Studio/Tools/*.md` notes |
| `/api/canon` | `GET` | Parsed root Canon & `06-Wiki/*.md` notes |
| `/api/canvases` | `GET` | All 19 JSON Canvas 1.0 (`.canvas`) spatial boards |
| `/api/bases` | `GET` | All 22 Obsidian Relational Bases (`.base`) YAML schemas |
| `/api/verify/:tool_id` | `GET` | Live CLI `--help` execution, HTTP route probe, and thermal telemetry for `:tool_id` |

---

## ☕ Support & Patronage (100% Open-Access)

All tools in the Zoth Sovereign Arsenal are **100% free and open-access** with zero paywalls, zero blur locks, and zero license modals:

- **Stripe "Buy Us a Coffee"**: [https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X)
- **Solana Tip Address**: `GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK`

---

**Engineered by 1nc0gn30 (@1nc0gn30) • [NullAI Platform](https://nullai.tech)**
