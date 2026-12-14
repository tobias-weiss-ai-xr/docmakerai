"""Browser-context options of the screenshot runner.

The sogo6-ui production image (``sogo6-ui:bfa000b0a-nix``) sends a CSP of
``script-src 'self'`` without hashes or nonces, which blocks Next.js' own
inline bootstrap scripts — the app never renders, in any browser. Playwright's
``bypass_csp`` context option is the standard way to test such a build; it
must be on for every context the runner opens (login verification included)
and stay switchable for a correctly configured instance.
"""

from __future__ import annotations

import json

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


def test_chromium_args_default() -> None:
    assert mod.chromium_args() == ["--disable-dev-shm-usage", "--no-first-run"]


def test_chromium_args_env_is_shlex_split(monkeypatch: pytest.MonkeyPatch, tmp_path) -> None:
    monkeypatch.setattr(
        mod,
        "CHROMIUM_ARGS",
        mod.shlex.split(
            "'--host-resolver-rules=MAP vhrz2392.hrz.uni-marburg.de 127.0.0.1' --no-proxy-server"
        ),
    )
    args = mod.chromium_args()
    assert args[0] == "--host-resolver-rules=MAP vhrz2392.hrz.uni-marburg.de 127.0.0.1"
    assert args[1] == "--no-proxy-server"
    assert args[-2:] == ["--disable-dev-shm-usage", "--no-first-run"]


def test_chromium_args_env_parsing(monkeypatch: pytest.MonkeyPatch) -> None:
    import importlib

    monkeypatch.setenv(
        "SOGO_CHROMIUM_ARGS",
        "'--host-resolver-rules=MAP vhrz2392.hrz.uni-marburg.de 127.0.0.1' --no-proxy-server",
    )
    fresh = importlib.reload(mod)
    assert fresh.CHROMIUM_ARGS == [
        "--host-resolver-rules=MAP vhrz2392.hrz.uni-marburg.de 127.0.0.1",
        "--no-proxy-server",
    ]
    monkeypatch.delenv("SOGO_CHROMIUM_ARGS")
    importlib.reload(mod)
    assert mod.CHROMIUM_ARGS == []


def test_worker_uses_shared_chromium_args() -> None:
    import capture.run_single_screenshot as worker

    assert worker.chromium_args is mod.chromium_args


def test_chromium_args_rejects_bare_tokens(monkeypatch: pytest.MonkeyPatch) -> None:
    # shlex-splitting an unquoted "--host-resolver-rules=MAP host 127.0.0.1"
    # yields a bare hostname, which Playwright rejects as "a page to be
    # opened" — name the mistake instead of letting Chromium fail opaquely.
    monkeypatch.setattr(
        mod, "CHROMIUM_ARGS", ["--host-resolver-rules=MAP", "vhrz2392.hrz.uni-marburg.de"]
    )
    with pytest.raises(SystemExit, match=r"must start with '--'.*vhrz2392\.hrz\.uni-marburg\.de"):
        mod.chromium_args()


def test_auth_init_script_targets_sogo_url_host(monkeypatch: pytest.MonkeyPatch) -> None:
    # sogo6 ≥ bfa000b0a keeps its JWT in sessionStorage (per tab). The runner
    # replays it into every new page — but only on the host the token belongs
    # to, which is the hostname of SOGO_URL, not a hardcoded allowlist.
    monkeypatch.setattr(mod, "SOGO_URL", "https://vhrz2392.hrz.uni-marburg.de:9443")
    sogo_auth = '{"token":"eyJ.b.c"}'
    script = mod.auth_init_script(sogo_auth)
    assert 'location.hostname === "vhrz2392.hrz.uni-marburg.de"' in script
    # the stored value is a JSON *string*, encoded once more for the JS literal
    assert f"sessionStorage.setItem('sogo_auth', {json.dumps(sogo_auth)})" in script
    for legacy in ("endsWith('.sogo.nu')", "=== 'localhost'", "=== '127.0.0.1'"):
        assert legacy in script  # demov6 and the compose stack keep working


def test_auth_init_script_default_host(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(mod, "SOGO_URL", "https://demov6.sogo.nu")
    assert 'location.hostname === "demov6.sogo.nu"' in mod.auth_init_script("x")
