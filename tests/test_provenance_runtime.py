from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest


def _compile(source: str, path: Path) -> Path:
    gcc = shutil.which("gcc") or shutil.which("cc")
    if not gcc:
        pytest.skip("gcc not installed")
    src = path.with_suffix(".c")
    src.write_text(source)
    subprocess.run([gcc, "-O0", "-o", str(path), str(src)], check=True)
    return path


def test_env_gated_flag_is_decoy(tmp_path):
    from ctf_hunter_mcp.provenance import evaluate_attachment
    (tmp_path / "input").mkdir(exist_ok=True)

    binary = _compile(
        """
        #include <stdio.h>
        #include <stdlib.h>
        #include <string.h>
        int main(void) {
            if (getenv("DEBUG_FLAG")) puts("FLAG{debug_decoy}");
            char buf[32];
            if (!fgets(buf, sizeof(buf), stdin)) return 2;
            buf[strcspn(buf, "\\n")] = 0;
            if (!strcmp(buf, "ok")) { puts("SUCCESS"); return 0; }
            puts("NO"); return 1;
        }
        """,
        tmp_path / "input" / "decoy",
    )
    result = evaluate_attachment(binary, "FLAG{debug_decoy}", target="tcp://example:1337")
    assert result["level"] == "decoy"
    assert result["signals"]["env_gated"] is True


def test_normal_success_flag_is_not_decoy(tmp_path):
    from ctf_hunter_mcp.provenance import evaluate_attachment
    (tmp_path / "input").mkdir(exist_ok=True)

    binary = _compile(
        """
        #include <stdio.h>
        #include <string.h>
        int main(void) {
            char buf[32];
            if (!fgets(buf, sizeof(buf), stdin)) return 2;
            buf[strcspn(buf, "\\n")] = 0;
            if (!strcmp(buf, "ok")) { puts("FLAG{real_flag}"); puts("SUCCESS"); return 0; }
            puts("NO"); return 1;
        }
        """,
        tmp_path / "input" / "normal",
    )
    result = evaluate_attachment(binary, "FLAG{real_flag}", target="")
    assert result["level"] in ("binary_candidate", "strong_binary_candidate")


def test_verify_rejects_debug_decoy(tmp_path, monkeypatch, tools):
    from ctf_hunter_mcp.runtime import reset_runtime

    (tmp_path / "input").mkdir(exist_ok=True)
    reset_runtime()
    binary = _compile(
        """
        #include <stdio.h>
        #include <stdlib.h>
        int main(void) {
            if (getenv("DEBUG_FLAG")) puts("FLAG{debug_decoy}");
            puts("SUCCESS");
            return 0;
        }
        """,
        tmp_path / "input" / "verify_decoy",
    )
    submitted = tools.submit_challenge(
        name="decoy provenance",
        description="binary with a debug flag",
        category="reverse",
        target="tcp://example:1337",
        flag_regex=r"FLAG\{[^}]+\}",
        files=[str(binary)],
    )
    assert submitted["ok"], submitted
    result = tools.verify_flag(submitted["challenge_id"], "FLAG{debug_decoy}")
    assert result["status"] == "rejected"
    assert result["provenance"]["level"] == "decoy"
