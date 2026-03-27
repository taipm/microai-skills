"""CLI output formatting module for bmad-skills.

This module provides shared output formatting utilities for consistent
progress indicators, color output, and verbosity control across all scripts.

Features:
- Colors class: ANSI 16 colors with NO_COLOR and TTY detection
- ProgressTree class: Tree-style progress output with emoji indicators
- OutputLevel enum: Verbosity control (quiet, normal, verbose)
"""
from __future__ import annotations

import os
import sys
from enum import Enum
from typing import Optional


class Colors:
    """ANSI color codes for terminal output.

    Uses ANSI 16 colors for maximum cross-platform compatibility.
    Respects NO_COLOR environment variable and TTY detection.

    Example:
        >>> Colors.green("Success!")
        '\x1b[32mSuccess!\x1b[0m'  # if colors enabled
        'Success!'                  # if colors disabled
    """

    # Color codes (ANSI 16)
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

        Returns:
            True if colors should be displayed, False otherwise.
        """
        if os.environ.get('NO_COLOR') is not None:
            return False
        return sys.stdout.isatty()

    @classmethod
    def wrap(cls, text: str, color: str) -> str:
        """Wrap text in color codes if colors are enabled.

        Args:
            text: The text to colorize.
            color: The ANSI color code to use.

        Returns:
            Colorized text if enabled, plain text otherwise.
        """
        if cls.enabled():
            return f"{color}{text}{cls.RESET}"
        return text

    @classmethod
    def green(cls, text: str) -> str:
        """Wrap text in green color."""
        return cls.wrap(text, cls.GREEN)

    @classmethod
    def red(cls, text: str) -> str:
        """Wrap text in red color."""
        return cls.wrap(text, cls.RED)

    @classmethod
    def yellow(cls, text: str) -> str:
        """Wrap text in yellow color."""
        return cls.wrap(text, cls.YELLOW)

    @classmethod
    def cyan(cls, text: str) -> str:
        """Wrap text in cyan color."""
        return cls.wrap(text, cls.CYAN)

    @classmethod
    def bold(cls, text: str) -> str:
        """Wrap text in bold."""
        return cls.wrap(text, cls.BOLD)


class ProgressTree:
    """Tree-style progress output for multi-step operations.

    Provides visual feedback for operations with multiple steps,
    using tree characters and emoji to indicate status.

    Example output:
        🚀 Provisioning go-dev...
        ├── Validating agent package... ✅
        ├── Copying files... ✅
        ├── Registering in manifest... ✅
        └── Initializing sidecar... ✅
        ✅ Successfully provisioned go-dev!

    Example:
        >>> tree = ProgressTree("Provisioning agent")
        🚀 Provisioning agent...
        >>> tree.success("Validating")
        ├── Validating... ✅
        >>> tree.success("Copying files", is_last=True)
        └── Copying files... ✅
        >>> tree.complete(True, "Agent provisioned!")
        ✅ Agent provisioned!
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
        """Start a new progress tree with a title.

        Args:
            title: The title describing the overall operation.
        """
        self.title = title
        self._step_count = 0
        print(f"🚀 {title}...")

    def step(self, name: str, is_last: bool = False) -> None:
        """Print a step in progress (pending status).

        Args:
            name: The name of the step.
            is_last: Whether this is the last step in the tree.
        """
        prefix = self.LAST if is_last else self.BRANCH
        print(f"{prefix} {name}... {self.PENDING}")
        self._step_count += 1

    def success(self, msg: str, is_last: bool = False) -> None:
        """Print a successful step.

        Args:
            msg: The message describing the completed step.
            is_last: Whether this is the last step in the tree.
        """
        prefix = self.LAST if is_last else self.BRANCH
        text = Colors.green(f"{prefix} {msg}... {self.SUCCESS}")
        print(text)

    def failure(self, msg: str, is_last: bool = False) -> None:
        """Print a failed step.

        Args:
            msg: The message describing the failed step.
            is_last: Whether this is the last step in the tree.
        """
        prefix = self.LAST if is_last else self.BRANCH
        text = Colors.red(f"{prefix} {msg}... {self.FAILURE}")
        print(text)

    def warning(self, msg: str, is_last: bool = False) -> None:
        """Print a warning step.

        Args:
            msg: The message describing the warning.
            is_last: Whether this is the last step in the tree.
        """
        prefix = self.LAST if is_last else self.BRANCH
        text = Colors.yellow(f"{prefix} {msg}... {self.WARNING}")
        print(text)

    def complete(self, success: bool, summary: str) -> None:
        """Print completion message.

        Args:
            success: Whether the overall operation succeeded.
            summary: Summary message to display.
        """
        if success:
            emoji = self.SUCCESS
            text = Colors.green(f"{emoji} {summary}")
        else:
            emoji = self.FAILURE
            text = Colors.red(f"{emoji} {summary}")
        print(text)


class OutputLevel(Enum):
    """Output verbosity levels.

    Levels:
        QUIET: Only errors are shown
        NORMAL: Standard output (default)
        VERBOSE: Detailed debug information
    """

    QUIET = 0
    NORMAL = 1
    VERBOSE = 2


# Module-level state for output level
_current_level: OutputLevel = OutputLevel.NORMAL


def set_level(level: OutputLevel) -> None:
    """Set the global output level.

    Args:
        level: The verbosity level to set.
    """
    global _current_level
    _current_level = level


def get_level() -> OutputLevel:
    """Get the current output level.

    Returns:
        The current verbosity level.
    """
    return _current_level


def print_error(msg: str) -> None:
    """Print error message (always shown regardless of level).

    Args:
        msg: The error message to display.
    """
    print(Colors.red(f"Error: {msg}"), file=sys.stderr)


def print_info(msg: str) -> None:
    """Print info message (shown in normal and verbose modes).

    Args:
        msg: The info message to display.
    """
    if _current_level.value >= OutputLevel.NORMAL.value:
        print(msg)


def print_debug(msg: str) -> None:
    """Print debug message (shown only in verbose mode).

    Args:
        msg: The debug message to display.
    """
    if _current_level.value >= OutputLevel.VERBOSE.value:
        print(Colors.cyan(f"[DEBUG] {msg}"))


# Export public API
__all__ = [
    'Colors',
    'ProgressTree',
    'OutputLevel',
    'set_level',
    'get_level',
    'print_error',
    'print_info',
    'print_debug',
]
