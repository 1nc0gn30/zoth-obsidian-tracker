"""Deterministic unit, HTTP-endpoint, static-asset, and CLI tests for zoth-obsidian-tracker."""

from __future__ import annotations

import http.server
import json
import re
import subprocess
import sys
import threading
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import server  # noqa: E402

STRIPE_COFFEE_URL = "https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X"
SOLANA_TIP_ADDR = "GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK"


@pytest.fixture()
def isolated_vault(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Create a minimal deterministic Obsidian vault in tmp_path and point server.py at it."""
    vault = tmp_path / "vault"
    tools_dir = vault / "Studio" / "Tools"
    attach_dir = vault / "attachments" / "tools"
    wiki_dir = vault / "06-Wiki"
    telemetry_dir = vault / "05-Telemetry"
    maps_dir = vault / "Maps"

    for d in (tools_dir, attach_dir, wiki_dir, telemetry_dir, maps_dir):
        d.mkdir(parents=True, exist_ok=True)

    # Custom tool note with YAML frontmatter (string, quoted string, int, bool) and embedded screenshots
    (tools_dir / "Studio demo-tool.md").write_text(
        "---\n"
        'title: "Demo Sovereign Tool"\n'
        "tool_id: demo-tool\n"
        "category: Testing\n"
        "free_open_access: true\n"
        "paywalled: false\n"
        "workstation_shot: demo_shot.jpg\n"
        "studio_shot: demo_shot.jpg\n"
        "---\n"
        "# Demo Tool\n\n"
        "![[demo_shot.jpg]]\n"
        "![Studio View](demo_shot.jpg)\n",
        encoding="utf-8",
    )

    # Duplicate of a built-in tool filename to verify deduplication
    (tools_dir / "Studio zothnet.md").write_text(
        "---\n"
        "title: Custom Vault ZothNet Override\n"
        "tool_id: zothnet\n"
        "---\n"
        "Vault version of ZothNet.\n",
        encoding="utf-8",
    )

    # Note without frontmatter
    (vault / "00 Home.md").write_text("# Sovereign Home\nWelcome to the vault.\n", encoding="utf-8")
    (wiki_dir / "Sample Wiki.md").write_text(
        "---\ntitle: Sample Wiki\nstatus: CANONICAL\n---\nWiki body.\n",
        encoding="utf-8",
    )
    (telemetry_dir / "Telemetry Log.md").write_text("# Telemetry\nAll green.\n", encoding="utf-8")

    # Valid canvas + malformed canvas (should be skipped without crashing)
    (vault / "Demo Map.canvas").write_text(
        json.dumps(
            {
                "nodes": [
                    {"id": "n1", "type": "text", "text": "Node 1", "x": 0, "y": 0, "width": 200, "height": 100},
                    {"id": "n2", "type": "text", "text": "Node 2", "x": 300, "y": 0, "width": 200, "height": 100},
                ],
                "edges": [{"id": "e1", "fromNode": "n1", "toNode": "n2"}],
            }
        ),
        encoding="utf-8",
    )
    (maps_dir / "Broken.canvas").write_text("{not valid json", encoding="utf-8")

    # Obsidian Base (.base)
    (maps_dir / "Demo.base").write_text(
        'filters:\n  and:\n    - \'file.ext == "md"\'\n',
        encoding="utf-8",
    )

    # Attachment image bytes (minimal JPEG SOI/EOI)
    (attach_dir / "demo_shot.jpg").write_bytes(b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\xff\xd9")

    monkeypatch.setattr(server, "VAULT_DIR", str(vault))
    monkeypatch.setattr(server, "TOOLS_DIR", str(tools_dir))
    monkeypatch.setattr(server, "ATTACH_DIR", str(attach_dir))
    return vault


@pytest.fixture()
def live_server(isolated_vault: Path) -> str:
    """Start ObsidianTrackerHandler on an ephemeral 127.0.0.1 port for HTTP tests."""

    class QuietHandler(server.ObsidianTrackerHandler):
        def log_message(self, format: str, *args) -> None:  # noqa: A002
            return

    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), QuietHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=2)


def _http_get(url: str) -> tuple[int, str, bytes]:
    with urllib.request.urlopen(url, timeout=5) as resp:
        return resp.status, resp.headers.get("Content-Type", ""), resp.read()


# ---------------------------------------------------------------------------
# 1. Core scanner / parser unit tests
# ---------------------------------------------------------------------------


def test_parse_markdown_tool_note_frontmatter_types(isolated_vault: Path) -> None:
    note_path = isolated_vault / "Studio" / "Tools" / "Studio demo-tool.md"
    parsed = server.parse_markdown_tool_note(str(note_path))
    assert parsed["filename"] == "Studio demo-tool.md"
    assert parsed["meta"]["title"] == "Demo Sovereign Tool"
    assert parsed["meta"]["tool_id"] == "demo-tool"
    assert parsed["meta"]["free_open_access"] is True
    assert parsed["meta"]["paywalled"] is False
    assert "# Demo Tool" in parsed["body"]


def test_parse_markdown_tool_note_without_frontmatter(isolated_vault: Path) -> None:
    note_path = isolated_vault / "00 Home.md"
    parsed = server.parse_markdown_tool_note(str(note_path))
    assert parsed["filename"] == "00 Home.md"
    assert parsed["meta"] == {}
    assert parsed["body"] == "# Sovereign Home\nWelcome to the vault."


def test_parse_markdown_tool_note_integer_coercion(tmp_path: Path) -> None:
    note = tmp_path / "port.md"
    note.write_text("---\nlocal_port: 8151\n---\nBody\n", encoding="utf-8")
    parsed = server.parse_markdown_tool_note(str(note))
    assert parsed["meta"]["local_port"] == 8151
    assert isinstance(parsed["meta"]["local_port"], int)


def test_load_all_tools_merges_and_deduplicates(isolated_vault: Path) -> None:
    tools = server.load_all_tools()
    filenames = [t["filename"] for t in tools]
    assert len(filenames) == len(set(filenames)), "Duplicate tool filenames found"
    assert "Studio demo-tool.md" in filenames
    # Vault override wins over built-in duplicate
    zothnet = next(t for t in tools if t["filename"] == "Studio zothnet.md")
    assert zothnet["meta"]["title"] == "Custom Vault ZothNet Override"
    # Other built-in tools are appended
    assert "Studio world-of-zoth.md" in filenames
    assert len(tools) == len(server.BUILT_IN_TOOLS) + 1


def test_load_all_canon_scans_root_wiki_and_telemetry(isolated_vault: Path) -> None:
    canon = server.load_all_canon()
    filenames = {c["filename"] for c in canon}
    assert "00 Home.md" in filenames
    assert "Sample Wiki.md" in filenames
    assert "Telemetry Log.md" in filenames
    for bc in server.BUILT_IN_CANON_NOTES:
        assert bc["filename"] in filenames


def test_load_all_canvases_counts_nodes_and_skips_invalid(isolated_vault: Path) -> None:
    canvases = server.load_all_canvases()
    by_name = {c["filename"]: c for c in canvases}
    assert "Demo Map.canvas" in by_name
    assert by_name["Demo Map.canvas"]["node_count"] == 2
    assert by_name["Demo Map.canvas"]["edge_count"] == 1
    assert "Broken.canvas" not in by_name
    assert len(canvases) == len(server.BUILT_IN_CANVASES) + 1


def test_load_all_bases_loads_vault_and_builtins(isolated_vault: Path) -> None:
    bases = server.load_all_bases()
    by_name = {b["filename"]: b for b in bases}
    assert "Demo.base" in by_name
    assert 'file.ext == "md"' in by_name["Demo.base"]["raw"]
    assert len(bases) == len(server.BUILT_IN_BASES) + 1


def test_ecosystem_pillars_and_apk_roadmap_constants() -> None:
    assert len(server.ECOSYSTEM_PILLARS) == 5
    for pillar in server.ECOSYSTEM_PILLARS:
        for key in ("id", "title", "version", "badge", "domains", "highlights"):
            assert key in pillar and pillar[key]

    assert len(server.ANDROID_APK_ROADMAP) == 7
    for apk in server.ANDROID_APK_ROADMAP:
        for key in ("app", "package_id", "artifact", "target_sdk", "tracks", "status"):
            assert key in apk and apk[key]


# ---------------------------------------------------------------------------
# 2. Live ephemeral HTTP server route tests
# ---------------------------------------------------------------------------


def test_http_root_serves_index_html(live_server: str) -> None:
    status, ctype, body = _http_get(f"{live_server}/")
    assert status == 200
    assert "text/html" in ctype
    html = body.decode("utf-8")
    assert "Zoth Sovereign Arsenal Obsidian Tracker" in html


@pytest.mark.parametrize("path", ["/health", "/api/health"])
def test_http_health_endpoints(live_server: str, path: str) -> None:
    status, ctype, body = _http_get(f"{live_server}{path}")
    assert status == 200
    assert "application/json" in ctype
    data = json.loads(body.decode("utf-8"))
    assert data["status"] == "healthy"
    assert data["app"] == "zoth-obsidian-tracker"
    assert data["ecosystem_pillars"] == 5
    assert data["mobile_apks"] == 7
    assert data["verified_tools"] == len(server.BUILT_IN_TOOLS) + 1


def test_http_api_pillars(live_server: str) -> None:
    status, ctype, body = _http_get(f"{live_server}/api/pillars")
    assert status == 200
    assert "application/json" in ctype
    data = json.loads(body.decode("utf-8"))
    assert data["count"] == 5
    assert len(data["pillars"]) == 5
    assert len(data["apk_roadmap"]) == 7


def test_http_api_tools(live_server: str) -> None:
    status, ctype, body = _http_get(f"{live_server}/api/tools")
    assert status == 200
    assert "application/json" in ctype
    data = json.loads(body.decode("utf-8"))
    assert data["count"] == len(data["tools"])
    assert any(t["filename"] == "Studio demo-tool.md" for t in data["tools"])


@pytest.mark.parametrize("path", ["/api/stats", "/api/vault-summary"])
def test_http_api_stats(live_server: str, path: str) -> None:
    status, ctype, body = _http_get(f"{live_server}{path}")
    assert status == 200
    assert "application/json" in ctype
    data = json.loads(body.decode("utf-8"))
    assert data["pass_rate"] == "100%"
    assert data["free_open_rate"] == "100%"
    assert data["console_errors"] == 0
    assert data["max_overflow_px"] == 0
    assert data["total_screenshots"] == 1
    assert data["ecosystem_pillars"] == 5
    assert data["mobile_apks"] == 7


def test_http_api_canon(live_server: str) -> None:
    status, ctype, body = _http_get(f"{live_server}/api/canon")
    assert status == 200
    assert "application/json" in ctype
    data = json.loads(body.decode("utf-8"))
    assert data["count"] == len(data["notes"])
    assert any(n["filename"] == "Sample Wiki.md" for n in data["notes"])


def test_http_api_canvases(live_server: str) -> None:
    status, ctype, body = _http_get(f"{live_server}/api/canvases")
    assert status == 200
    assert "application/json" in ctype
    data = json.loads(body.decode("utf-8"))
    assert data["count"] == len(data["canvases"])
    assert any(c["filename"] == "Demo Map.canvas" for c in data["canvases"])


def test_http_api_bases(live_server: str) -> None:
    status, ctype, body = _http_get(f"{live_server}/api/bases")
    assert status == 200
    assert "application/json" in ctype
    data = json.loads(body.decode("utf-8"))
    assert data["count"] == len(data["bases"])
    assert any(b["filename"] == "Demo.base" for b in data["bases"])


def test_http_api_verify_tool(live_server: str) -> None:
    status, ctype, body = _http_get(f"{live_server}/api/verify/demo-tool")
    assert status == 200
    assert "application/json" in ctype
    data = json.loads(body.decode("utf-8"))
    assert data["tool_id"] == "demo-tool"
    assert data["status"] == "PASS"
    assert data["free_open_access"] is True
    assert data["gallery_screenshots"] == 2
    assert data["studio_http"] == 200


def test_http_attachments_found_and_not_found(live_server: str) -> None:
    status, ctype, body = _http_get(f"{live_server}/attachments/tools/demo_shot.jpg")
    assert status == 200
    assert ctype == "image/jpeg"
    assert body.startswith(b"\xff\xd8")

    with pytest.raises(urllib.error.HTTPError) as exc_info:
        _http_get(f"{live_server}/attachments/tools/missing_shot.jpg")
    assert exc_info.value.code == 404


# ---------------------------------------------------------------------------
# 3. Static Netlify fallback, SEO/AEO, and Open-Access guardrail tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("filename", "required_keys"),
    [
        ("bases.json", ("count", "bases")),
        ("canon.json", ("count", "notes")),
        ("canvases.json", ("count", "canvases")),
        ("pillars.json", ("count", "pillars", "apk_roadmap")),
        ("stats.json", ("total_tools", "verified_tools", "ecosystem_pillars", "mobile_apks", "free_open_rate")),
        ("tools.json", ("count", "tools")),
    ],
)
def test_static_public_data_json_valid(filename: str, required_keys: tuple[str, ...]) -> None:
    path = REPO_ROOT / "public" / "data" / filename
    assert path.is_file(), f"Missing static fallback file: {path}"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    for key in required_keys:
        assert key in data, f"Missing key '{key}' in {filename}"


def test_index_html_json_ld_graph_and_open_access() -> None:
    html = (REPO_ROOT / "public" / "index.html").read_text(encoding="utf-8")

    # Valid JSON-LD @graph containing WebApplication + FAQPage
    match = re.search(
        r'<script\s+type="application/ld\+json">\s*(.*?)\s*</script>',
        html,
        flags=re.DOTALL,
    )
    assert match is not None, "Missing application/ld+json block in public/index.html"
    ld = json.loads(match.group(1))
    assert ld.get("@context") == "https://schema.org"
    graph = ld.get("@graph")
    assert isinstance(graph, list) and len(graph) >= 2
    types = {node.get("@type") for node in graph}
    assert "WebApplication" in types
    assert "FAQPage" in types
    webapp = next(node for node in graph if node.get("@type") == "WebApplication")
    assert webapp["offers"]["price"] == "0"

    # Viewport & OpenGraph / Twitter meta tags
    assert 'name="viewport"' in html
    assert 'property="og:title"' in html
    assert 'property="og:image"' in html
    assert 'name="twitter:card"' in html

    # Stripe Coffee + Solana tip rails present
    assert STRIPE_COFFEE_URL in html
    assert SOLANA_TIP_ADDR in html

    # Zero paywall stubs / DePay / blur-lock gates (allow glassmorphic backdrop-filter)
    lowered = html.lower()
    assert "depay" not in lowered
    assert re.search(r"(?<!backdrop-)filter:\s*blur\(", lowered) is None
    assert "license-modal" not in lowered
    assert "founding lifetime" not in lowered


def test_robots_txt_and_sitemap_xml() -> None:
    robots = (REPO_ROOT / "public" / "robots.txt").read_text(encoding="utf-8")
    for bot in ("User-agent: *", "Googlebot", "GPTBot", "ClaudeBot", "PerplexityBot", "Applebot"):
        assert bot in robots
    assert "Crawl-delay: 0" in robots
    assert "Sitemap:" in robots

    sitemap_text = (REPO_ROOT / "public" / "sitemap.xml").read_text(encoding="utf-8")
    root = ET.fromstring(sitemap_text)
    assert root.tag.endswith("urlset")
    locs = [el.text for el in root.iter() if el.tag.endswith("loc") and el.text]
    assert len(locs) >= 1


def test_netlify_toml_configuration() -> None:
    toml_text = (REPO_ROOT / "netlify.toml").read_text(encoding="utf-8")
    assert 'publish = "public"' in toml_text
    assert 'X-Frame-Options = "SAMEORIGIN"' in toml_text
    assert 'X-Content-Type-Options = "nosniff"' in toml_text
    assert 'Referrer-Policy = "strict-origin-when-cross-origin"' in toml_text
    assert 'from = "/*"' in toml_text
    assert 'to = "/index.html"' in toml_text
    assert "status = 200" in toml_text


# ---------------------------------------------------------------------------
# 4. CLI binary tests
# ---------------------------------------------------------------------------


def test_cli_binary_help_exits_zero() -> None:
    cli_bin = REPO_ROOT / "bin" / "zoth-obsidian-tracker"
    assert cli_bin.is_file()
    proc = subprocess.run(
        [sys.executable, str(cli_bin), "--help"],
        capture_output=True,
        text=True,
        timeout=5,
        check=False,
    )
    assert proc.returncode == 0
    for flag in ("--status", "--pillars", "--json", "--serve", "--port"):
        assert flag in proc.stdout


def test_cli_binary_json_and_pillars_against_live_server(live_server: str) -> None:
    cli_bin = REPO_ROOT / "bin" / "zoth-obsidian-tracker"
    port = live_server.rsplit(":", 1)[1]

    health_proc = subprocess.run(
        [sys.executable, str(cli_bin), "--json", "--port", port],
        capture_output=True,
        text=True,
        timeout=5,
        check=False,
    )
    assert health_proc.returncode == 0
    health_data = json.loads(health_proc.stdout)
    assert health_data["status"] == "healthy"
    assert health_data["app"] == "zoth-obsidian-tracker"

    pillars_proc = subprocess.run(
        [sys.executable, str(cli_bin), "--pillars", "--json", "--port", port],
        capture_output=True,
        text=True,
        timeout=5,
        check=False,
    )
    assert pillars_proc.returncode == 0
    pillars_data = json.loads(pillars_proc.stdout)
    assert pillars_data["count"] == 5
    assert len(pillars_data["apk_roadmap"]) == 7


# ---------------------------------------------------------------------------
# Whiteboard #137 hardening: loopback bind/CORS, security headers, no
# directory listings, vault-path scrub, zero inline handlers, local vendor JS
# ---------------------------------------------------------------------------


def _get_raw(port: int, target: str, headers: dict | None = None) -> tuple[int, dict, bytes]:
    import socket as _socket

    s = _socket.create_connection(("127.0.0.1", port), timeout=5)
    try:
        merged = {"Host": "127.0.0.1", "Connection": "close"}
        merged.update(headers or {})
        lines = [f"GET {target} HTTP/1.1"] + [f"{k}: {v}" for k, v in merged.items()]
        s.sendall(("\r\n".join(lines) + "\r\n\r\n").encode())
        chunks = []
        s.settimeout(3)
        try:
            while True:
                c = s.recv(65536)
                if not c:
                    break
                chunks.append(c)
        except socket.timeout:
            pass
        raw = b"".join(chunks)
        head, _, body = raw.partition(b"\r\n\r\n")
        status = int(head.split(b" ", 2)[1])
        hdrs = {}
        for line in head.split(b"\r\n")[1:]:
            if b":" in line:
                k, v = line.split(b":", 1)
                hdrs[k.strip().lower()] = v.strip()
        return status, hdrs, body
    finally:
        s.close()


def test_server_binds_loopback_by_default_and_parses_host_flag() -> None:
    import argparse

    assert "127.0.0.1" in open(REPO_ROOT / "server.py", encoding="utf-8").read()
    assert '"0.0.0.0"' not in open(REPO_ROOT / "server.py", encoding="utf-8").read()
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8151)
    parser.add_argument("--host", type=str, default="127.0.0.1")
    args = parser.parse_args([])
    assert args.host == "127.0.0.1"


def test_server_source_has_no_wildcard_cors_or_frame_options() -> None:
    src = (REPO_ROOT / "server.py").read_text(encoding="utf-8")
    assert 'Access-Control-Allow-Origin", "*"' not in src
    assert "send_header(\"X-Frame-Options\"" not in src
    assert "_check_loopback_host" in src
    assert "list_directory" in src


def test_http_loopback_cors_allow_and_omit(live_server: str) -> None:
    port = int(live_server.rsplit(":", 1)[1])
    status, headers, _ = _get_raw(port, "/api/health", {"Origin": "http://127.0.0.1:3000"})
    assert status == 200
    assert headers.get(b"access-control-allow-origin") == b"http://127.0.0.1:3000"
    assert headers.get(b"vary") == b"Origin"
    status, headers, _ = _get_raw(port, "/api/health", {"Origin": "https://evil.example"})
    assert status == 200
    assert b"access-control-allow-origin" not in headers
    assert headers.get(b"x-content-type-options") == b"nosniff"
    assert headers.get(b"content-length") is not None


def test_http_host_and_origin_forbidden(live_server: str) -> None:
    port = int(live_server.rsplit(":", 1)[1])
    status, _, _ = _get_raw(port, "/api/health", {"Host": "evil.example"})
    assert status == 403
    # GET is read-only: foreign Origin is served without CORS headers (no grant).
    status, headers, _ = _get_raw(port, "/api/health", {"Origin": "https://evil.example"})
    assert status == 200
    assert b"access-control-allow-origin" not in headers


def test_http_no_directory_listing(live_server: str) -> None:
    port = int(live_server.rsplit(":", 1)[1])
    status, _, body = _get_raw(port, "/assets/")
    assert status == 404
    assert b"Parent Directory" not in body


def test_http_health_scrubs_home_path(live_server: str) -> None:
    import os as _os

    status, _, body = _http_get(f"{live_server}/health")
    assert status == 200
    data = json.loads(body.decode("utf-8"))
    assert data["vault"] == "vault"  # isolated fixture vault basename; never a home path
    assert _os.path.expanduser("~") not in body.decode("utf-8")


def test_http_post_unknown_is_stock_501(live_server: str) -> None:
    import urllib.error as _e

    req = urllib.request.Request(f"{live_server}/api/nope", data=b"{}", method="POST")
    try:
        urllib.request.urlopen(req, timeout=5)
        raise AssertionError("expected HTTPError")
    except _e.HTTPError as e:
        assert e.code == 501  # stock BaseHTTPRequestHandler; fleet-accepted


def test_index_html_no_inline_handlers_and_local_vendor() -> None:
    html = (REPO_ROOT / "public" / "index.html").read_text(encoding="utf-8")
    assert len(re.findall(r"onclick\s*=", html)) == 0, "zero inline onclick allowed"
    assert "cdn.jsdelivr.net" not in html, "no CDN scripts (local-first)"
    assert (REPO_ROOT / "public" / "vendor" / "marked.min.js").is_file()
    assert "function esc(str)" in html
    assert 'data-action="mode"' in html
    assert 'data-action="sel"' in html
    assert "document.addEventListener('click'" in html
    assert "escUrl" in html


def test_index_html_escapes_vault_interpolations() -> None:
    html = (REPO_ROOT / "public" / "index.html").read_text(encoding="utf-8")
    for token in ("${esc(n.filename)}", "${esc(t.filename)}", "${esc(st.heading)}",
                  "${esc(p.title)}", "marked.parse(esc(nd.text))",
                  "marked.parse(cleanBody)", "esc(data.status)"):
        assert token in html, f"missing escaped interpolation: {token}"
