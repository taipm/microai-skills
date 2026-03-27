"""Unit tests for bmad-skills exception hierarchy.

Tests verify:
- Inheritance hierarchy allows unified error handling
- Error codes are unique and follow E + 3 digit format
- String output includes all required parts (code, description, context, hint)
- Each exception type stores correct context attributes
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

# Use package imports - works with pytest and unittest when run from package root
from scripts._errors import (
    BmadSkillsError,
    AgentNotFoundError,
    ManifestConflictError,
    SidecarInitError,
    KnowledgeValidationError,
    BmadIncompatibleError,
    PartialProvisionError,
)


class TestBmadSkillsErrorBase(unittest.TestCase):
    """Tests for the base BmadSkillsError class."""

    def test_bmadskillserror_is_exception_subclass(self):
        """Base error should inherit from Exception."""
        error = BmadSkillsError("test message")
        self.assertIsInstance(error, Exception)

    def test_bmadskillserror_has_code_e000(self):
        """Base error should have code E000."""
        self.assertEqual(BmadSkillsError.code, 'E000')

    def test_bmadskillserror_str_includes_code(self):
        """String representation should include error code."""
        error = BmadSkillsError("test message")
        self.assertIn('E000', str(error))

    def test_bmadskillserror_str_includes_message(self):
        """String representation should include message."""
        error = BmadSkillsError("custom message")
        self.assertIn('custom message', str(error))

    def test_bmadskillserror_is_catchable(self):
        """Should be catchable in try/except block."""
        with self.assertRaises(BmadSkillsError):
            raise BmadSkillsError("test")

    def test_bmadskillserror_str_includes_hint(self):
        """Base error string should include Hint for consistency."""
        error = BmadSkillsError("test message")
        self.assertIn('Hint:', str(error))


class TestAgentNotFoundError(unittest.TestCase):
    """Tests for E001 AgentNotFoundError."""

    def test_agentnotfounderror_code_is_e001(self):
        """E001 should have correct error code."""
        self.assertEqual(AgentNotFoundError.code, 'E001')

    def test_agentnotfounderror_inherits_from_base(self):
        """E001 should inherit from BmadSkillsError."""
        error = AgentNotFoundError('invalid', ['go-dev', 'python-dev'])
        self.assertIsInstance(error, BmadSkillsError)

    def test_agentnotfounderror_stores_agent_name(self):
        """E001 should store the requested agent name."""
        error = AgentNotFoundError('invalid-agent', ['go-dev'])
        self.assertEqual(error.agent_name, 'invalid-agent')

    def test_agentnotfounderror_stores_available_list(self):
        """E001 should store the list of available agents."""
        available = ['go-dev', 'python-dev', 'phuong-trang']
        error = AgentNotFoundError('invalid', available)
        self.assertEqual(error.available, available)

    def test_agentnotfounderror_str_contains_all_parts(self):
        """E001 string should include agent name, available list, and hint."""
        error = AgentNotFoundError('invalid-agent', ['go-dev', 'python-dev'])
        error_str = str(error)
        self.assertIn('E001', error_str)
        self.assertIn('invalid-agent', error_str)
        self.assertIn('go-dev', error_str)
        self.assertIn('python-dev', error_str)
        self.assertIn('Hint:', error_str)
        self.assertIn('--list', error_str)

    def test_agentnotfounderror_empty_available(self):
        """E001 should handle empty available list."""
        error = AgentNotFoundError('invalid', [])
        error_str = str(error)
        self.assertIn('(none)', error_str)


class TestManifestConflictError(unittest.TestCase):
    """Tests for E002 ManifestConflictError."""

    def test_manifestconflicterror_code_is_e002(self):
        """E002 should have correct error code."""
        self.assertEqual(ManifestConflictError.code, 'E002')

    def test_manifestconflicterror_inherits_from_base(self):
        """E002 should inherit from BmadSkillsError."""
        error = ManifestConflictError('go-dev')
        self.assertIsInstance(error, BmadSkillsError)

    def test_manifestconflicterror_stores_agent_name(self):
        """E002 should store the conflicting agent name."""
        error = ManifestConflictError('go-dev')
        self.assertEqual(error.agent_name, 'go-dev')

    def test_manifestconflicterror_stores_existing_path(self):
        """E002 should store the existing agent path."""
        path = Path('.bmad/custom/agents/go-dev')
        error = ManifestConflictError('go-dev', path)
        self.assertEqual(error.existing_path, path)

    def test_manifestconflicterror_shows_force_option(self):
        """E002 string should mention --force option."""
        error = ManifestConflictError('go-dev')
        error_str = str(error)
        self.assertIn('E002', error_str)
        self.assertIn('--force', error_str)
        self.assertIn('go-dev', error_str)
        self.assertIn('Hint:', error_str)

    def test_manifestconflicterror_shows_location(self):
        """E002 string should show existing agent location."""
        path = Path('.bmad/custom/agents/go-dev')
        error = ManifestConflictError('go-dev', path)
        self.assertIn(str(path), str(error))


class TestSidecarInitError(unittest.TestCase):
    """Tests for E003 SidecarInitError."""

    def test_sidecariniteerror_code_is_e003(self):
        """E003 should have correct error code."""
        self.assertEqual(SidecarInitError.code, 'E003')

    def test_sidecariniteerror_inherits_from_base(self):
        """E003 should inherit from BmadSkillsError."""
        error = SidecarInitError('go-dev')
        self.assertIsInstance(error, BmadSkillsError)

    def test_sidecariniteerror_stores_agent_name(self):
        """E003 should store the agent name."""
        error = SidecarInitError('go-dev')
        self.assertEqual(error.agent_name, 'go-dev')

    def test_sidecariniteerror_stores_sidecar_path(self):
        """E003 should store the sidecar path."""
        path = Path('.bmad/agent-sidecar/go-dev')
        error = SidecarInitError('go-dev', path)
        self.assertEqual(error.sidecar_path, path)

    def test_sidecariniteerror_str_suggests_permissions(self):
        """E003 string should suggest checking permissions."""
        error = SidecarInitError('go-dev')
        error_str = str(error)
        self.assertIn('E003', error_str)
        self.assertIn('go-dev', error_str)
        self.assertIn('Hint:', error_str)
        self.assertIn('permissions', error_str.lower())


class TestKnowledgeValidationError(unittest.TestCase):
    """Tests for E004 KnowledgeValidationError."""

    def test_knowledgevalidationerror_code_is_e004(self):
        """E004 should have correct error code."""
        self.assertEqual(KnowledgeValidationError.code, 'E004')

    def test_knowledgevalidationerror_inherits_from_base(self):
        """E004 should inherit from BmadSkillsError."""
        error = KnowledgeValidationError(Path('knowledge/large.md'), 600)
        self.assertIsInstance(error, BmadSkillsError)

    def test_knowledgevalidationerror_stores_file_path(self):
        """E004 should store the file path."""
        path = Path('knowledge/large.md')
        error = KnowledgeValidationError(path, 600)
        self.assertEqual(error.file_path, path)

    def test_knowledgevalidationerror_stores_line_count(self):
        """E004 should store the line count."""
        error = KnowledgeValidationError(Path('file.md'), 600)
        self.assertEqual(error.line_count, 600)

    def test_knowledgevalidationerror_str_suggests_splitting(self):
        """E004 string should suggest splitting the file."""
        error = KnowledgeValidationError(Path('large.md'), 600, 500)
        error_str = str(error)
        self.assertIn('E004', error_str)
        self.assertIn('600', error_str)
        self.assertIn('500', error_str)
        self.assertIn('Hint:', error_str)
        self.assertIn('split', error_str.lower())


class TestBmadIncompatibleError(unittest.TestCase):
    """Tests for E005 BmadIncompatibleError."""

    def test_bmadincompatibleerror_code_is_e005(self):
        """E005 should have correct error code."""
        self.assertEqual(BmadIncompatibleError.code, 'E005')

    def test_bmadincompatibleerror_inherits_from_base(self):
        """E005 should inherit from BmadSkillsError."""
        error = BmadIncompatibleError('6.1.0', '5.0.0')
        self.assertIsInstance(error, BmadSkillsError)

    def test_bmadincompatibleerror_stores_versions(self):
        """E005 should store required and found versions."""
        error = BmadIncompatibleError('6.1.0', '5.0.0')
        self.assertEqual(error.required_version, '6.1.0')
        self.assertEqual(error.found_version, '5.0.0')

    def test_bmadincompatibleerror_str_suggests_upgrade(self):
        """E005 string should suggest upgrading BMAD."""
        error = BmadIncompatibleError('6.1.0', '5.0.0')
        error_str = str(error)
        self.assertIn('E005', error_str)
        self.assertIn('6.1.0', error_str)
        self.assertIn('5.0.0', error_str)
        self.assertIn('Hint:', error_str)
        self.assertIn('upgrade', error_str.lower())


class TestPartialProvisionError(unittest.TestCase):
    """Tests for E006 PartialProvisionError."""

    def test_partialprovisionerror_code_is_e006(self):
        """E006 should have correct error code."""
        self.assertEqual(PartialProvisionError.code, 'E006')

    def test_partialprovisionerror_inherits_from_base(self):
        """E006 should inherit from BmadSkillsError."""
        error = PartialProvisionError('go-dev', 'register')
        self.assertIsInstance(error, BmadSkillsError)

    def test_partialprovisionerror_stores_agent_and_step(self):
        """E006 should store agent name and failed step."""
        error = PartialProvisionError('go-dev', 'register')
        self.assertEqual(error.agent_name, 'go-dev')
        self.assertEqual(error.failed_step, 'register')

    def test_partialprovisionerror_str_indicates_rollback(self):
        """E006 string should indicate rollback occurred."""
        error = PartialProvisionError('go-dev', 'register', rolled_back=True)
        error_str = str(error)
        self.assertIn('E006', error_str)
        self.assertIn('go-dev', error_str)
        self.assertIn('register', error_str)
        self.assertIn('Hint:', error_str)
        self.assertIn('rollback', error_str.lower())

    def test_partialprovisionerror_failed_rollback(self):
        """E006 should indicate when rollback failed."""
        error = PartialProvisionError('go-dev', 'register', rolled_back=False)
        error_str = str(error)
        self.assertIn('FAILED', error_str)
        self.assertIn('manual cleanup', error_str.lower())


class TestInheritanceHierarchy(unittest.TestCase):
    """Tests for the overall exception inheritance hierarchy."""

    def test_all_exceptions_inherit_from_base(self):
        """All custom exceptions should inherit from BmadSkillsError."""
        exceptions = [
            AgentNotFoundError('test', []),
            ManifestConflictError('test'),
            SidecarInitError('test'),
            KnowledgeValidationError(Path('test'), 100),
            BmadIncompatibleError('1.0', '0.5'),
            PartialProvisionError('test', 'step'),
        ]
        for exc in exceptions:
            self.assertIsInstance(exc, BmadSkillsError)
            self.assertIsInstance(exc, Exception)

    def test_all_exceptions_catchable_by_base(self):
        """All custom exceptions should be catchable by BmadSkillsError."""
        exceptions = [
            lambda: AgentNotFoundError('test', []),
            lambda: ManifestConflictError('test'),
            lambda: SidecarInitError('test'),
            lambda: KnowledgeValidationError(Path('test'), 100),
            lambda: BmadIncompatibleError('1.0', '0.5'),
            lambda: PartialProvisionError('test', 'step'),
        ]
        for exc_factory in exceptions:
            with self.assertRaises(BmadSkillsError):
                raise exc_factory()


class TestErrorCodeUniqueness(unittest.TestCase):
    """Tests for error code format and uniqueness."""

    def test_error_codes_are_unique(self):
        """Each exception should have a unique error code."""
        codes = [
            BmadSkillsError.code,
            AgentNotFoundError.code,
            ManifestConflictError.code,
            SidecarInitError.code,
            KnowledgeValidationError.code,
            BmadIncompatibleError.code,
            PartialProvisionError.code,
        ]
        self.assertEqual(len(codes), len(set(codes)), "Error codes must be unique")

    def test_error_codes_follow_format(self):
        """Error codes should follow E + 3 digit format."""
        error_classes = [
            BmadSkillsError,
            AgentNotFoundError,
            ManifestConflictError,
            SidecarInitError,
            KnowledgeValidationError,
            BmadIncompatibleError,
            PartialProvisionError,
        ]
        pattern = re.compile(r'^E\d{3}$')
        for cls in error_classes:
            self.assertIsNotNone(
                pattern.match(cls.code),
                f"{cls.__name__}.code '{cls.code}' does not match E + 3 digit format"
            )


class TestAllMessagesIncludeHint(unittest.TestCase):
    """Tests that all error messages include actionable hints."""

    def test_all_messages_include_hint(self):
        """All error message strings should include Hint."""
        exceptions = [
            AgentNotFoundError('test', ['a', 'b']),
            ManifestConflictError('test', Path('path')),
            SidecarInitError('test', Path('path')),
            KnowledgeValidationError(Path('test'), 600),
            BmadIncompatibleError('1.0', '0.5'),
            PartialProvisionError('test', 'step'),
        ]
        for exc in exceptions:
            self.assertIn(
                'Hint:',
                str(exc),
                f"{exc.__class__.__name__} message should include 'Hint:'"
            )


if __name__ == '__main__':
    unittest.main()
