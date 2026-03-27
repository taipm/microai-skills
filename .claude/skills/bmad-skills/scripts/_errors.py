"""Exception hierarchy for bmad-skills.

This module defines all custom exceptions used by bmad-skills scripts.
Each exception has:
- A unique error code (E001-E006)
- Human-readable description
- Contextual information
- Actionable suggestion (Hint/Try)

All exceptions inherit from BmadSkillsError for unified error handling.
"""
from __future__ import annotations

from pathlib import Path
from typing import List, Optional


class BmadSkillsError(Exception):
    """Base exception for all bmad-skills errors.

    All bmad-skills exceptions inherit from this class, enabling unified
    error handling with `except BmadSkillsError`.

    Attributes:
        code: Error code in format E + 3 digits (e.g., E001)
        message: Human-readable error description
    """

    code: str = 'E000'

    def __init__(self, message: str = '') -> None:
        self.message = message
        super().__init__(str(self))

    def __str__(self) -> str:
        if self.message:
            return f"{self.code}: {self.message}\nHint: Check the error details and consult documentation."
        return f"{self.code}: An error occurred.\nHint: Check the error details and consult documentation."


class AgentNotFoundError(BmadSkillsError):
    """E001: Agent not found in library.

    Raised when a requested agent name does not exist in the agent library.

    Attributes:
        agent_name: The name that was requested but not found
        available: List of valid agent names in the library
    """

    code = 'E001'

    def __init__(self, agent_name: str, available: List[str]) -> None:
        self.agent_name = agent_name
        self.available = available
        super().__init__(str(self))

    def __str__(self) -> str:
        available_str = ', '.join(self.available) if self.available else '(none)'
        return (
            f"E001: Agent '{self.agent_name}' not found in library.\n"
            f"Available agents: {available_str}\n"
            f"Hint: Check spelling or run with --list to see all agents."
        )


class ManifestConflictError(BmadSkillsError):
    """E002: Agent already exists in manifest.

    Raised when attempting to register an agent that already exists
    in the BMAD manifest.

    Attributes:
        agent_name: The conflicting agent name
        existing_path: Path to the existing agent installation
    """

    code = 'E002'

    def __init__(self, agent_name: str, existing_path: Optional[Path] = None) -> None:
        self.agent_name = agent_name
        self.existing_path = existing_path
        super().__init__(str(self))

    def __str__(self) -> str:
        msg = f"E002: Agent '{self.agent_name}' already exists in manifest.\n"
        if self.existing_path:
            msg += f"Current agent location: {self.existing_path}\n"
        msg += (
            "Resolution options:\n"
            "  --force      Overwrite existing agent\n"
            "  --rename     Use different name\n"
            "Hint: Use --force to update the existing agent."
        )
        return msg


class SidecarInitError(BmadSkillsError):
    """E003: Failed to initialize agent sidecar.

    Raised when the sidecar directory or files cannot be created.

    Attributes:
        agent_name: The agent whose sidecar failed to initialize
        sidecar_path: The path where sidecar creation failed
        reason: Optional reason for the failure
    """

    code = 'E003'

    def __init__(
        self,
        agent_name: str,
        sidecar_path: Optional[Path] = None,
        reason: Optional[str] = None
    ) -> None:
        self.agent_name = agent_name
        self.sidecar_path = sidecar_path
        self.reason = reason
        super().__init__(str(self))

    def __str__(self) -> str:
        msg = f"E003: Failed to initialize sidecar for agent '{self.agent_name}'.\n"
        if self.sidecar_path:
            msg += f"Sidecar path: {self.sidecar_path}\n"
        if self.reason:
            msg += f"Reason: {self.reason}\n"
        msg += "Hint: Check directory permissions and available disk space."
        return msg


