# Story 1.1: Exception Hierarchy Module

Status: done

## Story

As a developer,
I want a consistent exception hierarchy with error codes,
So that all scripts report errors in a standardized, actionable format.

## Acceptance Criteria

1. **Given** a script encounters an error condition
   **When** it raises a BmadSkillsError subclass
   **Then** the exception includes error code (E001-E006)
   **And** the message includes actionable suggestion
   **And** the exception can be caught by parent class

2. **Given** any BmadSkillsError subclass is raised
   **When** the exception is converted to string
   **Then** the format is: `E00X: Description.\n<context>\nHint: <suggestion>`

3. **Given** multiple error types exist
   **When** catching exceptions in provision.py
   **Then** all subclasses can be caught with `except BmadSkillsError`
   **And** specific types can be caught individually when needed

4. **Given** E001 AgentNotFoundError is raised
   **When** the error is displayed
   **Then** it shows the requested agent name
   **And** lists available agents
   **And** suggests checking spelling or using --list

5. **Given** E002 ManifestConflictError is raised
   **When** the error is displayed
   **Then** it shows the conflicting agent name
   **And** mentions --force option
   **And** shows current agent location

6. **Given** E003-E006 errors are raised
   **When** each is displayed
   **Then** each has appropriate context and actionable suggestion

## Tasks / Subtasks

- [x] Task 1: Create `scripts/_errors.py` file (AC: 1, 2, 3)
  - [x] 1.1: Create base `BmadSkillsError` class with `code` class attribute
  - [x] 1.2: Implement `__str__` pattern for formatted output
  - [x] 1.3: Ensure inheritance from `Exception` for catchability

- [x] Task 2: Implement E001 AgentNotFoundError (AC: 4)
  - [x] 2.1: Define `code = 'E001'` class attribute
  - [x] 2.2: Implement `__init__(self, agent_name: str, available: List[str])`
  - [x] 2.3: Implement `__str__` with name, available list, and hint

- [x] Task 3: Implement E002 ManifestConflictError (AC: 5)
  - [x] 3.1: Define `code = 'E002'` class attribute
  - [x] 3.2: Implement `__init__(self, agent_name: str, existing_path: Path)`
  - [x] 3.3: Implement `__str__` with --force suggestion and location

- [x] Task 4: Implement E003 SidecarInitError (AC: 6)
  - [x] 4.1: Define `code = 'E003'` class attribute
  - [x] 4.2: Store agent_name and sidecar_path
  - [x] 4.3: Suggest checking permissions or disk space

- [x] Task 5: Implement E004 KnowledgeValidationError (AC: 6)
  - [x] 5.1: Define `code = 'E004'` class attribute
  - [x] 5.2: Store file_path and line_count
  - [x] 5.3: Suggest splitting file (max 500 lines)

- [x] Task 6: Implement E005 BmadIncompatibleError (AC: 6)
  - [x] 6.1: Define `code = 'E005'` class attribute
  - [x] 6.2: Store required_version and found_version
  - [x] 6.3: Suggest upgrading BMAD with version info

- [x] Task 7: Implement E006 PartialProvisionError (AC: 6)
  - [x] 7.1: Define `code = 'E006'` class attribute
  - [x] 7.2: Store agent_name and failed_step
  - [x] 7.3: Indicate rollback occurred and suggest retry

- [x] Task 8: Create unit tests `tests/test_errors.py`
  - [x] 8.1: Test inheritance hierarchy (isinstance checks)
  - [x] 8.2: Test error code format (E + 3 digits)
  - [x] 8.3: Test string output includes all required parts
  - [x] 8.4: Test each exception type individually

## Dev Notes

### Architecture Compliance

**File Location:** `scripts/_errors.py`
- Underscore prefix indicates internal module (AR7)
- Will be imported by all other scripts via `from ._errors import ...`

**Python 3.8 Compatibility Rules (CRITICAL):**
- Use `List[str]` not `list[str]`
- Use `Optional[Path]` not `Path | None`
- Add `from __future__ import annotations` at top for forward references
- NO walrus operator (`:=`)
- NO match/case statements

**Import Pattern (from project_context.md):**
```python
from __future__ import annotations

from pathlib import Path
from typing import List, Optional
```

### Technical Implementation Pattern

**Base Exception Pattern:**
```python
class BmadSkillsError(Exception):
    """Base exception for all bmad-skills errors."""
    code: str = 'E000'  # CLASS attribute, not instance

    def __init__(self, message: str = ''):
        self.message = message
        super().__init__(str(self))

    def __str__(self) -> str:
        return f"{self.code}: {self.message}"
```

**Subclass Pattern (E001 Example):**
```python
class AgentNotFoundError(BmadSkillsError):
    """E001: Agent not found in library."""
    code = 'E001'  # Override at class level

    def __init__(self, agent_name: str, available: List[str]):
        self.agent_name = agent_name
        self.available = available
        super().__init__(str(self))  # Calls our __str__

    def __str__(self) -> str:
        return (
            f"E001: Agent '{self.agent_name}' not found in library.\n"
            f"Available agents: {', '.join(self.available)}\n"
            f"Hint: Check spelling or run with --list to see all agents."
        )
```

### Error Code Taxonomy

| Code | Exception Class | Raised By | Context Stored |
|------|-----------------|-----------|----------------|
| E001 | AgentNotFoundError | provision.py | agent_name, available |
| E002 | ManifestConflictError | register.py | agent_name, existing_path |
| E003 | SidecarInitError | init_sidecar.py | agent_name, sidecar_path |
| E004 | KnowledgeValidationError | validate.py | file_path, line_count |
| E005 | BmadIncompatibleError | provision.py | required_version, found_version |
| E006 | PartialProvisionError | provision.py | agent_name, failed_step |

