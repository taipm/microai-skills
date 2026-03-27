"""Unit tests for scripts/_config.py - BmadContext and path discovery.

Tests cover:
- BmadContext dataclass structure and immutability
- discover() method success paths from various starting locations
- Error handling when SKILL.md or .bmad/ not found
- Path derivation and absolute path resolution
"""
from __future__ import annotations

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts._config import BmadContext
from scripts._errors import BmadNotFoundError, SkillNotFoundError


class TestBmadContextDataclass(unittest.TestCase):
    """Tests for BmadContext dataclass structure and behavior."""

    def test_bmadcontext_has_required_attributes(self) -> None:
        """BmadContext has all required path attributes."""
        # Create a context manually to test attribute existence
        ctx = BmadContext(
            skill_root=Path('/test/skill'),
            bmad_root=Path('/test/.bmad'),
            agents_dir=Path('/test/.bmad/custom/agents'),
            manifest_path=Path('/test/.bmad/_cfg/agent-manifest.csv'),
            sidecar_dir=Path('/test/.bmad/agent-sidecar'),
        )

        self.assertIsInstance(ctx.skill_root, Path)
        self.assertIsInstance(ctx.bmad_root, Path)
        self.assertIsInstance(ctx.agents_dir, Path)
        self.assertIsInstance(ctx.manifest_path, Path)
        self.assertIsInstance(ctx.sidecar_dir, Path)

    def test_bmadcontext_is_frozen(self) -> None:
        """BmadContext is immutable (frozen=True)."""
        ctx = BmadContext(
            skill_root=Path('/test/skill'),
            bmad_root=Path('/test/.bmad'),
            agents_dir=Path('/test/.bmad/custom/agents'),
            manifest_path=Path('/test/.bmad/_cfg/agent-manifest.csv'),
            sidecar_dir=Path('/test/.bmad/agent-sidecar'),
        )

        with self.assertRaises(AttributeError):
            ctx.skill_root = Path('/other')  # type: ignore

    def test_bmadcontext_equality(self) -> None:
        """Two BmadContext with same paths are equal."""
        ctx1 = BmadContext(
            skill_root=Path('/test/skill'),
            bmad_root=Path('/test/.bmad'),
            agents_dir=Path('/test/.bmad/custom/agents'),
            manifest_path=Path('/test/.bmad/_cfg/agent-manifest.csv'),
            sidecar_dir=Path('/test/.bmad/agent-sidecar'),
        )
        ctx2 = BmadContext(
            skill_root=Path('/test/skill'),
            bmad_root=Path('/test/.bmad'),
            agents_dir=Path('/test/.bmad/custom/agents'),
            manifest_path=Path('/test/.bmad/_cfg/agent-manifest.csv'),
            sidecar_dir=Path('/test/.bmad/agent-sidecar'),
        )

        self.assertEqual(ctx1, ctx2)

    def test_bmadcontext_inequality(self) -> None:
        """Two BmadContext with different paths are not equal."""
        ctx1 = BmadContext(
            skill_root=Path('/test/skill'),
            bmad_root=Path('/test/.bmad'),
            agents_dir=Path('/test/.bmad/custom/agents'),
            manifest_path=Path('/test/.bmad/_cfg/agent-manifest.csv'),
            sidecar_dir=Path('/test/.bmad/agent-sidecar'),
        )
        ctx2 = BmadContext(
            skill_root=Path('/other/skill'),
            bmad_root=Path('/other/.bmad'),
            agents_dir=Path('/other/.bmad/custom/agents'),
            manifest_path=Path('/other/.bmad/_cfg/agent-manifest.csv'),
            sidecar_dir=Path('/other/.bmad/agent-sidecar'),
        )

        self.assertNotEqual(ctx1, ctx2)


