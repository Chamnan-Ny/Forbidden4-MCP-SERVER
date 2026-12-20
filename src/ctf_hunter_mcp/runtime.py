"""Process-wide runtime objects (settings, DB, solve manager)."""

from __future__ import annotations

import threading
from dataclasses import dataclass

from .config import Settings, get_settings
from .db import Database
from .orchestrator import SolveManager
from .specialists import SpecialistManager


@dataclass
class Runtime:
    settings: Settings
    db: Database
    manager: SolveManager
    specialists: SpecialistManager


_RUNTIME: Runtime | None = None
_LOCK = threading.Lock()


def get_runtime() -> Runtime:
    global _RUNTIME
    if _RUNTIME is None:
        with _LOCK:
            if _RUNTIME is None:
                settings = get_settings()
                settings.ensure_directories()
                db = Database(settings.db_path)
                _RUNTIME = Runtime(
                    settings,
                    db,
                    SolveManager(settings, db),
                    SpecialistManager(settings),
                )
    return _RUNTIME


def reset_runtime() -> None:
    """Test hook: rebuild settings/DB/manager on the next call."""
    global _RUNTIME
    with _LOCK:
        if _RUNTIME is not None:
            try:
                _RUNTIME.specialists.close()
            except Exception:
                pass
        _RUNTIME = None
        get_settings.cache_clear()
