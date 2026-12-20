"""Technique discovery. Importing this package registers every implementation."""

from .base import REGISTRY, Technique, TechniqueContext, register
from . import recon  # noqa: F401
from . import crypto  # noqa: F401
from . import forensics  # noqa: F401
from . import stego  # noqa: F401
from . import web  # noqa: F401
from . import reverse  # noqa: F401
from . import pwn  # noqa: F401
from . import osint  # noqa: F401
from . import misc  # noqa: F401
from . import forensic_timeline  # noqa: F401
from . import artifact_chains  # noqa: F401

__all__ = ["REGISTRY", "Technique", "TechniqueContext", "register"]