class TestBmadContextDiscoverySuccess(unittest.TestCase):
    """Tests for successful BmadContext.discover() scenarios."""

    def setUp(self) -> None:
        """Create a temporary project structure for testing."""
        self.temp_dir = TemporaryDirectory()
        self.project_root = Path(self.temp_dir.name)

        # Create .bmad structure
        self.bmad_root = self.project_root / '.bmad'
        (self.bmad_root / '_cfg').mkdir(parents=True)
        (self.bmad_root / 'custom' / 'agents').mkdir(parents=True)
        (self.bmad_root / 'agent-sidecar').mkdir(parents=True)
        (self.bmad_root / '_cfg' / 'agent-manifest.csv').touch()

        # Create skill structure
        self.skill_root = self.project_root / '.claude' / 'skills' / 'test-skill'
        (self.skill_root / 'scripts').mkdir(parents=True)
        (self.skill_root / 'SKILL.md').touch()

    def tearDown(self) -> None:
        """Clean up temporary directory."""
        self.temp_dir.cleanup()

    def test_bmadcontext_discover_from_skill_root_succeeds(self) -> None:
        """Discovery works when starting from skill root."""
        ctx = BmadContext.discover(start_path=self.skill_root)

        self.assertEqual(ctx.skill_root, self.skill_root.resolve())
        self.assertEqual(ctx.bmad_root, self.bmad_root.resolve())

    def test_bmadcontext_discover_from_subdirectory_succeeds(self) -> None:
        """Discovery works when starting from scripts/ subdirectory."""
        scripts_dir = self.skill_root / 'scripts'

        ctx = BmadContext.discover(start_path=scripts_dir)

        self.assertEqual(ctx.skill_root, self.skill_root.resolve())
        self.assertEqual(ctx.bmad_root, self.bmad_root.resolve())

    def test_bmadcontext_discover_custom_start_path_works(self) -> None:
        """Custom start_path parameter is respected."""
        # Create another nested directory
        deep_dir = self.skill_root / 'scripts' / 'subdir' / 'deeper'
        deep_dir.mkdir(parents=True)

        ctx = BmadContext.discover(start_path=deep_dir)

        self.assertEqual(ctx.skill_root, self.skill_root.resolve())

    def test_bmadcontext_paths_are_absolute(self) -> None:
        """All returned paths are absolute Path objects."""
        ctx = BmadContext.discover(start_path=self.skill_root)

        self.assertTrue(ctx.skill_root.is_absolute())
        self.assertTrue(ctx.bmad_root.is_absolute())
        self.assertTrue(ctx.agents_dir.is_absolute())
        self.assertTrue(ctx.manifest_path.is_absolute())
        self.assertTrue(ctx.sidecar_dir.is_absolute())

    def test_bmadcontext_derived_paths_correct(self) -> None:
        """agents_dir, manifest_path, sidecar_dir are correctly derived."""
        ctx = BmadContext.discover(start_path=self.skill_root)

        expected_agents = (self.bmad_root / 'custom' / 'agents').resolve()
        expected_manifest = (self.bmad_root / '_cfg' / 'agent-manifest.csv').resolve()
        expected_sidecar = (self.bmad_root / 'agent-sidecar').resolve()

        self.assertEqual(ctx.agents_dir, expected_agents)
        self.assertEqual(ctx.manifest_path, expected_manifest)
        self.assertEqual(ctx.sidecar_dir, expected_sidecar)

    def test_bmadcontext_discover_with_none_start_path_uses_cwd(self) -> None:
        """Discovery with start_path=None uses current working directory."""
        import os
        original_cwd = os.getcwd()
        try:
            # Change to skill root directory
            os.chdir(str(self.skill_root))

            # Discover should work using cwd
            ctx = BmadContext.discover(start_path=None)

            self.assertEqual(ctx.skill_root, self.skill_root.resolve())
            self.assertEqual(ctx.bmad_root, self.bmad_root.resolve())
        finally:
            # Always restore original cwd
            os.chdir(original_cwd)


