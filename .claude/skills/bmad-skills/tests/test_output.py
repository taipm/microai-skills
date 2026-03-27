"""Tests for the _output module.

Tests cover:
- Colors class: NO_COLOR detection, TTY detection, color wrapping
- ProgressTree class: Tree output format, emoji indicators
- OutputLevel enum and verbosity functions
"""
from __future__ import annotations

import io
import os
import sys
import unittest
from unittest.mock import patch

from scripts import (
    Colors,
    ProgressTree,
    OutputLevel,
    set_level,
    get_level,
    print_error,
    print_info,
    print_debug,
)


class TestColorsEnabled(unittest.TestCase):
    """Test Colors.enabled() method."""

    def test_colors_enabled_returns_false_when_no_color_set(self) -> None:
        """NO_COLOR disables colors."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            self.assertFalse(Colors.enabled())

    def test_colors_enabled_returns_false_when_no_color_empty(self) -> None:
        """NO_COLOR with empty value still disables colors."""
        with patch.dict(os.environ, {'NO_COLOR': ''}):
            self.assertFalse(Colors.enabled())

    def test_colors_enabled_returns_false_when_not_tty(self) -> None:
        """Non-TTY disables colors."""
        # Clear NO_COLOR if set
        env = os.environ.copy()
        env.pop('NO_COLOR', None)
        with patch.dict(os.environ, env, clear=True):
            with patch.object(sys.stdout, 'isatty', return_value=False):
                self.assertFalse(Colors.enabled())

    def test_colors_enabled_returns_true_when_tty_and_no_no_color(self) -> None:
        """Colors enabled when TTY and NO_COLOR not set."""
        env = os.environ.copy()
        env.pop('NO_COLOR', None)
        with patch.dict(os.environ, env, clear=True):
            with patch.object(sys.stdout, 'isatty', return_value=True):
                self.assertTrue(Colors.enabled())


class TestColorsWrap(unittest.TestCase):
    """Test Colors.wrap() method."""

    def test_colors_wrap_adds_codes_when_enabled(self) -> None:
        """Color codes added when enabled."""
        env = os.environ.copy()
        env.pop('NO_COLOR', None)
        with patch.dict(os.environ, env, clear=True):
            with patch.object(sys.stdout, 'isatty', return_value=True):
                result = Colors.wrap("test", Colors.GREEN)
                self.assertEqual(result, f"{Colors.GREEN}test{Colors.RESET}")

    def test_colors_wrap_returns_plain_when_disabled(self) -> None:
        """No color codes when disabled."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            result = Colors.wrap("test", Colors.GREEN)
            self.assertEqual(result, "test")


class TestColorsHelpers(unittest.TestCase):
    """Test Colors helper methods (green, red, yellow, cyan, bold)."""

    def setUp(self) -> None:
        """Enable colors for helper tests."""
        self.env_patcher = patch.dict(os.environ, {}, clear=False)
        self.env_patcher.start()
        # Remove NO_COLOR if present
        os.environ.pop('NO_COLOR', None)
        self.tty_patcher = patch.object(sys.stdout, 'isatty', return_value=True)
        self.tty_patcher.start()

    def tearDown(self) -> None:
        """Restore environment."""
        self.tty_patcher.stop()
        self.env_patcher.stop()

    def test_colors_green_wraps_correctly(self) -> None:
        """Green wrapper works."""
        result = Colors.green("success")
        self.assertIn(Colors.GREEN, result)
        self.assertIn("success", result)
        self.assertIn(Colors.RESET, result)

    def test_colors_red_wraps_correctly(self) -> None:
        """Red wrapper works."""
        result = Colors.red("error")
        self.assertIn(Colors.RED, result)
        self.assertIn("error", result)
        self.assertIn(Colors.RESET, result)

    def test_colors_yellow_wraps_correctly(self) -> None:
        """Yellow wrapper works."""
        result = Colors.yellow("warning")
        self.assertIn(Colors.YELLOW, result)
        self.assertIn("warning", result)
        self.assertIn(Colors.RESET, result)

    def test_colors_cyan_wraps_correctly(self) -> None:
        """Cyan wrapper works."""
        result = Colors.cyan("info")
        self.assertIn(Colors.CYAN, result)
        self.assertIn("info", result)
        self.assertIn(Colors.RESET, result)

    def test_colors_bold_wraps_correctly(self) -> None:
        """Bold wrapper works."""
        result = Colors.bold("emphasis")
        self.assertIn(Colors.BOLD, result)
        self.assertIn("emphasis", result)
        self.assertIn(Colors.RESET, result)


