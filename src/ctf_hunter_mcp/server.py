"""CTF Hunter MCP entry point."""

from __future__ import annotations

import logging
import sys

from . import tools as _tools  # noqa: F401  (registers MCP tools)
from . import tools_forensics as _tools_forensics  # noqa: F401  (registers pcap/pyc/prng/stego tools)
from . import tools_pwn as _tools_pwn  # noqa: F401  (registers pwn session/libc tools)
from . import tools_pwn_recon as _tools_pwn_recon  # noqa: F401  (registers seccomp/libc-profile/heap/orw/crash tools)
from . import tools_runtime as _tools_runtime  # noqa: F401  (registers stateful service/binary tools)
from . import tools_specialists as _tools_specialists  # noqa: F401  (registers specialist proxy tools)
from . import tools_geolocation as _tools_geolocation  # noqa: F401  (registers geo tools)
from . import tools_khmer as _tools_khmer  # noqa: F401  (registers Khmer OCR/transliteration tools)
from . import tools_web as _tools_web  # noqa: F401  (registers HTTP session/JWT/barcode tools)
from . import tools_crypto as _tools_crypto  # noqa: F401  (registers RSA/XOR attack tools)
from . import tools_prng as _tools_prng  # noqa: F401  (registers LCG/MT19937 recovery tools)
from . import tools_cracking as _tools_cracking  # noqa: F401  (registers hash/archive cracking tools)
from . import tools_payloads as _tools_payloads  # noqa: F401  (registers the payload library)
from . import tools_web_scan as _tools_web_scan  # noqa: F401  (registers fuzz/sqlmap/SSTI tools)
from . import tools_reverse_extra as _tools_reverse_extra  # noqa: F401  (registers managed/WASM/unpack tools)
from . import tools_forensics_extra as _tools_forensics_extra  # noqa: F401  (registers disk/EVTX/registry tools)
from . import tools_stego_extra as _tools_stego_extra  # noqa: F401  (registers image/audio/stegseek tools)
from . import tools_classical as _tools_classical  # noqa: F401  (registers classical cipher solver)
from . import tools_web_js as _tools_web_js  # noqa: F401  (registers JavaScript analysis)
from . import tools_memory as _tools_memory  # noqa: F401  (registers Volatility triage)
from . import tools_preflight as _tools_preflight  # noqa: F401  (registers readiness report)
from . import tools_forensics_more as _tools_forensics_more  # noqa: F401  (registers SQLite/USB/TLS/LNK tools)
from . import tools_pwn_extra as _tools_pwn_extra  # noqa: F401  (registers one_gadget)
from . import tools_ws as _tools_ws  # noqa: F401  (registers WebSocket probe)
from . import tools_web3 as _tools_web3  # noqa: F401  (registers Ethereum JSON-RPC tools)
from . import tools_investigation as _tools_investigation  # noqa: F401  (investigation graph/hypotheses/resume tools)
from . import tools_agent as _tools_agent  # noqa: F401  (skill manager, capabilities, resources, model routing)
from . import tools_evaluation as _tools_evaluation  # noqa: F401  (evaluation suite/report tools)
from .app import mcp
from .config import get_settings
from .runtime import get_runtime
from .tool_catalog import apply_tool_hygiene

# Mark deprecated aliases and honour CTF_HUNTER_HIDE_DEPRECATED_TOOLS after all
# tool modules have registered.
TOOL_HYGIENE = apply_tool_hygiene()


def configure_logging(level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        stream=sys.stderr,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    logging.getLogger("neo4j").setLevel(logging.WARNING)


def main() -> None:
    settings = get_settings()
    configure_logging(settings.log_level)
    settings.ensure_directories()
    get_runtime()
    logging.getLogger(__name__).info(
        "Starting ctf-hunter MCP (db=%s, workspace=%s)", settings.db_path, settings.workspace
    )
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