class TestBmadContextDiscoveryErrors(unittest.TestCase):
    """Tests for BmadContext.discover() error handling."""

    def test_bmadcontext_discover_no_skillmd_raises_e007(self) -> None:
        """SkillNotFoundError raised when SKILL.md not found."""
        with TemporaryDirectory() as temp_dir:
            empty_dir = Path(temp_dir) / 'empty'
            empty_dir.mkdir()

            with self.assertRaises(SkillNotFoundError) as cm:
                BmadContext.discover(start_path=empty_dir)

            self.assertEqual(cm.exception.code, 'E007')

    def test_bmadcontext_discover_no_bmad_raises_e008(self) -> None:
        """BmadNotFoundError raised when .bmad/ not found."""
        with TemporaryDirectory() as temp_dir:
            # Create skill without .bmad
            skill_dir = Path(temp_dir) / 'skill'
            skill_dir.mkdir()
            (skill_dir / 'SKILL.md').touch()

            with self.assertRaises(BmadNotFoundError) as cm:
                BmadContext.discover(start_path=skill_dir)

            self.assertEqual(cm.exception.code, 'E008')

    def test_skillnotfounderror_message_includes_path(self) -> None:
        """E007 error message includes search start path."""
        with TemporaryDirectory() as temp_dir:
            search_dir = Path(temp_dir) / 'search'
            search_dir.mkdir()

            try:
                BmadContext.discover(start_path=search_dir)
            except SkillNotFoundError as e:
                error_msg = str(e)
                self.assertIn('E007', error_msg)
                self.assertIn(str(search_dir.resolve()), error_msg)
                self.assertIn('Hint:', error_msg)

    def test_bmadnotfounderror_message_includes_hint(self) -> None:
        """E008 error message includes actionable hint."""
        with TemporaryDirectory() as temp_dir:
            skill_dir = Path(temp_dir) / 'skill'
            skill_dir.mkdir()
            (skill_dir / 'SKILL.md').touch()

            try:
                BmadContext.discover(start_path=skill_dir)
            except BmadNotFoundError as e:
                error_msg = str(e)
                self.assertIn('E008', error_msg)
                self.assertIn('Hint:', error_msg)
                self.assertIn('.bmad/', error_msg)

    def test_skillnotfounderror_stores_search_start(self) -> None:
        """SkillNotFoundError stores search_start attribute."""
        with TemporaryDirectory() as temp_dir:
            search_dir = Path(temp_dir)

            try:
                BmadContext.discover(start_path=search_dir)
            except SkillNotFoundError as e:
                self.assertEqual(e.search_start, search_dir.resolve())

    def test_bmadnotfounderror_stores_skill_root(self) -> None:
        """BmadNotFoundError stores skill_root attribute."""
        with TemporaryDirectory() as temp_dir:
            skill_dir = Path(temp_dir) / 'skill'
            skill_dir.mkdir()
            (skill_dir / 'SKILL.md').touch()

            try:
                BmadContext.discover(start_path=skill_dir)
            except BmadNotFoundError as e:
                self.assertEqual(e.skill_root, skill_dir.resolve())


class TestBmadContextEdgeCases(unittest.TestCase):
    """Edge case tests for BmadContext."""

    def test_discover_with_skillmd_at_different_levels(self) -> None:
        """Discovery finds nearest SKILL.md when multiple exist."""
        with TemporaryDirectory() as temp_dir:
            project = Path(temp_dir)

            # Create .bmad at root
            bmad = project / '.bmad'
            (bmad / '_cfg').mkdir(parents=True)
            (bmad / 'custom' / 'agents').mkdir(parents=True)
            (bmad / 'agent-sidecar').mkdir(parents=True)

            # Create outer skill
            outer_skill = project / 'outer-skill'
            outer_skill.mkdir()
            (outer_skill / 'SKILL.md').touch()

            # Create inner skill
            inner_skill = outer_skill / 'inner-skill'
            inner_skill.mkdir()
            (inner_skill / 'SKILL.md').touch()

            # Starting from inner should find inner's SKILL.md
            ctx = BmadContext.discover(start_path=inner_skill)
            self.assertEqual(ctx.skill_root, inner_skill.resolve())

    def test_discover_bmad_at_project_root(self) -> None:
        """Discovery finds .bmad at project root correctly."""
        with TemporaryDirectory() as temp_dir:
            project = Path(temp_dir)

            # .bmad at root
            bmad = project / '.bmad'
            (bmad / '_cfg').mkdir(parents=True)
            (bmad / 'custom' / 'agents').mkdir(parents=True)
            (bmad / 'agent-sidecar').mkdir(parents=True)

            # Deeply nested skill
            skill = project / 'a' / 'b' / 'c' / 'skill'
            skill.mkdir(parents=True)
            (skill / 'SKILL.md').touch()

            ctx = BmadContext.discover(start_path=skill)

            self.assertEqual(ctx.bmad_root, bmad.resolve())