class KnowledgeValidationError(BmadSkillsError):
    """E004: Knowledge file validation failed.

    Raised when a knowledge file exceeds size limits or has invalid format.

    Attributes:
        file_path: Path to the invalid knowledge file
        line_count: Actual line count of the file
        max_lines: Maximum allowed lines (default 500)
    """

    code = 'E004'

    def __init__(
        self,
        file_path: Path,
        line_count: int,
        max_lines: int = 500
    ) -> None:
        self.file_path = file_path
        self.line_count = line_count
        self.max_lines = max_lines
        super().__init__(str(self))

    def __str__(self) -> str:
        return (
            f"E004: Knowledge file exceeds size limit.\n"
            f"File: {self.file_path}\n"
            f"Lines: {self.line_count} (max: {self.max_lines})\n"
            f"Hint: Split the file into smaller sections (max {self.max_lines} lines each)."
        )


class BmadIncompatibleError(BmadSkillsError):
    """E005: BMAD version incompatible.

    Raised when the installed BMAD version does not meet agent requirements.

    Attributes:
        required_version: Version required by the agent
        found_version: Version found in the BMAD installation
    """

    code = 'E005'

    def __init__(self, required_version: str, found_version: str) -> None:
        self.required_version = required_version
        self.found_version = found_version
        super().__init__(str(self))

    def __str__(self) -> str:
        return (
            f"E005: BMAD version incompatible.\n"
            f"Required: {self.required_version}\n"
            f"Found: {self.found_version}\n"
            f"Hint: Upgrade BMAD to version {self.required_version} or higher."
        )


class PartialProvisionError(BmadSkillsError):
    """E006: Provisioning failed after partial completion.

    Raised when provisioning fails partway through, triggering a rollback.

    Attributes:
        agent_name: The agent that failed to provision
        failed_step: The step where provisioning failed
        rolled_back: Whether rollback was successful
    """

    code = 'E006'

    def __init__(
        self,
        agent_name: str,
        failed_step: str,
        rolled_back: bool = True
    ) -> None:
        self.agent_name = agent_name
        self.failed_step = failed_step
        self.rolled_back = rolled_back
        super().__init__(str(self))

    def __str__(self) -> str:
        msg = f"E006: Provisioning failed for agent '{self.agent_name}'.\n"
        msg += f"Failed at step: {self.failed_step}\n"
        if self.rolled_back:
            msg += "Rollback: Completed successfully - no partial state remains.\n"
        else:
            msg += "Rollback: FAILED - manual cleanup may be required.\n"
        msg += "Hint: Check the error details above and retry provisioning."
        return msg


class SkillNotFoundError(BmadSkillsError):
    """E007: SKILL.md not found in directory tree.

    Raised when the skill root cannot be located by finding SKILL.md.

    Attributes:
        search_start: The directory where the search began
    """

    code = 'E007'

    def __init__(self, search_start: Path) -> None:
        self.search_start = search_start
        super().__init__(str(self))

    def __str__(self) -> str:
        return (
            f"E007: SKILL.md not found in directory tree.\n"
            f"Search started from: {self.search_start}\n"
            f"Hint: Run this script from within the bmad-skills folder, "
            f"or ensure SKILL.md exists in the skill root."
        )


class BmadNotFoundError(BmadSkillsError):
    """E008: .bmad/ directory not found in project tree.

    Raised when the BMAD root directory cannot be located.

    Attributes:
        skill_root: The skill root from which the search began
    """

    code = 'E008'

    def __init__(self, skill_root: Path) -> None:
        self.skill_root = skill_root
        super().__init__(str(self))

    def __str__(self) -> str:
        return (
            f"E008: .bmad/ directory not found in project tree.\n"
            f"Skill found at: {self.skill_root}\n"
            f"Hint: Ensure this project has BMAD Framework installed. "
            f"The .bmad/ directory should exist at the project root."
        )


# Export all exception classes
__all__ = [
    'BmadSkillsError',
    'AgentNotFoundError',
    'ManifestConflictError',
    'SidecarInitError',
    'KnowledgeValidationError',
    'BmadIncompatibleError',
    'PartialProvisionError',
    'SkillNotFoundError',
    'BmadNotFoundError',
]
