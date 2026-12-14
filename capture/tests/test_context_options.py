"""Browser-context options of the screenshot runner.

The sogo6-ui production image (``sogo6-ui:bfa000b0a-nix``) sends a CSP of
``script-src 'self'`` without hashes or nonces, which blocks Next.js' own
inline bootstrap scripts — the app never renders, in any browser. Playwright's
``bypass_csp`` context option is the standard way to test such a build; it
must be on for every context the runner opens (login verification included)
and stay switchable for a correctly configured instance.
"""

from __future__ import annotations

import pytest

import capture.run_screenshot_captures as mod


def test_context_options_bypass_csp_by_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(mod, "BYPASS_CSP", True)
    assert mod.context_options()["bypass_csp"] is True


def test_context_options_honours_env_switch(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(mod, "BYPASS_CSP", False)
    assert mod.context_options()["bypass_csp"] is False


def test_context_options_base_and_video() -> None:
    base = mod.context_options()
    assert base["viewport"] == {"width": 1280, "height": 800}
    assert base["locale"] == "en-US"
    assert base["ignore_https_errors"] is True
    assert "record_video_dir" not in base
    with_video = mod.context_options("/tmp/vid")
    assert with_video["record_video_dir"] == "/tmp/vid"
    assert with_video["record_video_size"] == {"width": 1280, "height": 800}


def test_bypass_csp_env_parsing(monkeypatch: pytest.MonkeyPatch, tmp_path) -> None:
    import importlib

    for raw, expected in (("1", True), ("0", False), ("", False), ("yes", False)):
        monkeypatch.setenv("SOGO_BYPASS_CSP", raw)
        fresh = importlib.reload(mod)
        assert fresh.BYPASS_CSP is expected, raw
    monkeypatch.delenv("SOGO_BYPASS_CSP")
    importlib.reload(mod)
