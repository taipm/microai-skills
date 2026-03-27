# Story 1.2: Configuration and Context Module

Status: done

## Story

As a developer,
I want a centralized module for path resolution and BMAD detection,
So that all scripts consistently find BMAD and skill paths.

## Acceptance Criteria

1. **Given** scripts need to locate BMAD directories
   **When** BmadContext.discover() is called
   **Then** it returns context with skill_root, bmad_root, agents_dir, manifest_path, sidecar_dir

2. **Given** discovery starts from any subdirectory in the project
   **When** BmadContext.discover() is called
   **Then** it walks up the directory tree to find SKILL.md and .bmad/
   **And** returns valid paths regardless of starting location

3. **Given** BMAD directory (.bmad/) is not found
   **When** BmadContext.discover() is called
   **Then** it raises an appropriate BmadSkillsError subclass
   **And** the error message includes actionable suggestion

4. **Given** SKILL.md is not found
   **When** BmadContext.discover() is called
   **Then** it raises an appropriate error
   **And** suggests checking the script is run from within a skill

5. **Given** BmadContext is successfully created
   **When** accessing any path attribute
   **Then** paths are absolute Path objects
   **And** paths use correct separators for the platform

6. **Given** a custom starting path is provided
   **When** BmadContext.discover(start_path=...) is called
   **Then** discovery starts from that path instead of cwd

## Tasks / Subtasks

- [x] Task 1: Create `scripts/_config.py` file (AC: 1, 5)
  - [x] 1.1: Add file header with `from __future__ import annotations`
  - [x] 1.2: Import required stdlib modules (pathlib, typing, dataclasses)
  - [x] 1.3: Import `BmadSkillsError` from `._errors`

- [x] Task 2: Define BmadContext dataclass (AC: 1, 5)
  - [x] 2.1: Define `@dataclass` with `frozen=True` for immutability
  - [x] 2.2: Define path attributes: skill_root, bmad_root, agents_dir, manifest_path, sidecar_dir
  - [x] 2.3: Add type hints as `Path` for all attributes

- [x] Task 3: Implement discovery algorithm (AC: 1, 2, 6)
  - [x] 3.1: Create `discover(cls, start_path: Optional[Path] = None) -> BmadContext` classmethod
  - [x] 3.2: Default start_path to `Path.cwd()` if not provided
  - [x] 3.3: Walk up directory tree looking for SKILL.md to find skill_root
  - [x] 3.4: Continue walking up from skill_root.parent to find .bmad/ directory
  - [x] 3.5: Derive agents_dir, manifest_path, sidecar_dir from bmad_root

- [x] Task 4: Implement error handling (AC: 3, 4)
  - [x] 4.1: Create new exception class `SkillNotFoundError` (code E007) in `_errors.py`
  - [x] 4.2: Create new exception class `BmadNotFoundError` (code E008) in `_errors.py`
  - [x] 4.3: Raise `SkillNotFoundError` when SKILL.md not found
  - [x] 4.4: Raise `BmadNotFoundError` when .bmad/ not found
  - [x] 4.5: Include actionable hints in error messages

- [x] Task 5: Add path derivation logic (AC: 1)
  - [x] 5.1: Derive `agents_dir` as `bmad_root / 'custom' / 'agents'`
  - [x] 5.2: Derive `manifest_path` as `bmad_root / '_cfg' / 'agent-manifest.csv'`
  - [x] 5.3: Derive `sidecar_dir` as `bmad_root / 'agent-sidecar'`
  - [x] 5.4: Return all paths as absolute using `.resolve()`

- [x] Task 6: Update `scripts/__init__.py` exports (AC: all)
  - [x] 6.1: Import BmadContext from `._config`
  - [x] 6.2: Add to `__all__` exports list
  - [x] 6.3: Import and export new exception classes

- [x] Task 7: Create unit tests `tests/test_config.py` (AC: 1-6)
  - [x] 7.1: Test successful discovery with mock skill structure
  - [x] 7.2: Test discovery from subdirectory
  - [x] 7.3: Test SkillNotFoundError when SKILL.md missing
  - [x] 7.4: Test BmadNotFoundError when .bmad/ missing
  - [x] 7.5: Test custom start_path parameter
  - [x] 7.6: Test all derived paths are correct
  - [x] 7.7: Test paths are absolute Path objects

## Dev Notes

### Architecture Compliance

**File Location:** `scripts/_config.py`
- Underscore prefix indicates internal module (AR7)
- Will be imported by all other scripts via `from ._config import BmadContext`

**Python 3.8 Compatibility Rules (CRITICAL):**
- Use `Optional[Path]` not `Path | None`
- Use `from __future__ import annotations` at top for forward references
- NO walrus operator (`:=`)
- NO match/case statements

**Import Pattern (from project_context.md):**
```python
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from ._errors import BmadSkillsError
```

### Technical Implementation Pattern

