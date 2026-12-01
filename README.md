# 🔮 Zoth Obsidian Tracker — Sovereign Second Brain, 5 Ecosystem Pillars & 80-Tool Verification Web App (`:8151`)

[![Sovereign Tier](https://img.shields.io/badge/Sovereign-Tier_0-D4AF37?style=for-the-badge&logo=shield&logoColor=black)](https://github.com/1nc0gn30)
[![Open Access](https://img.shields.io/badge/Access-100%25_Free_Unlocked-10B981?style=for-the-badge)](https://github.com/1nc0gn30)
[![Obsidian Vault](https://img.shields.io/badge/Vault-1%2C800%2B_Notes_%C2%B7_21_Canvases_%C2%B7_24_Bases-7C3AED?style=for-the-badge)](http://127.0.0.1:8151)
[![Verified Tools](https://img.shields.io/badge/Verified-80%2F80_PASS_Registry_Tools-38BDF8?style=for-the-badge)](http://127.0.0.1:8151)
[![Mobile APKs](https://img.shields.io/badge/Android_APKs-7_F--Droid_%26_Play_Store_Packages-F59E0B?style=for-the-badge)](http://127.0.0.1:8151)

**Zoth Obsidian Tracker (`zoth-obsidian-tracker`)** is the dedicated sovereign web workstation (`http://127.0.0.1:8151`) and Unicode `U+2800` Braille TUI harness engineered to inspect, verify, and navigate the **Obsidian Second Brain Vault** (`~/Documents/Obsidian Vault`) across **1,800+ Markdown notes**, **21 JSON Canvas 1.0 boards (`.canvas`)**, **24 Obsidian Relational Bases (`.base`)**, **5 Sovereign Ecosystem Pillars**, **7 Android / Wear OS APKs**, and **80 registered open-access developer & security tools**.

---

## 🚀 Five Sovereign Ecosystem Pillars & Mobile APK Matrix

1. **🌐 ZothNet v1.2.2 (`zothnet.nullai.tech` · `zml.nullai.tech`)**:
   - Fixed `1,280-byte` Sphinx Mixnet onion packets, ZML Sovereign Web (`zml.nullai.tech`), Vaelor L1 feeless Account-Lattice DAG (`◈ VLR`), Broadcast Mesh channels & 1-tap quick signals, **5 "Regular Joe" First Flight scenarios**, and **Android 17 PIE APK (`tech.nullai.zothnet`)** deployed across **Moto G 2025** hardware edge phones and multi-region VPS relay nodes.
2. **🖥️ ZothOS v3.4 & ZothOS-Lite (`zothos.nullai.tech`)**:
   - **A100 Desktop Hardening**, SquashFS deterministic `~/Desktop` launchers, dual **KDE Plasma 6 & XFCE4** sessions across 8 Rooms (`Forge` → `Sanctum`), **Xcursor (`Xcur`) binary integrity**, `SWCursor` / `KWIN_FORCE_SW_CURSOR=1` VM cursor visibility, and amnesic `toram` RAM-disk boot hygiene.
3. **⚡ Zoth Studio v2 (`zoth.nullai.tech` · `:3000`)**:
   - **72+ Sovereign Open-Access Tools**, **A100 3D Multi-Planet Star System** (`SOLARIS-PRIME` Dyson Core + 8 orbiting worlds), **Pantheon 21 Character Studio**, and **Adytum 22 Tarot 3D Diorama & Video-Game Engine (`/adytum`)**.
4. **🪐 World of Zoth & Zoth Civilization (`:8120` · `world-of-zoth.apk`)**:
   - **Pantheon 21 Character & RPG Ability Engine** (84 Q/W/E/R abilities + 21×21 synergy matrix), 3D Multi-Planet Star System exploration, autonomous multi-agent society simulation (`zoth-civilization` `:8120`), and native Android APK (`world-of-zoth.apk` / `tech.nullai.worldofzoth`).
5. **📱 1nc0gn30 Sovereign Hub (`1nc0gn30.si` · `nealfrazier.tech` · `nullai.tech`) & 7-APK Master Roadmap**:
   - Full F-Droid & Google Play Store release matrix for `ZothNet` (`tech.nullai.zothnet`), `ZothTerm` (`tech.nullai.zothterm`), `Zoth-Cursorz` (`tech.nullai.zothcursorz`), `World of Zoth` (`tech.nullai.worldofzoth`), `Spotter / FieldKit` (`tech.nullai.fieldkit`), `Zoth-Bot Wear OS` (`tech.nullai.zothbot.wear`), and `Zoth Signal Bridge` (`tech.nullai.signalbridge`).

---

## 🏛️ Architecture & Five Interactive Vault Modes

Shareable mode links: the `⧉ Copy Mode Link` control copies a `?mode=<panel>` URL (`tools|pillars|canon|canvases|bases`) that replays the exact vault mode on open (allowlist-validated, applied after registry data loads).

```mermaid
flowchart LR
    subgraph Vault["Obsidian Second Brain Vault (~/Documents/Obsidian Vault)"]
        A["76 Tool & Flagship Notes (Studio/Tools/*.md)"]
        B["Canon & Karpathy LLM Wiki (00 Home.md, 06-Wiki/*.md)"]
        C["20 JSON Canvas 1.0 Boards (*.canvas, Maps/*.canvas)"]
        D["23 Obsidian Relational Bases (*.base, Maps/*.base)"]
        P["5 Ecosystem Pillars & 7 Android APKs"]
    end
    subgraph Tracker["Zoth Obsidian Tracker (:8151 & CLI)"]
        E["server.py REST API (/api/tools, /api/pillars, /api/canon, /api/canvases, /api/bases, /api/verify/:id)"]
        F["60fps U+2800 Braille + Bayer 8x8 Dither Stage"]
        G["6-Step Developer & User Screenshot Gallery Inspector"]
        H["zoth-obsidian-tracker & zoth-obsidian-tracker-tui"]
    end
    Vault --> E
    P --> E
    E --> F
    E --> G
    E --> H
```

---

## 🚀 Quickstart & ZothOS CLI Commands

```bash
# Check tracker daemon health, 5 Ecosystem Pillars, 7 APKs & live Vault counts
zoth-obsidian-tracker --status

# Output machine-parseable JSON health payload
zoth-obsidian-tracker --json

# Inspect the 5 Ecosystem Pillars & 7-APK Master Roadmap from CLI
zoth-obsidian-tracker --pillars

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
| `/health` or `/api/health` | `GET` | Daemon status, vault path, verified tool count (`76`), pillars (`5`), and mobile APKs (`7`) |
| `/api/stats` or `/api/vault-summary` | `GET` | Complete vault statistics (`total_vault_notes`, `total_canvases`, `total_bases`, `ecosystem_pillars`, `mobile_apks`) |
| `/api/pillars` | `GET` | All 5 Sovereign Ecosystem Pillars and the 7-App Android APK / F-Droid / Google Play Store Master Roadmap |
| `/api/tools` | `GET` | Parsed YAML frontmatter + Markdown body for all 76 `Studio/Tools/*.md` + flagship notes |
| `/api/canon` | `GET` | Parsed root Canon, `06-Wiki/*.md`, `05-Telemetry/*.md` & Ecosystem Pillar notes |
| `/api/canvases` | `GET` | All 20 JSON Canvas 1.0 (`.canvas`) spatial boards |
| `/api/bases` | `GET` | All 23 Obsidian Relational Bases (`.base`) YAML schemas |
| `/api/verify/:tool_id` | `GET` | Live CLI `--help` execution, HTTP route probe, and thermal telemetry for `:tool_id` |

---

## ☕ Support & Patronage (100% Open-Access)

All tools in the Zoth Sovereign Arsenal are **100% free and open-access** with zero paywalls, zero blur locks, and zero license modals:

- **Stripe "Buy Us a Coffee"**: [https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X)
- **Solana Tip Address**: `GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK`

---

**Engineered by Neal Frazier Tech (@1nc0gn30) • [GitHub (zoth-obsidian-tracker)](https://github.com/1nc0gn30/zoth-obsidian-tracker) • [NullAI Platform](https://nullai.tech)**

## Sovereign Surfaces

_Machine-generated surface inventory (docs/tools/layerD_probe.py). Do not hand-edit; re-run the probe instead.

**What it does.** Zoth Obsidian Tracker — Zoth Obsidian Arsenal Tracker & Ecosystem Pillars CLI

**Category.** Swarm & Core  ·  **Version.** 1.2.0  ·  **Execution type.** `local_cli`

**Architecture & port.** Canonical source: `~/NullAITech/zoth-obsidian-tracker`. Assigned `localPort` **8151** (`http://127.0.0.1:8151`).

**ZothOS CLI usage.**

```bash
zoth-obsidian-tracker --help     # exit 0
zoth-obsidian-tracker --json     # exit 0
```

**Zoth Studio route.** https://zoth.nullai.tech/tools/zoth-obsidian-tracker

_Verified 2026-11-15 across the three install surfaces (`/usr/local/bin`, `~/.local/bin`, `zoth-os/config/includes.chroot/usr/local/bin`)._
