<h1 align="center">Zoth Obsidian Tracker</h1>

<p align="center">Local web app and CLI that lists, opens, and checks the Obsidian vault, its 5 ecosystem pillars, and its registered tools on <code>127.0.0.1:8151</code>.</p>

<p align="center">
  <a href="https://github.com/1nc0gn30/zoth-obsidian-tracker"><img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License: MIT"></a>
  <a href="http://127.0.0.1:8151"><img src="https://img.shields.io/badge/port-8151_loopback-blue?style=flat-square" alt="Port 8151 loopback"></a>
  <a href="http://127.0.0.1:8151/api/tools"><img src="https://img.shields.io/badge/tools-83_verified-lightgrey?style=flat-square" alt="83 verified tools"></a>
  <a href="http://127.0.0.1:8151/api/pillars"><img src="https://img.shields.io/badge/pillars_5-APKs_7-orange?style=flat-square" alt="5 pillars 7 APKs"></a>
</p>

<p align="center"><img src="public/og-banner.jpg" alt="Zoth Obsidian Tracker banner" width="720"></p>

| Tools (snapshot) | Vault notes (snapshot) | Pillars / APKs | Checks |
| --- | --- | --- | --- |
| 83 total (80 core), `pass_rate` 100% | 1,814 notes, 70 canon/wiki, 22 canvases, 25 bases | 5 pillars, 7 APKs | 0 console errors, 0 px overflow |

Counts are the `public/data/stats.json` snapshot. Live counts come from `server.py` (`load_all_tools`, `load_all_canon`, `load_all_canvases`, `load_all_bases`).

## 30-Second Quickstart

```bash
# 1. Start the server (default host 127.0.0.1, default port 8151)
python3 server.py --port 8151

# 2. Open the dashboard
python3 bin/zoth-obsidian-tracker --open
# or visit http://127.0.0.1:8151

# 3. Check health and registry counts
python3 bin/zoth-obsidian-tracker --status
python3 bin/zoth-obsidian-tracker --json --port 8151

# 4. List the 5 pillars and 7-APK roadmap
python3 bin/zoth-obsidian-tracker --pillars
```

No `package.json` exists in this repo; the runtime is `server.py` (stdlib only) plus the two files in `bin/`.

## How It Fits Together

Shareable mode links: the `⧉ Copy Mode Link` control copies a `?mode=<panel>` URL (`tools|pillars|canon|canvases|bases`) that replays the exact vault mode on open (allowlist-validated, applied after registry data loads).

```mermaid
flowchart LR
    subgraph Vault["Obsidian Vault (~/Documents/Obsidian Vault)"]
        A["Tool notes (Studio/Tools/*.md)"]
        B["Canon & wiki (00 Home.md, 06-Wiki/*.md, 05-Telemetry/*.md)"]
        C["JSON Canvas 1.0 boards (*.canvas)"]
        D["Relational Bases (*.base)"]
        P["5 Ecosystem Pillars & 7 Android APKs"]
    end
    subgraph Tracker["Tracker (server.py :8151, bin/*)"]
        E["REST API (/api/tools, /api/pillars, /api/canon, /api/canvases, /api/bases, /api/verify/:id)"]
        F["U+2800 Braille TUI (bin/zoth-obsidian-tracker-tui)"]
        G["Screenshot gallery inspector"]
        H["CLI (bin/zoth-obsidian-tracker)"]
    end
    Vault --> E
    P --> E
    E --> F
    E --> G
    E --> H
```

## CLI and API

| Surface | Command / Route | Notes |
| --- | --- | --- |
| CLI | `bin/zoth-obsidian-tracker --status` | Health, pillars, APKs, vault counts |
| CLI | `bin/zoth-obsidian-tracker --json [--port 8151]` | Machine-parseable health payload |
| CLI | `bin/zoth-obsidian-tracker --pillars [--json]` | 5 pillars + 7-APK roadmap |
| CLI | `bin/zoth-obsidian-tracker --serve --port 8151` | Run `server.py` daemon |
| CLI | `bin/zoth-obsidian-tracker --open` | Open `http://127.0.0.1:<port>` in browser |
| CLI | `bin/zoth-obsidian-tracker --obsidian` | Open master tracker note in Obsidian desktop |
| TUI | `bin/zoth-obsidian-tracker-tui [--json] [--benchmark] [--frames N]` | U+2800 Braille output and benchmark |
| Server | `python3 server.py [--host 127.0.0.1] [--port 8151]` | Loopback bind by default |
| `GET` | `/health`, `/api/health` | Status, vault basename, tool/pillar/APK counts, port |
| `GET` | `/api/stats`, `/api/vault-summary` | Vault statistics incl. `pass_rate`, `free_open_rate` |
| `GET` | `/api/pillars` | 5 pillars + `apk_roadmap` (7 entries) |
| `GET` | `/api/tools` | Parsed frontmatter + body for each tool note |
| `GET` | `/api/canon` | Root canon, `06-Wiki`, `05-Telemetry`, pillar notes |
| `GET` | `/api/canvases` | `.canvas` boards with node/edge counts |
| `GET` | `/api/bases` | `.base` files with raw YAML |
| `GET` | `/api/verify/:tool_id` | CLI `--help` run, route probe, screenshot refs, thermal line |
| `GET` | `/attachments/tools/:file` | JPEG/PNG bytes from vault attachments dir |
| `GET` | `/` | `public/index.html` dashboard |