class TestColorsConstants(unittest.TestCase):
    """Test Colors class constants."""

    def test_colors_has_green_constant(self) -> None:
        """GREEN constant defined."""
        self.assertEqual(Colors.GREEN, '\033[32m')

    def test_colors_has_red_constant(self) -> None:
        """RED constant defined."""
        self.assertEqual(Colors.RED, '\033[31m')

    def test_colors_has_yellow_constant(self) -> None:
        """YELLOW constant defined."""
        self.assertEqual(Colors.YELLOW, '\033[33m')

    def test_colors_has_cyan_constant(self) -> None:
        """CYAN constant defined."""
        self.assertEqual(Colors.CYAN, '\033[36m')

    def test_colors_has_bold_constant(self) -> None:
        """BOLD constant defined."""
        self.assertEqual(Colors.BOLD, '\033[1m')

    def test_colors_has_reset_constant(self) -> None:
        """RESET constant defined."""
        self.assertEqual(Colors.RESET, '\033[0m')


class TestProgressTreeInit(unittest.TestCase):
    """Test ProgressTree initialization."""

    def test_progresstree_init_prints_title(self) -> None:
        """Init prints title with emoji."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            ProgressTree("Testing operation")
        output = captured.getvalue()
        self.assertIn("🚀", output)
        self.assertIn("Testing operation", output)
        self.assertIn("...", output)

    def test_progresstree_stores_title(self) -> None:
        """Title is stored in instance."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            tree = ProgressTree("My Title")
        self.assertEqual(tree.title, "My Title")


class TestProgressTreeStep(unittest.TestCase):
    """Test ProgressTree step methods."""

    def setUp(self) -> None:
        """Create ProgressTree for testing."""
        self.captured = io.StringIO()
        with patch('sys.stdout', self.captured):
            self.tree = ProgressTree("Test")
        self.captured = io.StringIO()  # Reset for step tests

    def test_progresstree_step_uses_branch_char(self) -> None:
        """Step uses ├── prefix."""
        with patch('sys.stdout', self.captured):
            self.tree.step("Processing")
        output = self.captured.getvalue()
        self.assertIn("├──", output)
        self.assertIn("Processing", output)
        self.assertIn("⏳", output)

    def test_progresstree_step_last_uses_end_char(self) -> None:
        """Last step uses └── prefix."""
        with patch('sys.stdout', self.captured):
            self.tree.step("Final step", is_last=True)
        output = self.captured.getvalue()
        self.assertIn("└──", output)