**BmadContext Dataclass:**
```python
@dataclass(frozen=True)
class BmadContext:
    """Resolved paths for BMAD and skill directories.

    Use BmadContext.discover() to auto-detect paths from current directory.
    """
    skill_root: Path      # .claude/skills/bmad-skills/
    bmad_root: Path       # .bmad/
    agents_dir: Path      # .bmad/custom/agents/
    manifest_path: Path   # .bmad/_cfg/agent-manifest.csv
    sidecar_dir: Path     # .bmad/agent-sidecar/

    @classmethod
    def discover(cls, start_path: Optional[Path] = None) -> BmadContext:
        """Auto-discover BMAD and skill paths from current directory.

        Args:
            start_path: Directory to start search from. Defaults to cwd.

        Returns:
            BmadContext with all paths resolved.

        Raises:
            SkillNotFoundError: If SKILL.md not found in tree
            BmadNotFoundError: If .bmad/ not found in tree
        """
```

**Discovery Algorithm:**
```python
def discover(cls, start_path: Optional[Path] = None) -> BmadContext:
    current = (start_path or Path.cwd()).resolve()

    # Phase 1: Find skill_root by locating SKILL.md
    skill_root = None
    search = current
    while search != search.parent:  # Stop at filesystem root
        if (search / 'SKILL.md').exists():
            skill_root = search
            break
        search = search.parent

    if skill_root is None:
        raise SkillNotFoundError(current)

    # Phase 2: Find bmad_root by locating .bmad/
    bmad_root = None
    search = skill_root.parent
    while search != search.parent:
        if (search / '.bmad').is_dir():
            bmad_root = search / '.bmad'
            break
        search = search.parent

    if bmad_root is None:
        raise BmadNotFoundError(skill_root)

    # Phase 3: Derive other paths
    return cls(
        skill_root=skill_root,
        bmad_root=bmad_root,
        agents_dir=bmad_root / 'custom' / 'agents',
        manifest_path=bmad_root / '_cfg' / 'agent-manifest.csv',
        sidecar_dir=bmad_root / 'agent-sidecar',
    )
```

### New Exception Classes

**Add to `_errors.py`:**

```python
class SkillNotFoundError(BmadSkillsError):
    """E007: SKILL.md not found in directory tree."""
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
    """E008: .bmad/ directory not found in project tree."""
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
```

### Error Code Taxonomy Update

| Code | Exception Class | Raised By | Context Stored |
|------|-----------------|-----------|----------------|
| E001 | AgentNotFoundError | provision.py | agent_name, available |
| E002 | ManifestConflictError | register.py | agent_name, existing_path |
| E003 | SidecarInitError | init_sidecar.py | agent_name, sidecar_path |
| E004 | KnowledgeValidationError | validate.py | file_path, line_count |
| E005 | BmadIncompatibleError | provision.py | required_version, found_version |
| E006 | PartialProvisionError | provision.py | agent_name, failed_step |
| E007 | SkillNotFoundError | _config.py | search_start |
| E008 | BmadNotFoundError | _config.py | skill_root |

### Testing Requirements

**Test File:** `tests/test_config.py`

**Test Naming Pattern:**
```
test_<class>_<scenario>_<expected>
```

**Required Test Cases:**

```python
# Success scenarios
def test_bmadcontext_discover_from_skill_root_succeeds():
    """Discovery works when starting from skill root."""

def test_bmadcontext_discover_from_subdirectory_succeeds():
    """Discovery works when starting from scripts/ subdirectory."""

def test_bmadcontext_discover_custom_start_path_works():
    """Custom start_path parameter is respected."""

def test_bmadcontext_paths_are_absolute():
    """All returned paths are absolute Path objects."""

def test_bmadcontext_derived_paths_correct():
    """agents_dir, manifest_path, sidecar_dir are correctly derived."""

# Error scenarios
def test_bmadcontext_discover_no_skillmd_raises_e007():
    """SkillNotFoundError raised when SKILL.md not found."""

def test_bmadcontext_discover_no_bmad_raises_e008():
    """BmadNotFoundError raised when .bmad/ not found."""

def test_skillnotfounderror_message_includes_path():
    """E007 error message includes search start path."""

def test_bmadnotfounderror_message_includes_hint():
    """E008 error message includes actionable hint."""

# Dataclass behavior
def test_bmadcontext_is_frozen():
    """BmadContext is immutable (frozen=True)."""

def test_bmadcontext_equality():
    """Two BmadContext with same paths are equal."""
```

**Fixture Structure:**

Create test fixtures that simulate project structure:
```
tests/fixtures/
├── mock_project/           # Full project with .bmad and skill
│   ├── .bmad/
│   │   ├── _cfg/
│   │   │   └── agent-manifest.csv
│   │   ├── custom/
│   │   │   └── agents/
│   │   └── agent-sidecar/
│   └── .claude/
│       └── skills/
│           └── test-skill/
│               ├── SKILL.md
│               └── scripts/
├── skill_only/             # Skill without .bmad
│   └── test-skill/
│       └── SKILL.md
└── empty_project/          # No SKILL.md, no .bmad
    └── src/
```