### Message Format Requirements (FR24, NFR16)

Each error message MUST include:
1. **Error code** - E + 3 digits at start
2. **Human-readable description** - What went wrong
3. **Context** - Relevant data (names, paths, versions)
4. **Actionable suggestion** - Hint:, Try:, or Solution:

**Example Format:**
```
E001: Agent 'invalid-name' not found in library.
Available agents: phuong-trang, go-dev, python-dev
Hint: Check spelling or run with --list to see all agents.
```

### Project Structure Notes

**Target Path:** `.claude/skills/bmad-skills/scripts/_errors.py`

**Will Be Imported By:**
- `scripts/_config.py` - May raise custom errors
- `scripts/_output.py` - Formats error output
- `scripts/validate.py` - Raises E004
- `scripts/register.py` - Raises E002
- `scripts/init_sidecar.py` - Raises E003
- `scripts/provision.py` - Raises E001, E005, E006; catches all

**Directory Structure (create if needed):**
```
.claude/skills/bmad-skills/
├── scripts/
│   ├── __init__.py      # Create empty for now
│   └── _errors.py       # THIS STORY
└── tests/
    └── test_errors.py   # THIS STORY
```

### Testing Requirements

**Test File:** `tests/test_errors.py`

**Test Naming Pattern:**
```
test_<exception>_<scenario>_<expected>
```

**Required Test Cases:**
1. `test_bmadskillserror_is_base_exception_catchable`
2. `test_agentnotfounderror_str_contains_all_parts`
3. `test_agentnotfounderror_code_is_e001`
4. `test_manifestconflicterror_shows_force_option`
5. `test_all_exceptions_inherit_from_base`
6. `test_error_codes_are_unique`
7. `test_all_messages_include_hint`

**Assertion Pattern (specific over general):**
```python
# Correct - specific assertions
assert error.code == 'E001'
assert 'go-dev' in str(error)
assert 'Hint:' in str(error)

# Wrong - too vague
assert isinstance(error, Exception)
```

### References

- [Source: docs/architecture.md#Error-Exception-Hierarchy] - Exception class definitions
- [Source: docs/architecture.md#Error-Message-Format] - Message format requirements
- [Source: docs/project_context.md#Exception-Hierarchy-Pattern] - Implementation pattern
- [Source: docs/project_context.md#Error-Code-Reference] - Error taxonomy
- [Source: docs/prd.md#FR24] - Clear error messages with resolution steps
- [Source: docs/epics.md#Story-1.1] - Story requirements

## Senior Developer Review (AI)

**Review Date:** 2025-12-09
**Review Outcome:** Approved (with fixes applied)
**Reviewer:** Claude Opus 4.5

### Findings Summary

| Severity | Count | Status |
|----------|-------|--------|
| High | 0 | - |
| Medium | 4 | Fixed |
| Low | 4 | Deferred |

### Action Items

- [x] [Med] M1: Add `__all__` exports to scripts/__init__.py
- [x] [Med] M2: Remove sys.path manipulation from test imports
- [x] [Med] M3: Add Hint to BmadSkillsError base class __str__
- [x] [Med] M4: N/A - Story File List path documented correctly
- [ ] [Low] L1: Add py.typed marker for type checking (future story)
- [ ] [Low] L2: Add __version__ to _errors.py (future story)
- [ ] [Low] L3: Standardize docstring format (future story)
- [ ] [Low] L4: Add encoding header to test file (optional)

### Review Notes

All acceptance criteria verified implemented. Code quality is good with proper Python 3.8 compatibility. 42 tests pass after fixes applied. Implementation follows architecture patterns correctly.

## Dev Agent Record

### Context Reference

<!-- Story context ready - comprehensive developer guide created -->

### Agent Model Used

Claude Opus 4.5 (claude-opus-4-5-20251101)

### Debug Log References

- All 41 unit tests passed on first run
- No regressions introduced
- Python 3.8+ compatibility verified (using List[str], Optional[Path], etc.)
- Code review: 42 tests pass after fixes

### Completion Notes List

- Story drafted with all technical details from architecture and project_context
- Python 3.8 compatibility rules extracted and documented
- All 6 exception types specified with context fields
- Test requirements defined with specific test cases
- No external dependencies required (stdlib only)
- Implementation completed 2025-12-09:
  - Created exception hierarchy with E000-E006 error codes
  - Each exception stores contextual data as instance attributes
  - All messages include code, description, context, and Hint
  - Comprehensive test suite with 42 test cases covering all requirements
  - All acceptance criteria verified through automated tests
- Code review completed 2025-12-09:
  - 4 medium issues fixed (exports, imports, base hint, docs)
  - 4 low issues deferred to future stories
  - All tests passing after fixes

### File List

Files created/modified:

- `.claude/skills/bmad-skills/scripts/__init__.py` - Package with exports (modified: added __all__)
- `.claude/skills/bmad-skills/scripts/_errors.py` - Exception hierarchy (modified: base class hint)
- `.claude/skills/bmad-skills/tests/__init__.py` - Test package marker
- `.claude/skills/bmad-skills/tests/test_errors.py` - Unit test suite (modified: 42 tests, cleaner imports)

## Change Log

- 2025-12-09: Story created with comprehensive developer guidance
- 2025-12-09: Implementation completed - all 8 tasks done, 41 tests passing
- 2025-12-09: Code review completed - 4 medium issues fixed, story approved
