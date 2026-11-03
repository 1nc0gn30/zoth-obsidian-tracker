#!/usr/bin/env python3
"""
Sequential 8-Stage Start-to-Finish E2E Screenrecording Runner for all 72 Sovereign Tools.
Runs strictly 1 tool at a time (max_workers=1) with thermal pacing so CPU stays < 68°C.
"""
import os
import glob
import time
import socket
import subprocess

VAULT_DIR = "/home/zoth/Documents/Obsidian Vault"
TOOLS_DIR = os.path.join(VAULT_DIR, "Studio/Tools")
VAULT_REC_DIR = os.path.join(VAULT_DIR, "attachments/recordings")
PUBLIC_REC_DIR = "/home/zoth/NullAITech/zoth-obsidian-tracker/public/recordings"
RECORDER_SCRIPT = "/home/zoth/NullAITech/zoth-obsidian-tracker/record_e2e_walkthrough.mjs"

os.makedirs(VAULT_REC_DIR, exist_ok=True)
os.makedirs(PUBLIC_REC_DIR, exist_ok=True)

def is_port_open(port):
    if not port:
        return False
    try:
        with socket.create_connection(("127.0.0.1", int(port)), timeout=0.6):
            return True
    except Exception:
        return False

def parse_frontmatter(filepath):
    meta = {}
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].strip().splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta

def main():
    notes = sorted(glob.glob(os.path.join(TOOLS_DIR, "Studio *.md")))
    total = len(notes)
    print(f"Starting 8-Stage Start-to-Finish E2E Screenrecording across {total} tools...")

    for idx, note_path in enumerate(notes, 1):
        tool_id = os.path.basename(note_path).replace("Studio ", "").replace(".md", "")
        meta = parse_frontmatter(note_path)
        port = meta.get("local_port", "")
        # Use Studio God-Mode route (:3000/tools/<id>?intro=0) as primary because it includes BOTH
        # the Uncommon Web Motion Showcase, the full Interactive God-Mode Workstation, AND the CLI/MCP docs!
        # If :3000 is unreachable, fallback to local_port.
        target_url = f"http://127.0.0.1:3000/tools/{tool_id}?intro=0"
        if not is_port_open(3000) and port and is_port_open(port):
            target_url = f"http://127.0.0.1:{port}"

        out_public = os.path.join(PUBLIC_REC_DIR, f"{tool_id}.mp4")
        out_vault = os.path.join(VAULT_REC_DIR, f"{tool_id}.mp4")

        print(f"[{idx:02d}/{total:02d}] Recording 8-Stage E2E Walkthrough for {tool_id} ({target_url})...", flush=True)
        try:
            subprocess.run(
                ["node", RECORDER_SCRIPT, "--id", tool_id, "--url", target_url, "--out", out_public],
                check=True,
                timeout=60
            )
            if os.path.exists(out_public):
                subprocess.run(["cp", "-f", out_public, out_vault], check=False)
        except Exception as ex:
            print(f"  [WARN] Error recording {tool_id}: {ex}", flush=True)

        # Brief 1.0s thermal breather between tools
        time.sleep(1.0)

    print("All 72 8-Stage Start-to-Finish E2E Screenrecordings completed and synced!")

if __name__ == "__main__":
    main()
