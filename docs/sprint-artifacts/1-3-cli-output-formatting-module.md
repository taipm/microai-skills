# Story 1.3: CLI Output Formatting Module

Status: review

## Story

As a developer,
I want shared output formatting utilities,
So that all scripts have consistent progress indicators and color output.

## Acceptance Criteria

1. **Given** a script needs to display progress
   **When** it uses ProgressTree class
   **Then** output shows tree-style progress with emoji (✅ ❌)

2. **Given** color output is requested
   **When** Colors class is used
   **Then** colors use ANSI 16 for cross-platform compatibility
   **And** supported colors include Green (32m), Red (31m), Yellow (33m), Cyan (36m)

3. **Given** NO_COLOR environment variable is set
   **When** color output would be displayed
   **Then** colors are disabled (plain text output)

4. **Given** output is not a TTY (piped to file)
   **When** color output would be displayed
   **Then** colors are automatically disabled

5. **Given** a multi-step operation runs
   **When** each step completes
   **Then** tree-style progress is shown (├──, └──)
   **And** success/failure emoji indicates status (✅ ❌)

6. **Given** verbose mode is enabled
   **When** output is generated
   **Then** additional detail messages are shown

7. **Given** quiet mode is enabled
   **When** output is generated
   **Then** only errors are shown

## Tasks / Subtasks

- [x] Task 1: Create `scripts/_output.py` file (AC: 1, 2)
  - [x] 1.1: Add file header with `from __future__ import annotations`
  - [x] 1.2: Import required stdlib modules (os, sys)
  - [x] 1.3: Add module docstring explaining purpose

- [x] Task 2: Implement Colors class (AC: 2, 3, 4)
  - [x] 2.1: Define ANSI escape codes as class attributes
  - [x] 2.2: Implement `enabled()` classmethod checking NO_COLOR and TTY
  - [x] 2.3: Implement `wrap(text, color)` method that respects enabled state
  - [x] 2.4: Add color constants: GREEN, RED, YELLOW, CYAN, RESET, BOLD

- [x] Task 3: Implement ProgressTree class (AC: 1, 5)
  - [x] 3.1: Define tree characters (├──, └──, │)
  - [x] 3.2: Define status emoji (✅, ❌, ⏳, ⚠️)
  - [x] 3.3: Implement `__init__(title: str)` with header output
  - [x] 3.4: Implement `step(name: str, is_last: bool = False)` method
  - [x] 3.5: Implement `success(msg: str)` and `failure(msg: str)` methods
  - [x] 3.6: Implement `complete(success: bool, summary: str)` method

- [x] Task 4: Implement verbosity control (AC: 6, 7)
  - [x] 4.1: Create OutputLevel enum (QUIET, NORMAL, VERBOSE)
  - [x] 4.2: Implement `set_level(level: OutputLevel)` function
  - [x] 4.3: Implement `print_info(msg: str)` for normal+ output
  - [x] 4.4: Implement `print_debug(msg: str)` for verbose only
  - [x] 4.5: Implement `print_error(msg: str)` always shown

- [x] Task 5: Update `scripts/__init__.py` exports (AC: all)
  - [x] 5.1: Import Colors, ProgressTree, OutputLevel from `._output`
  - [x] 5.2: Add to `__all__` exports list

- [x] Task 6: Create unit tests `tests/test_output.py` (AC: 1-7)
  - [x] 6.1: Test Colors.enabled() with NO_COLOR set
  - [x] 6.2: Test Colors.wrap() with colors enabled/disabled
  - [x] 6.3: Test ProgressTree step output format
  - [x] 6.4: Test ProgressTree success/failure emoji
  - [x] 6.5: Test OutputLevel filtering
  - [x] 6.6: Test print_* functions respect level

## Dev Notes

### Architecture Compliance

**File Location:** `scripts/_output.py`
- Underscore prefix indicates internal module (AR7)
- Will be imported by all other scripts via `from ._output import Colors, ProgressTree`

**Python 3.8 Compatibility Rules (CRITICAL):**
- Use `from __future__ import annotations` at top
- Use `Optional[str]` not `str | None`
- NO walrus operator (`:=`)
- NO match/case statements

**Import Pattern (from project_context.md):**
```python
from __future__ import annotations

import os
import sys
from enum import Enum
from typing import Optional
```

### Technical Implementation Pattern