Static fallback copies of the JSON payloads live in `public/data/` (`tools.json`, `canon.json`, `canvases.json`, `bases.json`, `pillars.json`, `stats.json`).

## Five Ecosystem Pillars

1. **ZothNet v1.2.2 & ZML Mesh** (`v1.2.2`) — 1,280-byte Sphinx Mixnet packets, ZML (`zml.nullai.tech`), Vaelor L1 Account-Lattice DAG, Broadcast Mesh channels, 5 First Flight scenarios, Android 17 PIE APK on Moto G 2025 and VPS relays.
2. **ZothOS v3.4 & ZothOS-Lite** (`v3.4.0`, `zothos.nullai.tech`) — A100 desktop setup, SquashFS `~/Desktop` launchers, KDE Plasma 6 and XFCE4 sessions across 8 rooms, Xcursor (`Xcur`) checks, `SWCursor` / `KWIN_FORCE_SW_CURSOR=1` cursor handling, `toram` RAM-disk boot option.
3. **Zoth Studio v2** (`v2.4.0`, `zoth.nullai.tech`, `:3000`) — 80 open-access tools, A100 3D Multi-Planet Star System (`SOLARIS-PRIME` + 8 worlds), Pantheon 21 Character Studio, Adytum 22 Tarot 3D Diorama and game engine (`/adytum`).
4. **World of Zoth & Zoth Civilization** (`v3.5.0`, `:8120`) — Pantheon 21 ability set (84 Q/W/E/R abilities, 21x21 synergy matrix), multi-planet exploration, multi-agent society simulation, Android APK `tech.nullai.worldofzoth`.
5. **1nc0gn30 Hub & 7-APK Roadmap** (`2026.11`, `1nc0gn30.si`, `nealfrazier.tech`, `nullai.tech`) — release matrix for F-Droid and Google Play Store (see table below).

| App | Package ID | Artifact | Status |
| --- | --- | --- | --- |
| ZothNet | `tech.nullai.zothnet` | `zothnet-v1.2.2-android17-pie.apk` | RELEASED v1.2.2 |
| ZothTerm | `tech.nullai.zothterm` | `zothterm-sovereign.apk` | VERIFIED READY |
| Zoth-Cursorz | `tech.nullai.zothcursorz` | `zoth-cursorz-pack.apk` | VERIFIED READY |
| World of Zoth | `tech.nullai.worldofzoth` | `world-of-zoth.apk` | RELEASED v3.5 |
| Spotter / FieldKit | `tech.nullai.fieldkit` | `spotter-fieldkit.apk` | FIELD VERIFIED |
| Zoth-Bot Wear OS | `tech.nullai.zothbot.wear` | `zoth-bot-wearos.apk` | VERIFIED READY |
| Zoth Signal Bridge | `tech.nullai.signalbridge` | `zoth-signal-bridge.apk` | VERIFIED READY |

## Support

All listed tools are free and open-access with no paywall or license modal:

- **Stripe "Buy Us a Coffee"**: [https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X)
- **Solana Tip Address**: `GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK`

<details>
<summary>Repository layout</summary>

```text
.
├── server.py                    # HTTP server + vault scanners + REST routes (default 127.0.0.1:8151)
├── bin/
│   ├── zoth-obsidian-tracker     # CLI: --status --pillars --json --serve --port --open --obsidian
│   └── zoth-obsidian-tracker-tui # TUI: U+2800 Braille output, --json --benchmark --frames
├── public/
│   ├── index.html               # dashboard (?mode=tools|pillars|canon|canvases|bases)
│   ├── og-banner.jpg            # share/hero banner
│   ├── data/                    # static JSON fallback (tools, canon, canvases, bases, pillars, stats)
│   ├── assets/                  # images, models, showreel, scenes_30s/
│   ├── recordings/              # per-tool .mp4 walkthroughs
│   └── vendor/marked.min.js     # local JS, no CDN
├── tests/
│   ├── test_tracker.py          # scanner, HTTP, static-file, CLI tests
│   └── test_mode_links.py       # ?mode= contract tests
├── netlify.toml                 # publishes public/, headers, /* -> /index.html
├── enrich_obsidian_notes.py
├── generate_6step_galleries.py
└── README.md
```

</details>

## Sovereign Surfaces

_Machine-generated surface inventory (docs/tools/layerD_probe.py). Do not hand-edit; re-run the probe instead._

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

## License

MIT. Engineered by Neal Frazier Tech ([@1nc0gn30](https://github.com/1nc0gn30)) · [NullAI Platform](https://nullai.tech) · [zoth-obsidian-tracker](https://github.com/1nc0gn30/zoth-obsidian-tracker)
