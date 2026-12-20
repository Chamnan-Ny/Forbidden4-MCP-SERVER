"""Validated runtime configuration for CTF Hunter MCP."""

from __future__ import annotations

import os
import shutil
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="CTF_HUNTER_",
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    workspace: Path = PROJECT_ROOT
    challenges_dir: Path = PROJECT_ROOT / "challenges"
    reports_dir: Path = PROJECT_ROOT / "reports"
    knowledge_dir: Path = PROJECT_ROOT / "knowledge"
    skills_dir: Path = PROJECT_ROOT / "skills"
    data_dir: Path = Path.home() / ".local" / "share" / "ctf-hunter-mcp"
    cache_dir: Path = Path.home() / ".cache" / "ctf-hunter-mcp"
    libc_matrix_dir: Path = Path.home() / ".local" / "share" / "ctf-hunter-mcp" / "libc-matrix"

    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    # Safety defaults. Network and binary execution are opt-in.
    allow_network: bool = False
    enable_execution: bool = False
    docker_image: str = "ctf-hunter-sandbox:latest"
    docker_memory_mb: int = Field(default=512, ge=128, le=8192)
    docker_cpus: float = Field(default=1.0, ge=0.25, le=8.0)
    docker_timeout_seconds: int = Field(default=30, ge=1, le=600)

    # General solver sandbox. This is the layer that runs AI-written code, not
    # just the challenge binary. It is still containerized; network mode is a
    # per-call choice so local solvers stay offline unless asked.
    solver_image: str = "ctf-hunter-solver:latest"
    skill_sandbox: bool = True
    # Trusted analyzer binaries (tshark, binwalk, SleuthKit, readelf, zsteg,
    # tesseract, ...) run inside the solver image by default when Docker is
    # available. "auto" attempts the sandbox first and falls back to the host
    # only when Docker or a binary is unavailable inside the image; "strict"
    # refuses host fallback; "off" preserves legacy host-only execution.
    analyzer_sandbox: Literal["auto", "strict", "off"] = "auto"
    # A sandbox failure must not silently downgrade to host execution. Setting
    # this true is an explicit, documented decision to run skill steps on the
    # host when Docker is unavailable.
    skill_host_fallback: bool = False
    # Active network tools compare the URL against the challenge target. Set
    # this true only for a harness that intentionally contacts private/loopback
    # addresses outside the stored target.
    allow_private_targets: bool = False
    solver_memory_mb: int = Field(default=1024, ge=128, le=16384)
    solver_cpus: float = Field(default=2.0, ge=0.25, le=16.0)
    solver_pids_limit: int = Field(default=512, ge=16, le=4096)
    solver_timeout_seconds: int = Field(default=120, ge=1, le=3600)
    solver_max_code_chars: int = Field(default=200_000, ge=1_000, le=2_000_000)
    solver_allow_network: bool = False

    # Headless browser sandbox for authenticated web challenges, JavaScript
    # apps, screenshots, uploads, and DOM interaction.
    browser_image: str = "ctf-hunter-browser:latest"
    browser_memory_mb: int = Field(default=2048, ge=256, le=8192)
    browser_cpus: float = Field(default=2.0, ge=0.25, le=8.0)
    browser_pids_limit: int = Field(default=512, ge=16, le=4096)
    browser_timeout_seconds: int = Field(default=120, ge=1, le=1800)
    browser_max_code_chars: int = Field(default=200_000, ge=1_000, le=2_000_000)
    max_file_mb: int = Field(default=512, ge=1, le=8192)
    max_analysis_mb: int = Field(default=256, ge=1, le=4096)
    max_output_chars: int = Field(default=120_000, ge=1_000, le=2_000_000)

    # Solving budget defaults.
    max_techniques: int = Field(default=30, ge=1, le=200)
    time_budget_seconds: int = Field(default=600, ge=10, le=86_400)
    max_parallel: int = Field(default=3, ge=1, le=8)
    max_external_calls: int = Field(default=20, ge=0, le=200)
    # Extra evidence-driven replanning waves after the initial plan exhausts.
    # Each wave rescans derived artifacts/fragments and activates new skills
    # from accumulated non-flag evidence while budget remains.
    adaptive_waves: int = Field(default=1, ge=0, le=4)
    full_power_waves: int = Field(default=3, ge=1, le=5)
    technique_timeout_seconds: int = Field(default=120, ge=5, le=1_800)
    resume_failed_techniques: bool = False

    # Investigation engine and flag formats.
    # Newline-separated extra flag regexes, e.g. one per line for multiple
    # competition prefixes beyond the challenge's own flag_regex.
    flag_patterns: str = ""
    investigation_enabled: bool = True
    investigation_max_depth: int = Field(default=3, ge=0, le=8)
    investigation_max_artifacts: int = Field(default=200, ge=10, le=5000)

    # Tool capability inventory and adaptive model routing.
    capabilities_cache_ttl_seconds: int = Field(default=300, ge=0, le=86_400)
    # Approved tool installation is opt-in and dry-run by default.
    allow_tool_install: bool = False
    model_routing_enabled: bool = True
    model_profiles_file: Path = PROJECT_ROOT / "config" / "model_profiles.json"
    # Optional second-opinion verification reviewer. Disabled by default; only
    # calls a configured profile when explicitly enabled and a base_url exists.
    model_review_enabled: bool = False
    model_review_profile: str = ""
    model_review_timeout_seconds: int = Field(default=20, ge=1, le=120)

    # Import policy.
    import_roots: str = Field(
        default_factory=lambda: os.pathsep.join(
            [
                str(Path.home() / "Downloads"),
                str(Path.home() / "Desktop"),
                "/mnt/hgfs/CTF",
                "/tmp/opencode",
            ]
        )
    )

    # Specialist MCP registry (all external servers are stdio by default).
    specialists_config: Path = PROJECT_ROOT / "config" / "specialists.json"
    # Optional administrator-owned JSON profile file. Profiles are authoritative
    # for command/args/env/cwd/timeouts and may not set credential-style env names.
    specialist_profile_file: str = ""
    vol_image: str = ""
    specialist_startup_timeout: int = Field(default=45, ge=5, le=180)
    specialist_call_timeout: int = Field(default=180, ge=5, le=900)
    specialist_cache_ttl_seconds: int = Field(default=300, ge=0, le=86_400)
    specialist_cache_max_entries: int = Field(default=256, ge=0, le=10_000)

    # Integrations.
    ctfd_url: str | None = None
    ctfd_token: str | None = None
    ctfd_auto_submit: bool = False
    github_token: str | None = None
    neo4j_uri: str | None = None
    neo4j_user: str = "neo4j"
    neo4j_password: str | None = None
    neo4j_database: str = "neo4j"
    ghidra_mcp_url: str = "http://127.0.0.1:8089"
    hexstrike_url: str = "http://127.0.0.1:8888"
    x64dbg_url: str = ""

    # Geolocation / imagery providers (optional; tools report when unset).
    google_maps_api_key: str | None = None
    google_vision_api_key: str | None = None
    bing_search_key: str | None = None
    mapillary_token: str | None = None
    vlm_api_key: str | None = None
    vlm_base_url: str = ""
    vlm_model: str = ""
    ollama_host: str = ""

    @field_validator(
        "workspace",
        "challenges_dir",
        "reports_dir",
        "knowledge_dir",
        "skills_dir",
        "data_dir",
        "cache_dir",
        "libc_matrix_dir",
        mode="after",
    )
    @classmethod
    def _absolute(cls, value: Path) -> Path:
        return value.expanduser().resolve()

    @property
    def db_path(self) -> Path:
        return self.data_dir / "hunter.db"

    @property
    def flag_patterns_list(self) -> list[str]:
        return [
            line.strip()
            for line in str(self.flag_patterns or "").splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]

    @property
    def specialist_profile_path(self) -> Path | None:
        raw = str(self.specialist_profile_file or "").strip()
        return Path(raw).expanduser().resolve() if raw else None

    @property
    def extracted_dir(self) -> Path:
        return self.data_dir / "artifacts"

    @property
    def import_root_paths(self) -> list[Path]:
        roots = [self.workspace.expanduser().resolve()]
        for raw in self.import_roots.split(os.pathsep):
            if raw.strip():
                roots.append(Path(raw).expanduser().resolve())
        return list(dict.fromkeys(roots))

    def ensure_directories(self) -> None:
        for directory in (
            self.workspace,
            self.challenges_dir,
            self.reports_dir,
            self.knowledge_dir,
            self.knowledge_dir / "playbooks",
            self.knowledge_dir / "writeups",
            self.skills_dir,
            self.data_dir,
            self.cache_dir,
            self.libc_matrix_dir,
            self.extracted_dir,
        ):
            directory.mkdir(parents=True, exist_ok=True)

    def tool_status(self) -> dict[str, str]:
        """Report only tools that are actually present on this host."""
        names = [
            "docker",
            "tshark",
            "binwalk",
            "exiftool",
            "zsteg",
            "steghide",
            "zbarimg",
            "foremost",
            "fls",
            "icat",
            "nmap",
            "sqlmap",
            "ffuf",
            "hashcat",
            "john",
            "vol",
            "ghidraRun",
            "analyzeHeadless",
            "gdb",
            "ROPgadget",
            "checksec",
            "rizin",
            "radare2",
            "ncat",
            "socat",
            "patchelf",
            "one_gadget",
        ]
        result: dict[str, str] = {}
        for name in sorted(set(names)):
            path = shutil.which(name)
            if not path and name == "analyzeHeadless":
                candidate = Path("/root/ghidra/support/analyzeHeadless")
                path = str(candidate) if candidate.is_file() else None
            result[name] = path or ""
        return result


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
