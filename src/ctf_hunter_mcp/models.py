"""Pydantic models used by the solver and MCP tools."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

Category = Literal[
    "crypto",
    "forensics",
    "stego",
    "web",
    "reverse",
    "pwn",
    "osint",
    "misc",
    "active-directory",
]


class ChallengeInput(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str = Field(default="", max_length=100_000)
    category: str = "auto"
    flag_regex: str = ""
    target: str = ""
    source_url: str = ""
    hints: list[str] = Field(default_factory=list)


class Classification(BaseModel):
    primary: Category
    secondary: list[Category] = Field(default_factory=list)
    confidence: float = Field(ge=0, le=1)
    complexity: Literal["easy", "medium", "hard", "expert"] = "medium"
    complexity_score: int = Field(default=0, ge=0, le=100)
    signals: list[str] = Field(default_factory=list)
    rationale: str = ""


class TechniqueSpec(BaseModel):
    id: str
    title: str
    categories: list[str]
    priority: int = Field(default=50, ge=0, le=100)
    cost: int = Field(default=1, ge=1, le=10)
    requires_network: bool = False
    requires_execution: bool = False
    external_mcp: str = ""
    external_tool: str = ""
    description: str = ""


class TechniqueResult(BaseModel):
    technique_id: str
    status: Literal["ok", "no_signal", "failed", "skipped", "timeout"] = "ok"
    summary: str = ""
    output: str = ""
    candidates: list[dict[str, Any]] = Field(default_factory=list)
    findings: list[dict[str, Any]] = Field(default_factory=list)
    clues: list[dict[str, Any]] = Field(default_factory=list)
    derived_files: list[str] = Field(default_factory=list)
    external_handoff: dict[str, Any] | None = None
    error: str = ""
    duration_ms: int = 0


class SolveBudget(BaseModel):
    max_techniques: int = 30
    time_budget_seconds: int = 600
    max_parallel: int = 3
    max_external_calls: int = 20
    allow_network: bool = False
    allow_execution: bool = False
    stop_on_strong_candidate: bool = True


class Candidate(BaseModel):
    value: str
    source: str = ""
    method: str = ""
    confidence: float = 0.5
    evidence: list[dict[str, Any]] = Field(default_factory=list)


class RunStarted(BaseModel):
    run_id: str
    challenge_id: str
    status: str
    mode: str
    started_at: str