**Colors Class:**
```python
class Colors:
    """ANSI color codes for terminal output.

    Uses ANSI 16 colors for maximum cross-platform compatibility.
    Respects NO_COLOR environment variable and TTY detection.
    """
    # Color codes
    GREEN = '\033[32m'
    RED = '\033[31m'
    YELLOW = '\033[33m'
    CYAN = '\033[36m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

    @classmethod
    def enabled(cls) -> bool:
        """Check if color output should be enabled.

        Returns False if:
        - NO_COLOR environment variable is set (any value)
        - stdout is not a TTY (piped to file)
        """
        if os.environ.get('NO_COLOR'):
            return False
        return sys.stdout.isatty()

    @classmethod
    def wrap(cls, text: str, color: str) -> str:
        """Wrap text in color codes if colors are enabled."""
        if cls.enabled():
            return f"{color}{text}{cls.RESET}"
        return text

    @classmethod
    def green(cls, text: str) -> str:
        return cls.wrap(text, cls.GREEN)

    @classmethod
    def red(cls, text: str) -> str:
        return cls.wrap(text, cls.RED)

    @classmethod
    def yellow(cls, text: str) -> str:
        return cls.wrap(text, cls.YELLOW)

    @classmethod
    def cyan(cls, text: str) -> str:
        return cls.wrap(text, cls.CYAN)

    @classmethod
    def bold(cls, text: str) -> str:
        return cls.wrap(text, cls.BOLD)
```

**ProgressTree Class:**
```python
class ProgressTree:
    """Tree-style progress output for multi-step operations.

    Example output:
        🚀 Provisioning go-dev...
        ├── Validating agent package... ✅
        ├── Copying files... ✅
        ├── Registering in manifest... ✅
        └── Initializing sidecar... ✅
        ✅ Successfully provisioned go-dev!
    """
    # Tree characters
    BRANCH = '├──'
    LAST = '└──'
    PIPE = '│'

    # Status emoji
    SUCCESS = '✅'
    FAILURE = '❌'
    PENDING = '⏳'
    WARNING = '⚠️'

    def __init__(self, title: str) -> None:
        """Start a new progress tree with a title."""
        self.title = title
        self._step_count = 0
        print(f"🚀 {title}...")

    def step(self, name: str, is_last: bool = False) -> None:
        """Print a step in progress."""
        prefix = self.LAST if is_last else self.BRANCH
        print(f"{prefix} {name}... {self.PENDING}")
        self._step_count += 1

    def success(self, msg: str, is_last: bool = False) -> None:
        """Print a successful step."""
        prefix = self.LAST if is_last else self.BRANCH
        text = Colors.green(f"{prefix} {msg}... {self.SUCCESS}")
        print(text)

    def failure(self, msg: str, is_last: bool = False) -> None:
        """Print a failed step."""
        prefix = self.LAST if is_last else self.BRANCH
        text = Colors.red(f"{prefix} {msg}... {self.FAILURE}")
        print(text)

    def complete(self, success: bool, summary: str) -> None:
        """Print completion message."""
        if success:
            emoji = self.SUCCESS
            text = Colors.green(f"{emoji} {summary}")
        else:
            emoji = self.FAILURE
            text = Colors.red(f"{emoji} {summary}")
        print(text)
```

**OutputLevel Enum and Functions:**
```python
class OutputLevel(Enum):
    """Output verbosity levels."""
    QUIET = 0    # Only errors
    NORMAL = 1   # Standard output
    VERBOSE = 2  # Detailed debug

_current_level = OutputLevel.NORMAL

def set_level(level: OutputLevel) -> None:
    """Set the global output level."""
    global _current_level
    _current_level = level

def get_level() -> OutputLevel:
    """Get the current output level."""
    return _current_level

def print_error(msg: str) -> None:
    """Print error message (always shown)."""
    print(Colors.red(f"Error: {msg}"), file=sys.stderr)

def print_info(msg: str) -> None:
    """Print info message (normal and verbose only)."""
    if _current_level.value >= OutputLevel.NORMAL.value:
        print(msg)

def print_debug(msg: str) -> None:
    """Print debug message (verbose only)."""
    if _current_level.value >= OutputLevel.VERBOSE.value:
        print(Colors.cyan(f"[DEBUG] {msg}"))
```

### ANSI Color Reference

| Color | Code | Usage |
|-------|------|-------|
| Green | `\033[32m` | Success messages |
| Red | `\033[31m` | Error messages |
| Yellow | `\033[33m` | Warning messages |
| Cyan | `\033[36m` | Debug/info messages |
| Bold | `\033[1m` | Emphasis |
| Reset | `\033[0m` | End color |

### NO_COLOR Standard