class TestProgressTreeSuccess(unittest.TestCase):
    """Test ProgressTree success method."""

    def setUp(self) -> None:
        """Create ProgressTree for testing."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            self.tree = ProgressTree("Test")

    def test_progresstree_success_shows_checkmark(self) -> None:
        """Success shows ✅ emoji."""
        # Disable colors to simplify testing
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                self.tree.success("Completed task")
            output = captured.getvalue()
            self.assertIn("✅", output)
            self.assertIn("Completed task", output)

    def test_progresstree_success_uses_branch_by_default(self) -> None:
        """Success uses ├── by default."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                self.tree.success("Task done")
            output = captured.getvalue()
            self.assertIn("├──", output)

    def test_progresstree_success_uses_last_when_specified(self) -> None:
        """Success uses └── when is_last=True."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                self.tree.success("Final task", is_last=True)
            output = captured.getvalue()
            self.assertIn("└──", output)


class TestProgressTreeFailure(unittest.TestCase):
    """Test ProgressTree failure method."""

    def setUp(self) -> None:
        """Create ProgressTree for testing."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            self.tree = ProgressTree("Test")

    def test_progresstree_failure_shows_x(self) -> None:
        """Failure shows ❌ emoji."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                self.tree.failure("Failed task")
            output = captured.getvalue()
            self.assertIn("❌", output)
            self.assertIn("Failed task", output)


class TestProgressTreeWarning(unittest.TestCase):
    """Test ProgressTree warning method."""

    def setUp(self) -> None:
        """Create ProgressTree for testing."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            self.tree = ProgressTree("Test")

    def test_progresstree_warning_shows_warning_emoji(self) -> None:
        """Warning shows ⚠️ emoji."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                self.tree.warning("Potential issue")
            output = captured.getvalue()
            self.assertIn("⚠️", output)
            self.assertIn("Potential issue", output)


class TestProgressTreeComplete(unittest.TestCase):
    """Test ProgressTree complete method."""

    def setUp(self) -> None:
        """Create ProgressTree for testing."""
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            self.tree = ProgressTree("Test")

    def test_progresstree_complete_success_shows_checkmark(self) -> None:
        """Complete with success=True shows ✅."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                self.tree.complete(True, "All done!")
            output = captured.getvalue()
            self.assertIn("✅", output)
            self.assertIn("All done!", output)

    def test_progresstree_complete_failure_shows_x(self) -> None:
        """Complete with success=False shows ❌."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                self.tree.complete(False, "Operation failed")
            output = captured.getvalue()
            self.assertIn("❌", output)
            self.assertIn("Operation failed", output)


class TestProgressTreeConstants(unittest.TestCase):
    """Test ProgressTree class constants."""

    def test_progresstree_has_branch_constant(self) -> None:
        """BRANCH constant defined."""
        self.assertEqual(ProgressTree.BRANCH, '├──')

    def test_progresstree_has_last_constant(self) -> None:
        """LAST constant defined."""
        self.assertEqual(ProgressTree.LAST, '└──')

    def test_progresstree_has_pipe_constant(self) -> None:
        """PIPE constant defined."""
        self.assertEqual(ProgressTree.PIPE, '│')

    def test_progresstree_has_success_emoji(self) -> None:
        """SUCCESS emoji defined."""
        self.assertEqual(ProgressTree.SUCCESS, '✅')

    def test_progresstree_has_failure_emoji(self) -> None:
        """FAILURE emoji defined."""
        self.assertEqual(ProgressTree.FAILURE, '❌')

    def test_progresstree_has_pending_emoji(self) -> None:
        """PENDING emoji defined."""
        self.assertEqual(ProgressTree.PENDING, '⏳')

    def test_progresstree_has_warning_emoji(self) -> None:
        """WARNING emoji defined."""
        self.assertEqual(ProgressTree.WARNING, '⚠️')


class TestOutputLevel(unittest.TestCase):
    """Test OutputLevel enum."""

    def test_outputlevel_quiet_value(self) -> None:
        """QUIET has value 0."""
        self.assertEqual(OutputLevel.QUIET.value, 0)

    def test_outputlevel_normal_value(self) -> None:
        """NORMAL has value 1."""
        self.assertEqual(OutputLevel.NORMAL.value, 1)

    def test_outputlevel_verbose_value(self) -> None:
        """VERBOSE has value 2."""
        self.assertEqual(OutputLevel.VERBOSE.value, 2)

    def test_outputlevel_ordering(self) -> None:
        """Levels are correctly ordered."""
        self.assertLess(OutputLevel.QUIET.value, OutputLevel.NORMAL.value)
        self.assertLess(OutputLevel.NORMAL.value, OutputLevel.VERBOSE.value)


class TestSetGetLevel(unittest.TestCase):
    """Test set_level and get_level functions."""

    def tearDown(self) -> None:
        """Reset to default level after each test."""
        set_level(OutputLevel.NORMAL)

    def test_set_level_changes_global(self) -> None:
        """set_level changes output level."""
        set_level(OutputLevel.VERBOSE)
        self.assertEqual(get_level(), OutputLevel.VERBOSE)

    def test_set_level_to_quiet(self) -> None:
        """Can set level to QUIET."""
        set_level(OutputLevel.QUIET)
        self.assertEqual(get_level(), OutputLevel.QUIET)

    def test_get_level_returns_default_normal(self) -> None:
        """Default level is NORMAL."""
        set_level(OutputLevel.NORMAL)  # Reset to default
        self.assertEqual(get_level(), OutputLevel.NORMAL)


class TestPrintError(unittest.TestCase):
    """Test print_error function."""

    def tearDown(self) -> None:
        """Reset to default level after each test."""
        set_level(OutputLevel.NORMAL)

    def test_print_error_always_shown(self) -> None:
        """Errors shown in all levels."""
        for level in OutputLevel:
            set_level(level)
            with patch.dict(os.environ, {'NO_COLOR': '1'}):
                captured = io.StringIO()
                with patch('sys.stderr', captured):
                    print_error("test error")
                output = captured.getvalue()
                self.assertIn("Error:", output, f"Error not shown at level {level}")
                self.assertIn("test error", output)

    def test_print_error_writes_to_stderr(self) -> None:
        """Error messages go to stderr."""
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            stderr_captured = io.StringIO()
            stdout_captured = io.StringIO()
            with patch('sys.stderr', stderr_captured):
                with patch('sys.stdout', stdout_captured):
                    print_error("stderr test")
            self.assertIn("stderr test", stderr_captured.getvalue())
            self.assertEqual(stdout_captured.getvalue(), "")


class TestPrintInfo(unittest.TestCase):
    """Test print_info function."""

    def tearDown(self) -> None:
        """Reset to default level after each test."""
        set_level(OutputLevel.NORMAL)

    def test_print_info_shown_in_normal(self) -> None:
        """Info shown in normal mode."""
        set_level(OutputLevel.NORMAL)
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            print_info("info message")
        self.assertIn("info message", captured.getvalue())

    def test_print_info_shown_in_verbose(self) -> None:
        """Info shown in verbose mode."""
        set_level(OutputLevel.VERBOSE)
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            print_info("verbose info")
        self.assertIn("verbose info", captured.getvalue())

    def test_print_info_hidden_in_quiet(self) -> None:
        """Info hidden in quiet mode."""
        set_level(OutputLevel.QUIET)
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            print_info("should not appear")
        self.assertEqual(captured.getvalue(), "")


class TestPrintDebug(unittest.TestCase):
    """Test print_debug function."""

    def tearDown(self) -> None:
        """Reset to default level after each test."""
        set_level(OutputLevel.NORMAL)

    def test_print_debug_only_in_verbose(self) -> None:
        """Debug only in verbose mode."""
        set_level(OutputLevel.VERBOSE)
        with patch.dict(os.environ, {'NO_COLOR': '1'}):
            captured = io.StringIO()
            with patch('sys.stdout', captured):
                print_debug("debug info")
            self.assertIn("[DEBUG]", captured.getvalue())
            self.assertIn("debug info", captured.getvalue())

    def test_print_debug_hidden_in_normal(self) -> None:
        """Debug hidden in normal mode."""
        set_level(OutputLevel.NORMAL)
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            print_debug("should not appear")
        self.assertEqual(captured.getvalue(), "")

    def test_print_debug_hidden_in_quiet(self) -> None:
        """Debug hidden in quiet mode."""
        set_level(OutputLevel.QUIET)
        captured = io.StringIO()
        with patch('sys.stdout', captured):
            print_debug("should not appear")
        self.assertEqual(captured.getvalue(), "")


class TestModuleExports(unittest.TestCase):
    """Test module exports."""

    def test_colors_exported_from_scripts(self) -> None:
        """Colors is exported from scripts package."""
        from scripts import Colors as ExportedColors
        self.assertIs(ExportedColors, Colors)

    def test_progresstree_exported_from_scripts(self) -> None:
        """ProgressTree is exported from scripts package."""
        from scripts import ProgressTree as ExportedProgressTree
        self.assertIs(ExportedProgressTree, ProgressTree)

    def test_outputlevel_exported_from_scripts(self) -> None:
        """OutputLevel is exported from scripts package."""
        from scripts import OutputLevel as ExportedOutputLevel
        self.assertIs(ExportedOutputLevel, OutputLevel)

    def test_set_level_exported_from_scripts(self) -> None:
        """set_level is exported from scripts package."""
        from scripts import set_level as exported_set_level
        self.assertIs(exported_set_level, set_level)

    def test_get_level_exported_from_scripts(self) -> None:
        """get_level is exported from scripts package."""
        from scripts import get_level as exported_get_level
        self.assertIs(exported_get_level, get_level)

    def test_print_functions_exported(self) -> None:
        """print_error, print_info, print_debug are exported."""
        from scripts import print_error as pe
        from scripts import print_info as pi
        from scripts import print_debug as pd
        self.assertIs(pe, print_error)
        self.assertIs(pi, print_info)
        self.assertIs(pd, print_debug)


if __name__ == '__main__':
    unittest.main()
