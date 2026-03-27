"""bmad-skills: Agent provisioning for BMAD Framework."""
from __future__ import annotations

__version__ = '1.0.0'

# Export exception hierarchy for convenient imports
from ._errors import (
    BmadSkillsError,
    AgentNotFoundError,
    ManifestConflictError,
    SidecarInitError,
    KnowledgeValidationError,
    BmadIncompatibleError,
    PartialProvisionError,
    SkillNotFoundError,
    BmadNotFoundError,
)

# Export configuration classes
from ._config import BmadContext

# Export output formatting utilities
from ._output import (
    Colors,
    ProgressTree,
    OutputLevel,
    set_level,
    get_level,
    print_error,
    print_info,
    print_debug,
)

__all__ = [
    '__version__',
    # Configuration
    'BmadContext',
    # Exceptions
    'BmadSkillsError',
    'AgentNotFoundError',
    'ManifestConflictError',
    'SidecarInitError',
    'KnowledgeValidationError',
    'BmadIncompatibleError',
    'PartialProvisionError',
    'SkillNotFoundError',
    'BmadNotFoundError',
    # Output formatting
    'Colors',
    'ProgressTree',
    'OutputLevel',
    'set_level',
    'get_level',
    'print_error',
    'print_info',
    'print_debug',
]