The [NO_COLOR](https://no-color.org/) environment variable:
- If set (any value, including empty string), colors should be disabled
- This is a cross-platform standard for accessibility
- Check with `os.environ.get('NO_COLOR')` - truthy if set

### Testing Requirements

**Test File:** `tests/test_output.py`

**Test Naming Pattern:**
```
test_<class>_<scenario>_<expected>
```

**Required Test Cases:**

```python
# Colors tests
def test_colors_enabled_returns_false_when_no_color_set():
    """NO_COLOR disables colors."""

def test_colors_enabled_returns_false_when_not_tty():
    """Non-TTY disables colors."""

def test_colors_wrap_adds_codes_when_enabled():
    """Color codes added when enabled."""

def test_colors_wrap_returns_plain_when_disabled():
    """No color codes when disabled."""

def test_colors_green_wraps_correctly():
    """Green wrapper works."""

# ProgressTree tests
def test_progresstree_init_prints_title():
    """Init prints title with emoji."""

def test_progresstree_step_uses_branch_char():
    """Step uses ├── prefix."""

def test_progresstree_step_last_uses_end_char():
    """Last step uses └── prefix."""

def test_progresstree_success_shows_checkmark():
    """Success shows ✅ emoji."""

def test_progresstree_failure_shows_x():
    """Failure shows ❌ emoji."""

# OutputLevel tests
def test_set_level_changes_global():
    """set_level changes output level."""

def test_print_error_always_shown():
    """Errors shown in all levels."""

def test_print_info_hidden_in_quiet():
    """Info hidden in quiet mode."""

def test_print_debug_only_in_verbose():
    """Debug only in verbose mode."""
```

**Testing Stdout Capture:**
```python
import io
import sys

def test_with_captured_output():
    captured = io.StringIO()
    sys.stdout = captured
    try:
        # Code that prints
        print_info("test")
    finally:
        sys.stdout = sys.__stdout__
    assert "test" in captured.getvalue()
```

### Project Structure Impact

**Files to Create:**
- `.claude/skills/bmad-skills/scripts/_output.py` - Main module
- `.claude/skills/bmad-skills/tests/test_output.py` - Test suite

**Files to Modify:**
- `.claude/skills/bmad-skills/scripts/__init__.py` - Add exports

### Dependencies

**From Story 1.1 (COMPLETED):**
- Exception hierarchy pattern (for error formatting)

**From Story 1.2 (COMPLETED):**
- BmadContext (output may need paths for logging)

**Used By (Future Stories):**
- Story 2.4: Standalone Validation CLI - uses formatting
- Story 4.2: Single Agent Provisioning - uses ProgressTree
- Story 5.1: Progress Indicators - depends on this module
- Story 5.4: Verbose and Quiet Modes - uses OutputLevel

### Lessons from Previous Stories

1. **Always include Hint in error messages** - Applied
2. **Use package imports in tests** - No sys.path manipulation
3. **Add `__all__` to all modules** - Explicit exports
4. **Test count grows during review** - Plan for test expansion
5. **Consistent .resolve() for paths** - Applied to all methods

### References

- [Source: docs/architecture.md#CLI-Output-Format] - Output format specification
- [Source: docs/prd.md#FR23] - Progress indicators requirement
- [Source: docs/prd.md#FR26-27] - Verbose/quiet modes
- [Source: docs/project_context.md#Python-3.8-Compatibility-Rules] - Compatibility
- [Source: docs/epics.md#Story-1.3] - Story requirements
- [Source: https://no-color.org/] - NO_COLOR standard

## Dev Agent Record

### Context Reference

<!-- Story context ready - comprehensive developer guide created -->

### Agent Model Used

Claude Opus 4.5 (claude-opus-4-5-20251101)

### Debug Log References

- All 56 unit tests for _output.py passed on first run
- Full test suite (125 tests) passed with no regressions
- Python 3.8+ compatibility verified (using Enum, from __future__ import annotations)

### Completion Notes List

- Story drafted with all technical details from architecture and project_context
- Python 3.8 compatibility rules applied
- Colors class with NO_COLOR and TTY detection
- ProgressTree class with tree-style output
- OutputLevel enum for verbosity control
- Test requirements defined with specific test cases
- No external dependencies required (stdlib only)
- Dependencies on Stories 1.1, 1.2 documented
- Implementation completed 2025-12-09:
  - Created Colors class with ANSI 16 color codes
  - NO_COLOR environment variable detection (any value disables colors)
  - TTY detection via sys.stdout.isatty()
  - ProgressTree with tree characters and emoji status indicators
  - Added warning() method for warning steps
  - OutputLevel enum (QUIET=0, NORMAL=1, VERBOSE=2)
  - print_error() writes to stderr, always shown
  - print_info() shown in NORMAL and VERBOSE
  - print_debug() shown only in VERBOSE with [DEBUG] prefix
  - 56 new tests covering all acceptance criteria
  - All 125 tests pass (69 from Stories 1.1-1.2 + 56 new)

### File List

Files created/modified:

- `.claude/skills/bmad-skills/scripts/_output.py` - New module (created)
- `.claude/skills/bmad-skills/scripts/__init__.py` - Added exports (modified)
- `.claude/skills/bmad-skills/tests/test_output.py` - New test suite with 56 tests (created)

## Change Log

- 2025-12-09: Story created with comprehensive developer guidance
- 2025-12-09: Implementation completed - all 6 tasks done, 56 new tests, 125 total tests passing
