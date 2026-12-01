"""Tests for Shareable Vault Mode Links (obsidian-tracker workbench).

Pins the ?mode= contract between the copy control, the one-shot applier, the
mode allowlist, the delegated click wiring, the real mode controls in
public/index.html, plus the zero-inline-handler rule.
"""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HTML = (REPO / "public" / "index.html").read_text()


def test_share_button_present_and_delegated():
    assert 'data-action="copy-mode-link"' in HTML
    assert 'aria-label="Copy shareable vault mode link"' in HTML
    assert "action === 'copy-mode-link'" in HTML


def test_oneshot_applier():
    assert "function applyModeFromURL()" in HTML
    assert "function copyModeLink(" in HTML
    assert "__modeLinkConsumed" in HTML
    assert "applyModeFromURL();" in HTML


def test_modes_allowlisted_not_freeform():
    assert "VAULT_MODES.includes(m)" in HTML
    assert "VAULT_MODES.includes(vaultMode)" in HTML


def test_applier_runs_after_data_load():
    # Deep link must replay after init() fetched registry data: the only
    # applyModeFromURL() call site sits inside init(), after renderFileList.
    call = HTML.index("applyModeFromURL();")
    assert "renderFileList();" in HTML[max(0, call - 400):call]


def test_serialized_ids_exist_in_html():
    for mode in ("tools", "pillars", "canon", "canvases", "bases"):
        assert f'id="rib-{mode}"' in HTML, f"missing ribbon {mode}"
        assert f'id="tab-btn-{mode}"' in HTML, f"missing tab {mode}"
        assert f'data-mode="{mode}"' in HTML, f"missing data-mode {mode}"


def test_zero_inline_handlers():
    # Only the architecture comment may mention the word.
    assert HTML.count("onclick") == 1
