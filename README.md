# Zoth Sovereign Arsenal — Obsidian Verification & Test Tracker

[![Sovereign Tier](https://img.shields.io/badge/Sovereign-Tier_0-D4AF37?style=for-the-badge&logo=shield&logoColor=black)](https://github.com/1nc0gn30)
[![Open Access](https://img.shields.io/badge/Access-100%25_Free_Unlocked-10B981?style=for-the-badge)](https://github.com/1nc0gn30)
[![Verified Tools](https://img.shields.io/badge/Verified-72%2F72_PASS-38BDF8?style=for-the-badge)](http://127.0.0.1:8151)
[![Zero Paywalls](https://img.shields.io/badge/Paywalls-0%25_Zero_Locks-D4AF37?style=for-the-badge)](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X)

Dedicated sovereign web dashboard and interactive inspection suite configured specifically to display the entire verification matrix, test logs, how-to guides, and 148 embedded dual-viewport screenshots created inside the **Obsidian Second Brain Vault** (`/home/zoth/Documents/Obsidian Vault/`).

---

## ⚡ What It Does

- **Real-Time Obsidian Sync**: Reads directly from `/home/zoth/Documents/Obsidian Vault/Studio/Tools/*.md` and streams attachments from `/home/zoth/Documents/Obsidian Vault/attachments/tools/`.
- **Dual-Screenshot Inspector**: Displays side-by-side high-resolution captures of the standalone workstation (`:port`) and the Zoth Studio v2 God-Mode route (`:3000/tools/<id>`).
- **Live Test Matrix**: Records real CLI output (`returncode 0`), HTTP endpoint status, zero horizontal page clipping (`overflowPx: 0`), and clean browser consoles (`consoleErrors: 0`).
- **Deep Linking**: 1-click links to launch the live workstation, jump into the unified studio route, or trigger native `obsidian://open` deep links to the exact note in the desktop Obsidian app.
- **100% Free & Open-Access**: Default unlocked state with zero paywalls, zero license modals, and zero DePay links.

---

## 🚀 Quickstart & CLI Commands

```bash
# Check tracker daemon status & tool counts
zoth-obsidian-tracker --status

# Output machine-parseable JSON
zoth-obsidian-tracker --json

# Launch the standalone web workstation on port 8151
zoth-obsidian-tracker --serve --port 8151

# Open the tracker dashboard in default browser
zoth-obsidian-tracker --open

# Trigger desktop Obsidian application to open the master tracker note
zoth-obsidian-tracker --obsidian
```

---

## ☕ Support & Patronage

All tools in the Zoth Sovereign Arsenal are **100% free and open-access**. If you find this software valuable, tips and coffee are warmly appreciated:

- **Stripe Coffee**: [https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X)
- **Solana Tip Address**: `GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK`

---

**Engineered by Neal Frazier Tech (@1nc0gn30) • NullAI Platform**
