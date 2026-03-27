"""Configuration and context module for bmad-skills.

This module provides centralized path resolution and BMAD detection
for all scripts in the bmad-skills package.

The BmadContext dataclass holds all resolved paths and can auto-discover
the project structure from any subdirectory.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from ._errors import BmadNotFoundError, SkillNotFoundError


@dataclass(frozen=True)
class BmadContext:
    """Resolved paths for BMAD and skill directories.

    Use BmadContext.discover() to auto-detect paths from current directory.
    All paths are absolute Path objects.

    Attributes:
        skill_root: Root directory of the skill (.claude/skills/bmad-skills/)
        bmad_root: Root directory of BMAD installation (.bmad/)
        agents_dir: Directory for custom agents (.bmad/custom/agents/)
        manifest_path: Path to agent manifest CSV (.bmad/_cfg/agent-manifest.csv)
        sidecar_dir: Directory for agent sidecars (.bmad/agent-sidecar/)
    """

    skill_root: Path
    bmad_root: Path
    agents_dir: Path
    manifest_path: Path
    sidecar_dir: Path

    @classmethod
    def discover(cls, start_path: Optional[Path] = None) -> BmadContext:
        """Auto-discover BMAD and skill paths from current directory.

        The discovery algorithm:
        1. Starting from start_path (or cwd), walk up to find SKILL.md
        2. From skill_root's parent, walk up to find .bmad/ directory
        3. Derive other paths from bmad_root

        Args:
            start_path: Directory to start search from. Defaults to cwd.

        Returns:
            BmadContext with all paths resolved as absolute paths.

        Raises:
            SkillNotFoundError: If SKILL.md not found in directory tree
            BmadNotFoundError: If .bmad/ not found in project tree
        """
        current = (start_path or Path.cwd()).resolve()

        # Phase 1: Find skill_root by locating SKILL.md
        skill_root = cls._find_skill_root(current)

        # Phase 2: Find bmad_root by locating .bmad/
        bmad_root = cls._find_bmad_root(skill_root)

        # Phase 3: Derive other paths from bmad_root
        return cls(
            skill_root=skill_root,
            bmad_root=bmad_root,
            agents_dir=(bmad_root / 'custom' / 'agents').resolve(),
            manifest_path=(bmad_root / '_cfg' / 'agent-manifest.csv').resolve(),
            sidecar_dir=(bmad_root / 'agent-sidecar').resolve(),
        )

    @classmethod
    def _find_skill_root(cls, start: Path) -> Path:
        """Walk up directory tree to find SKILL.md.

        Args:
            start: Directory to start search from.

        Returns:
            Path to the directory containing SKILL.md.

        Raises:
            SkillNotFoundError: If SKILL.md not found before reaching root.
        """
        search = start
        while search != search.parent:  # Stop at filesystem root
            if (search / 'SKILL.md').exists():
                return search.resolve()
            search = search.parent

        # Check root directory itself
        if (search / 'SKILL.md').exists():
            return search.resolve()

        raise SkillNotFoundError(start)

    @classmethod
    def _find_bmad_root(cls, skill_root: Path) -> Path:
        """Walk up directory tree from skill_root to find .bmad/.

        Args:
            skill_root: The skill root to start searching from.

        Returns:
            Path to the .bmad/ directory.

        Raises:
            BmadNotFoundError: If .bmad/ not found before reaching root.
        """
        search = skill_root.parent
        while search != search.parent:  # Stop at filesystem root
            bmad_dir = search / '.bmad'
            if bmad_dir.is_dir():
                return bmad_dir.resolve()
            search = search.parent

        # Check root directory itself
        bmad_dir = search / '.bmad'
        if bmad_dir.is_dir():
            return bmad_dir.resolve()

        raise BmadNotFoundError(skill_root)


# Export public API
__all__ = ['BmadContext']