### Project Structure Impact

**Files to Create:**
- `.claude/skills/bmad-skills/scripts/_config.py` - Main module
- `.claude/skills/bmad-skills/tests/test_config.py` - Test suite

**Files to Modify:**
- `.claude/skills/bmad-skills/scripts/_errors.py` - Add E007, E008
- `.claude/skills/bmad-skills/scripts/__init__.py` - Add exports

### Dependencies

**From Story 1.1 (COMPLETED):**
- `BmadSkillsError` base class
- Exception hierarchy pattern
- `__init__.py` export pattern

**Used By (Future Stories):**
- Story 1.3: CLI Output Formatting Module - uses BmadContext for paths
- Story 2.1: Required Files Validation - uses skill_root for agent lookup
- Story 3.1: Manifest Reading - uses manifest_path
- Story 3.4: Sidecar Initialization - uses sidecar_dir
- Story 4.2: Single Agent Provisioning - uses all paths

### Lessons from Story 1.1

1. **Always include Hint in error messages** - Base class now has Hint
2. **Use package imports in tests** - No sys.path manipulation
3. **Add `__all__` to all modules** - Explicit exports
4. **Test count grows during review** - Plan for test expansion

### References

- [Source: docs/architecture.md#Config-Resolution] - BmadContext class definition
- [Source: docs/architecture.md#Project-Structure] - Path derivation rules
- [Source: docs/project_context.md#Exception-Hierarchy-Pattern] - Error patterns
- [Source: docs/project_context.md#Python-3.8-Compatibility-Rules] - Compatibility
- [Source: docs/epics.md#Story-1.2] - Story requirements
- [Source: docs/sprint-artifacts/1-1-exception-hierarchy-module.md] - Learnings

## Senior Developer Review (AI)

**Review Date:** 2025-12-09
**Review Outcome:** Approved (with fixes applied)
**Reviewer:** Claude Opus 4.5

### Findings Summary

| Severity | Count | Status |
|----------|-------|--------|
| High | 0 | - |
| Medium | 3 | Fixed |
| Low | 2 | Deferred |

### Action Items

- [x] [Med] M2: Improved weak cwd test - now properly tests cwd behavior using os.chdir()
- [x] [Med] M3: Added 3 new tests for path resolution consistency
- [x] [Med] M4: Fixed _find_skill_root() to consistently use .resolve() like _find_bmad_root()
- [ ] [Low] L1: Dev Notes import example doesn't match actual code (cosmetic)
- [ ] [Low] L2: Test file lacks __all__ declaration (not required for tests)

### Review Notes

All acceptance criteria verified implemented. Code quality is good with proper Python 3.8 compatibility. 69 tests pass after fixes applied (42 from Story 1.1 + 27 from Story 1.2). Implementation follows architecture patterns correctly. Path resolution is now consistent across all methods.

## Dev Agent Record

### Context Reference

<!-- Story context ready - comprehensive developer guide created -->

### Agent Model Used

Claude Opus 4.5 (claude-opus-4-5-20251101)

### Debug Log References

- All 24 unit tests for _config.py passed on first run
- Full test suite (66 tests) passed with no regressions
- Python 3.8+ compatibility verified (using Optional[Path], from __future__ import annotations)

### Completion Notes List

- Story drafted with all technical details from architecture and project_context
- Python 3.8 compatibility rules applied
- Two new exception classes defined (E007, E008) in _errors.py
- Test requirements defined with specific test cases
- No external dependencies required (stdlib only)
- Dependencies on Story 1.1 documented
- Implementation completed 2025-12-09:
  - Created BmadContext dataclass with frozen=True for immutability
  - Implemented discover() classmethod with two-phase algorithm (find SKILL.md, then .bmad/)
  - Added _find_skill_root() and _find_bmad_root() helper methods
  - Path derivation: agents_dir, manifest_path, sidecar_dir from bmad_root
  - All paths returned as absolute using .resolve()
  - E007 SkillNotFoundError and E008 BmadNotFoundError with actionable hints
  - Comprehensive test suite with 24 test cases covering all ACs
  - All 66 tests pass (42 from Story 1.1 + 24 new)

### File List

Files created/modified:

- `.claude/skills/bmad-skills/scripts/_config.py` - New module (created, modified: added .resolve() to _find_skill_root)
- `.claude/skills/bmad-skills/scripts/_errors.py` - Added E007, E008 (modified)
- `.claude/skills/bmad-skills/scripts/__init__.py` - Added exports for BmadContext, SkillNotFoundError, BmadNotFoundError (modified)
- `.claude/skills/bmad-skills/tests/test_config.py` - Test suite with 27 tests (created, modified: improved cwd test, added path resolution tests)

## Change Log

- 2025-12-09: Story created with comprehensive developer guidance
- 2025-12-09: Implementation completed - all 7 tasks done, 24 new tests, 66 total tests passing
- 2025-12-09: Code review completed - 3 medium issues fixed, 2 low deferred, 69 total tests passing
