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
    binary = path
    subprocess.run([gcc, "-O0", "-o", str(binary), str(src)], check=True)
    return binary


def test_local_oracle_and_memcmp_hook(tmp_path, monkeypatch, tools):
    from ctf_hunter_mcp import tools_runtime

    (tmp_path / "input").mkdir(exist_ok=True)
    monkeypatch.setenv("CTF_HUNTER_ENABLE_EXECUTION", "true")
    from ctf_hunter_mcp.runtime import reset_runtime

    reset_runtime()
    binary = _compile(
        """
        #include <stdio.h>
        #include <string.h>
        int main(void) {
            char buf[32];
            if (!fgets(buf, sizeof(buf), stdin)) return 2;
            buf[strcspn(buf, "\\n")] = 0;
            if (!memcmp(buf, "SECRET123", 9)) { puts("OK"); return 0; }
            puts("NO"); return 1;
        }
        """,
        tmp_path / "input" / "oracle",
    )
    result = tools_runtime.local_oracle(
        binary=str(binary), stdin="SECRET123\n", hook=["memcmp"], timeout=10,
        allow_execution=True,
    )
    assert result["ok"], result
    assert result["exit_code"] == 0
    assert any(event.get("fn") == "memcmp" for event in result["hooks"])


@pytest.mark.skipif(not shutil.which("gdb"), reason="gdb not installed")
def test_debug_trace_breakpoint(tmp_path, monkeypatch, tools):
    from ctf_hunter_mcp import tools_runtime

    (tmp_path / "input").mkdir(exist_ok=True)
    monkeypatch.setenv("CTF_HUNTER_ENABLE_EXECUTION", "true")
    from ctf_hunter_mcp.runtime import reset_runtime

    reset_runtime()
    binary = _compile(
        '#include <stdio.h>\nint main(void){puts("hi");return 0;}\n',
        tmp_path / "input" / "trace",
    )
    result = tools_runtime.debug_trace(
        binary=str(binary),
        breakpoints=[{"spec": "main", "commands": ["printf \"HITMAIN\\n\"", "continue"]}],
        timeout=15,
        allow_execution=True,
    )
    assert result["ok"], result
    assert "HITMAIN" in result["output"]


def test_ghidra_parser():
    from ctf_hunter_mcp.binary_tools import _parse_ghidra_output

    text = (
        "INFO  DecompileSelected.java> ===== FUNC main @ 00101139 ===== (GhidraScript)\n"
        "INFO  DecompileSelected.java> undefined8 main(void)\n"
        "INFO  DecompileSelected.java> { return 0; }\n"
        "INFO  DecompileSelected.java> (GhidraScript)\n"
        "INFO  ANALYZING changes made by post scripts\n"
    )
    parsed = _parse_ghidra_output(text)
    assert parsed and parsed[0]["name"] == "main"
    assert "return 0" in parsed[0]["code"]


def test_arx_trace_round_trip():
    from ctf_hunter_mcp.arx import apply_trace, invert_trace, trace_from_hex

    ops = [
        {"op": "add", "dst": 0, "imm": 0x12345678},
        {"op": "xor", "dst": 1, "src": 0, "op": "xor_reg"},
        {"op": "rol", "dst": 0, "imm": 13},
        {"op": "mul", "dst": 0, "imm": 0x9E3779B1},
        {"op": "bswap", "dst": 1},
        {"op": "swap", "dst": 0, "src": 1},
    ]
    start = [0xDEADBEEF, 0x11223344]
    target = apply_trace(ops, start)
    assert invert_trace(ops, target) == start
    result = trace_from_hex(ops, b"".join(value.to_bytes(4, "little") for value in target).hex())
    assert result["verified"]
    assert result["start"] == start

def test_vm_triage_returns_structure(tmp_path, monkeypatch, tools):
    from ctf_hunter_mcp import tools_runtime

    (tmp_path / "input").mkdir(exist_ok=True)
    monkeypatch.setenv("CTF_HUNTER_ENABLE_EXECUTION", "true")
    from ctf_hunter_mcp.runtime import reset_runtime

    reset_runtime()
    binary = _compile(
        """
        #include <stdio.h>
        int f(int x) {
            switch (x) {
                case 0: return 11; case 1: return 22; case 2: return 33;
                case 3: return 44; case 4: return 55; case 5: return 66;
                default: return 0;
            }
        }
        int main(void) { printf("%d\\n", f(3)); return 0; }
        """,
        tmp_path / "input" / "vm",
    )
    result = tools_runtime.vm_triage(binary=str(binary))
    assert result["ok"]
    assert "dispatch_candidates" in result
    assert "emulator_skeleton" in result

