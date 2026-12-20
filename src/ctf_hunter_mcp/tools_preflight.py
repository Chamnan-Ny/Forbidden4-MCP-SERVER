"""MCP tool for pre-competition readiness."""

from __future__ import annotations

import logging
from typing import Any

from . import preflight
from .app import mcp

LOG = logging.getLogger(__name__)


@mcp.tool()
def readiness_report(markdown: bool = False, run_docker_check: bool = True) -> dict[str, Any]:
    """Check external binaries, Python modules, wordlists, Khmer OCR, and the solver image.

    Returns a pass/fail report with a score. ``required_missing`` lists gaps that
    matter for the current toolset; optional tools are reported separately.
    """
    try:
        report = preflight.readiness_report(run_docker_check=run_docker_check)
        if markdown:
            report["markdown"] = preflight.format_markdown(report)
        return report
    except Exception as exc:
        LOG.exception("readiness_report failed")
        return {"ok": False, "error": {"code": "readiness_report_failed", "message": f"{type(exc).__name__}: {exc}"}}
