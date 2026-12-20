"""Technique registry and execution context."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import threading
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Iterable

from ..config import Settings
from ..db import Database
from ..flags import extract_clues, find_flags, scan_bytes, scan_file, scan_text
from ..models import TechniqueResult, TechniqueSpec

Runner = Callable[["TechniqueContext"], TechniqueResult]


class TechniqueClosed(RuntimeError):
    """Raised when a technique writes after its step has been sealed.

    A cancelled ``asyncio.to_thread`` does not kill the running thread, so a
    timed-out technique can keep executing. Sealing the context turns a late
    ``add_candidate``/``add_finding``/``save_artifact`` into an explicit error
    instead of a silent write into a run that is already finished.
    """


@dataclass
class Technique:
    id: str
    title: str
    categories: list[str]
    runner: Runner
    priority: int = 50
    cost: int = 1
    requires_network: bool = False
    requires_execution: bool = False
    external_mcp: str = ""
    external_tool: str = ""
    description: str = ""
    always: bool = False

    def spec(self) -> TechniqueSpec:
        return TechniqueSpec(
            id=self.id,
            title=self.title,
            categories=self.categories,
            priority=self.priority,
            cost=self.cost,
            requires_network=self.requires_network,
            requires_execution=self.requires_execution,
            external_mcp=self.external_mcp,
            external_tool=self.external_tool,
            description=self.description,
        )


REGISTRY: dict[str, Technique] = {}


def register(
    *,
    id: str,
    title: str,
    categories: Iterable[str],
    priority: int = 50,
    cost: int = 1,
    requires_network: bool = False,
    requires_execution: bool = False,
    external_mcp: str = "",
    external_tool: str = "",
    description: str = "",
    always: bool = False,
) -> Callable[[Runner], Runner]:
    def decorator(runner: Runner) -> Runner:
        if id in REGISTRY:
            raise ValueError(f"duplicate technique id: {id}")
        REGISTRY[id] = Technique(
            id=id,
            title=title,
            categories=list(categories),
            runner=runner,
            priority=priority,
            cost=cost,
            requires_network=requires_network,
            requires_execution=requires_execution,
            external_mcp=external_mcp,
            external_tool=external_tool,
            description=description,
            always=always,
        )
        return runner

    return decorator


@dataclass
class TechniqueContext:
    settings: Settings
    db: Database
    challenge: dict
    attachments: list[dict]
    classification: dict
    run_id: str
    budget: dict
    derived_files: list[str] = field(default_factory=list)
    extra_text: list[str] = field(default_factory=list)
    # Absolute monotonic deadline for this step. Set by the orchestrator before
    # the worker starts; techniques and ``run_command`` honour it.
    deadline: float | None = None
    _closed: threading.Event = field(
        default_factory=threading.Event, repr=False, compare=False
    )

    def close(self) -> None:
        """Seal the context so later writes from a lingering worker fail."""
        self._closed.set()

    @property
    def closed(self) -> bool:
        return self._closed.is_set()

    def check_active(self) -> None:
        """Raise if this step is sealed or past its deadline."""
        if self._closed.is_set():
            raise TechniqueClosed("technique step is sealed; write refused")
        if self.deadline is not None and time.monotonic() > self.deadline:
            raise TechniqueClosed("technique deadline exceeded; write refused")

    def seconds_left(self) -> float | None:
        if self.deadline is None:
            return None
        return max(0.0, self.deadline - time.monotonic())

    @property
    def workspace(self) -> Path:
        return Path(self.challenge["workspace"])

    @property
    def flag_regex(self) -> str:
        return self.challenge.get("flag_regex", "")

    def attachment_path(self, attachment: dict) -> Path:
        path = Path(attachment["stored_path"])
        return path if path.is_absolute() else self.workspace / path

    def read_attachment(self, attachment: dict, max_bytes: int | None = None) -> bytes:
        limit = max_bytes or self.settings.max_analysis_mb * 1024 * 1024
        with self.attachment_path(attachment).open("rb") as handle:
            return handle.read(limit)

    def all_files(self) -> list[dict]:
        items = list(self.attachments)
        for raw in self.derived_files:
            path = Path(raw)
            if path.is_file():
                items.append(
                    {
                        "name": path.name,
                        "stored_path": str(path),
                        "sha256": "",
                        "size": path.stat().st_size,
                        "kind": "derived",
                    }
                )
        return items

    def add_candidate(
        self,
        value: str,
        *,
        source: str,
        method: str,
        confidence: float = 0.6,
        evidence: list[dict] | None = None,
    ) -> dict:
        self.check_active()
        return self.db.add_candidate(
            self.challenge["id"],
            value=value,
            source=source,
            method=method,
            confidence=confidence,
            evidence=evidence or [{"source": source, "method": method}],
            run_id=self.run_id,
        )

    @property
    def extra_flag_patterns(self) -> list[str]:
        return list(getattr(self.settings, "flag_patterns_list", []) or [])

    def scan_text(self, text: str, source: str, *, decode: bool = True) -> list[dict]:
        if decode:
            candidates = scan_text(
                text, flag_regex=self.flag_regex, source=source,
                extra_patterns=self.extra_flag_patterns,
            )
        else:
            candidates = find_flags(
                text, self.flag_regex, source, extra_patterns=self.extra_flag_patterns
            )
        for item in candidates:
            self.add_candidate(
                item["value"],
                source=item["source"],
                method=item.get("method", "regex"),
                confidence=float(item.get("confidence", 0.6)),
                evidence=[item],
            )
        clues = extract_clues(text)
        for kind, values in clues.items():
            for value in values:
                self.db.add_finding(
                    self.challenge["id"],
                    kind=f"clue:{kind}",
                    value=value,
                    source=source,
                    confidence=0.4,
                    run_id=self.run_id,
                )
        return candidates

    def scan_data(self, data: bytes, source: str) -> list[dict]:
        candidates = scan_bytes(
            data,
            flag_regex=self.flag_regex,
            source=source,
            max_bytes=self.settings.max_analysis_mb * 1024 * 1024,
            extra_patterns=self.extra_flag_patterns,
        )
        for item in candidates:
            self.add_candidate(
                item["value"],
                source=item["source"],
                method=item.get("method", "regex"),
                confidence=float(item.get("confidence", 0.6)),
                evidence=[item],
            )
        return candidates

    def scan_path(self, path: Path, source: str = "") -> list[dict]:
        candidates = scan_file(
            path,
            flag_regex=self.flag_regex,
            source=source or f"attachment:{path.name}",
            max_bytes=self.settings.max_analysis_mb * 1024 * 1024,
            extra_patterns=self.extra_flag_patterns,
        )
        for item in candidates:
            self.add_candidate(
                item["value"],
                source=item["source"],
                method=item.get("method", "regex"),
                confidence=float(item.get("confidence", 0.6)),
                evidence=[item],
            )
        return candidates

    def add_finding(
        self,
        kind: str,
        value: str,
        source: str,
        confidence: float = 0.6,
        metadata: dict | None = None,
    ) -> int | None:
        self.check_active()
        return self.db.add_finding(
            self.challenge["id"],
            kind=kind,
            value=value,
            source=source,
            confidence=confidence,
            metadata=metadata,
            run_id=self.run_id,
        )

    def add_clue(self, kind: str, value: str, source: str) -> None:
        self.add_finding(f"clue:{kind}", value, source, confidence=0.35)

    def save_artifact(self, name: str, data: bytes) -> Path:
        self.check_active()
        directory = self.workspace / "extracted" / self.run_id
        directory.mkdir(parents=True, exist_ok=True)
        safe_name = "".join(char if char.isalnum() or char in "._-" else "_" for char in name)[:120]
        path = directory / f"{uuid.uuid4().hex[:6]}-{safe_name}"
        path.write_bytes(data)
        return path

    def run_command(
        self,
        argv: list[str],
        *,
        timeout: int | None = None,
        cwd: Path | None = None,
        input_data: bytes | None = None,
        env: dict[str, str] | None = None,
        writable_paths: list[Path] | None = None,
    ) -> dict:
        """Run a trusted analyzer binary in the isolated sandbox when possible.

        Challenge binaries are never run through this helper; analyser commands
        use the solver image read-only with no network unless the run budget
        explicitly allows it.  ``CTF_HUNTER_ANALYZER_SANDBOX=auto`` falls back
        to the host only when Docker or the binary is unavailable.
        """
        if not argv:
            raise ValueError("empty argv")
        self.check_active()
        from ..analyzer_sandbox import network_for, run_analyzer_command

        limit = timeout or self.settings.technique_timeout_seconds
        remaining = self.seconds_left()
        if remaining is not None:
            limit = min(limit, max(1, int(remaining)))
        started = time.monotonic()
        allow_network = bool(self.budget.get("allow_network"))
        result = run_analyzer_command(
            [str(item) for item in argv],
            timeout=min(limit, self.settings.technique_timeout_seconds),
            text=True,
            cwd=cwd,
            workspace=self.workspace,
            writable_paths=writable_paths or [],
            network=network_for(argv[0], allow_network=allow_network),
            input_data=input_data,
            env=env,
            settings=self.settings,
        )
        stdout = str(result.get("stdout") or "")[: self.settings.max_output_chars]
        stderr = str(result.get("stderr") or "")[:20_000]
        return {
            "ok": result.get("returncode") == 0,
            "returncode": int(result.get("returncode", -1)),
            "stdout": stdout,
            "stderr": stderr,
            "duration_ms": int((time.monotonic() - started) * 1000),
            "timed_out": bool(result.get("timed_out")),
            "sandboxed": bool(result.get("sandboxed")),
            "execution_mode": str(result.get("mode") or ""),
        }

    def result(
        self,
        technique_id: str,
        *,
        status: str = "ok",
        summary: str = "",
        output: Any = "",
        candidates: list[dict] | None = None,
        findings: list[dict] | None = None,
        clues: list[dict] | None = None,
        derived_files: list[str] | None = None,
        external_handoff: dict | None = None,
        error: str = "",
    ) -> TechniqueResult:
        if not isinstance(output, str):
            output = json.dumps(output, ensure_ascii=False, default=str)
        return TechniqueResult(
            technique_id=technique_id,
            status=status,  # type: ignore[arg-type]
            summary=summary[:1000],
            output=output[:20_000],
            candidates=(candidates or [])[:100],
            findings=(findings or [])[:100],
            clues=(clues or [])[:100],
            derived_files=(derived_files or [])[:50],
            external_handoff=external_handoff,
            error=error[:4000],
        )


def text_sources(ctx: TechniqueContext, *, max_chars: int = 200_000) -> list[tuple[str, str]]:
    """Collect challenge text plus printable strings from attachments."""
    sources: list[tuple[str, str]] = []
    parts = [ctx.challenge.get("description", "")]
    try:
        import json

        parts.extend(json.loads(ctx.challenge.get("hints_json") or "[]"))
    except (TypeError, json.JSONDecodeError):
        pass
    sources.append(("description", "\n".join(parts)[:max_chars]))
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        try:
            data = path.read_bytes()[: min(ctx.settings.max_analysis_mb * 1024 * 1024, 8 * 1024 * 1024)]
        except OSError:
            continue
        text = data.decode("latin-1", errors="ignore")
        if text.strip():
            sources.append((f"attachment:{attachment['name']}", text[:max_chars]))
    return sources


def flatten_candidates(candidates: list[dict]) -> list[str]:
    return list(dict.fromkeys(item.get("value", "") for item in candidates if item.get("value")))


def choose_attachment(ctx: TechniqueContext, kinds: Iterable[str]) -> list[dict]:
    wanted = set(kinds)
    return [
        item for item in ctx.all_files()
        if str(item.get("kind", "")).lower() in wanted
        or any(str(item.get("name", "")).lower().endswith(ext) for ext in wanted)
    ]