class TestPathResolutionConsistency(unittest.TestCase):
    """Tests for consistent path resolution across all methods."""

    def test_skill_root_is_always_resolved(self) -> None:
        """skill_root returned from _find_skill_root is always resolved."""
        with TemporaryDirectory() as temp_dir:
            project = Path(temp_dir)

            # Create .bmad at root
            bmad = project / '.bmad'
            (bmad / '_cfg').mkdir(parents=True)
            (bmad / 'custom' / 'agents').mkdir(parents=True)
            (bmad / 'agent-sidecar').mkdir(parents=True)

            # Create skill
            skill = project / 'skill'
            skill.mkdir()
            (skill / 'SKILL.md').touch()

            ctx = BmadContext.discover(start_path=skill)

            # Verify skill_root is resolved (absolute)
            self.assertTrue(ctx.skill_root.is_absolute())
            self.assertEqual(ctx.skill_root, skill.resolve())

    def test_bmad_root_is_always_resolved(self) -> None:
        """bmad_root returned from _find_bmad_root is always resolved."""
        with TemporaryDirectory() as temp_dir:
            project = Path(temp_dir)

            # Create .bmad at root
            bmad = project / '.bmad'
            (bmad / '_cfg').mkdir(parents=True)
            (bmad / 'custom' / 'agents').mkdir(parents=True)
            (bmad / 'agent-sidecar').mkdir(parents=True)

            # Create skill
            skill = project / 'skill'
            skill.mkdir()
            (skill / 'SKILL.md').touch()

            ctx = BmadContext.discover(start_path=skill)

            # Verify bmad_root is resolved (absolute)
            self.assertTrue(ctx.bmad_root.is_absolute())
            self.assertEqual(ctx.bmad_root, bmad.resolve())

    def test_all_paths_use_consistent_resolution(self) -> None:
        """All paths in BmadContext use consistent resolution method."""
        with TemporaryDirectory() as temp_dir:
            project = Path(temp_dir)

            # Create .bmad at root
            bmad = project / '.bmad'
            (bmad / '_cfg').mkdir(parents=True)
            (bmad / 'custom' / 'agents').mkdir(parents=True)
            (bmad / 'agent-sidecar').mkdir(parents=True)

            # Create skill with relative path reference
            skill = project / 'deep' / 'nested' / 'skill'
            skill.mkdir(parents=True)
            (skill / 'SKILL.md').touch()

            # Use a non-resolved path to start
            ctx = BmadContext.discover(start_path=skill)

            # All paths should be absolute and resolved
            paths = [ctx.skill_root, ctx.bmad_root, ctx.agents_dir,
                     ctx.manifest_path, ctx.sidecar_dir]

            for path in paths:
                self.assertTrue(path.is_absolute(),
                               f"Path {path} should be absolute")
                # Verify no '..' or '.' in path parts
                self.assertNotIn('..', str(path))


class TestNewExceptionClasses(unittest.TestCase):
    """Tests for E007 and E008 exception classes."""

    def test_skillnotfounderror_code_is_e007(self) -> None:
        """SkillNotFoundError has code E007."""
        error = SkillNotFoundError(Path('/test'))
        self.assertEqual(error.code, 'E007')

    def test_bmadnotfounderror_code_is_e008(self) -> None:
        """BmadNotFoundError has code E008."""
        error = BmadNotFoundError(Path('/test'))
        self.assertEqual(error.code, 'E008')

    def test_skillnotfounderror_inherits_from_bmadskillserror(self) -> None:
        """SkillNotFoundError inherits from BmadSkillsError."""
        from scripts._errors import BmadSkillsError
        error = SkillNotFoundError(Path('/test'))
        self.assertIsInstance(error, BmadSkillsError)

    def test_bmadnotfounderror_inherits_from_bmadskillserror(self) -> None:
        """BmadNotFoundError inherits from BmadSkillsError."""
        from scripts._errors import BmadSkillsError
        error = BmadNotFoundError(Path('/test'))
        self.assertIsInstance(error, BmadSkillsError)

    def test_skillnotfounderror_str_format(self) -> None:
        """SkillNotFoundError __str__ includes all required parts."""
        error = SkillNotFoundError(Path('/search/path'))
        msg = str(error)

        self.assertIn('E007:', msg)
        self.assertIn('SKILL.md', msg)
        self.assertIn('/search/path', msg)
        self.assertIn('Hint:', msg)

    def test_bmadnotfounderror_str_format(self) -> None:
        """BmadNotFoundError __str__ includes all required parts."""
        error = BmadNotFoundError(Path('/skill/root'))
        msg = str(error)

        self.assertIn('E008:', msg)
        self.assertIn('.bmad/', msg)
        self.assertIn('/skill/root', msg)
        self.assertIn('Hint:', msg)


if __name__ == '__main__':
    unittest.main()
