---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
inputDocuments:
  - 'docs/prd.md'
  - 'docs/analysis/research/technical-claude-code-skill-development-research-2025-12-09.md'
workflowType: 'architecture'
lastStep: 8
status: 'complete'
completedAt: '2025-12-09'
project_name: 'microai-skills'
user_name: 'Đại ca Tài'
date: '2025-12-09'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements:**
37 FRs organized into 7 capability areas:
- Agent Provisioning (FR1-FR6): Core provision workflow with dry-run, force, rollback
- Agent Validation (FR7-FR10): Schema compliance, size limits, format validation
- BMAD Registration (FR11-FR14): Manifest manipulation, backup, duplicate detection
- BMAD Integration (FR15-FR18): Party-mode, slash commands, knowledge, sidecar
- Agent Library (FR19-FR22): Package structure, metadata, version tracking
- User Experience (FR23-FR27): Progress indicators, error messages, help, verbosity
- Post-MVP (FR28-FR37): Packs, contribution, maintenance commands

**Non-Functional Requirements:**
- Performance: Single agent <10s, full pack <30s, validation <2s
- Reliability: Idempotent operations, rollback on failure, atomic writes
- Integration: Immediate party-mode availability, BMAD manifest compliance
- Maintainability: 500-line progressive disclosure, self-contained packages
- Security: Scoped file access (.bmad/ only), safe failure modes
- Compatibility: BMAD v6.x+, Python 3.8+, cross-platform (macOS/Linux/Windows)

**Scale & Complexity:**
- Primary domain: CLI/Developer Tool (Python)
- Complexity level: Low-Medium
- Estimated architectural components: 4 core scripts + 3 agent packages

### Technical Constraints & Dependencies

**BMAD Ecosystem Compliance:**
- Agent schema: agent.md (frontmatter), agent.yaml (metadata), manifest-entry.csv
- Sidecar structure: memory.md, context.md in agent-sidecar/[agent-name]/
- Manifest format: CSV with specific columns matching BMAD expectations

**Claude Code Skill Structure:**
- SKILL.md with trigger phrases in description
- scripts/ folder for Python provisioning tools
- agents/ folder for agent packages
- references/ folder for documentation

**Runtime Constraints:**
- Knowledge files: max 500 lines per file
- Python 3.8+ stdlib only (no external dependencies for MVP)
- Cross-platform file operations

### Script Orchestration Pattern

**Architecture Decision: Direct Import**
- provision.py imports validate, register, init_sidecar as Python modules
- Single Python process for faster execution
- Shared state management enables clean rollback
- Unified error handling across all operations

**Script Dependency Chain:**
```
validate.py (standalone)
    ↓
register.py (depends on validate output)
    ↓
init_sidecar.py (depends on register success)
    ↓
provision.py (orchestrates all above)
```

### State Management Approach

**Rollback Mechanism:**
1. **Pre-operation snapshot**: Backup manifest, record filesystem state
2. **Operation log**: Track what was done, in order
3. **Rollback capability**: Undo operations in reverse order on failure

**Atomic Operations:**
- Manifest writes use temp file + rename pattern
- Partial provisions trigger full rollback
- No orphaned state after failure

### BMAD Version Compatibility

**Version Detection:**
- Check `.bmad/core/config.yaml` for version field
- Fallback: Check manifest schema for v6.x indicators
- Compare against agent's `requires_bmad` in agent.yaml

**Compatibility Check Algorithm:**
```
1. Read BMAD version from config
2. Parse agent's requires_bmad (semver range)
3. Return compatible=True if version satisfies range
4. On mismatch: E005 error with clear upgrade guidance
```

### File Operation Abstraction

**Cross-Platform Layer:**
- `pathlib.Path` for all path operations
- `shutil` for copy/move operations
- `os.makedirs(path, exist_ok=True)` for directory creation
- Atomic write: write to temp → rename to target

**CSV Handling Specifics:**
- Encoding: UTF-8 with BOM handling
- Quoting: QUOTE_ALL for fields with special characters
- Line endings: Universal newlines (read), \n (write)
- Backup convention: `filename.csv.backup` (single backup, overwritten)

### Error Exception Hierarchy

**Python Exception Classes:**
```python
class BmadSkillsError(Exception):
    """Base exception for all bmad-skills errors"""

class AgentNotFoundError(BmadSkillsError):      # E001
class ManifestConflictError(BmadSkillsError):   # E002
class SidecarInitError(BmadSkillsError):        # E003
class KnowledgeValidationError(BmadSkillsError): # E004
class BmadIncompatibleError(BmadSkillsError):   # E005
class PartialProvisionError(BmadSkillsError):   # E006
```

### CLI Framework Decision

**Decision: argparse (stdlib)**
- No external dependencies (MVP constraint)
- Sufficient for required flags (--agent, --all, --dry-run, --force, --verbose, --quiet)
- Built-in help generation
- Subcommand support if needed for Post-MVP

### Test Environment Matrix

**Cross-Platform Testing:**

| Dimension | Values |
|-----------|--------|
| OS | macOS 13+, Ubuntu 22.04+, Windows 11 |
| Python | 3.8, 3.10, 3.12 (min, stable, latest) |
| BMAD | v6.0 (baseline), v6.1 (latest) |

**Test Categories by Concern:**

| Cross-Cutting Concern | Test Type |
|----------------------|-----------|
| Error Handling (E001-E006) | Unit tests for each error path |
| Rollback | Integration tests with failure injection |
| Idempotency | Regression tests (run twice, compare) |
| CLI UX | Snapshot tests for help/progress output |
| Cross-Platform | CI matrix across OS/Python versions |

### Cross-Cutting Concerns Identified

| Concern | Components Affected | Approach |
|---------|---------------------|----------|
| Error Handling | All scripts | Exception hierarchy + unified taxonomy |
| State Management | provision, register, sidecar | Transaction pattern with rollback |
| Idempotency | All mutating operations | Check-before-write, duplicate detection |
| CLI UX | All scripts | Shared flags, formatters, progress |
| Validation | All agent operations | Centralized schema validators |
| Backup/Restore | Manifest operations | Automatic backup before modify |
| Cross-Platform | File operations | pathlib + shutil abstraction |

## Starter Template Evaluation

### Primary Technology Domain

CLI Developer Tool (Python) - scripts for agent provisioning within Claude Code Skill ecosystem.

### Starter Options Considered

| Option | Assessment |
|--------|------------|
| cookiecutter-cli | Overkill for 4-script project |
| python-poetry | Brings dependencies, violates MVP constraint |
| click/typer | External dependencies not allowed |
| **Custom structure** | ✅ Selected - matches skill architecture |

### Selected Approach: Custom Structure (No External Starter)

**Rationale for Selection:**

1. MVP requires stdlib-only Python (no external dependencies)
2. Claude Code Skill structure is predefined (SKILL.md, scripts/, agents/)
3. BMAD manifest compliance requires specific patterns
4. Simple project (4 scripts) doesn't benefit from scaffolding overhead

### Project Structure

```
.claude/skills/bmad-skills/
├── SKILL.md                    # Skill definition + agent catalog
├── scripts/
│   ├── __init__.py             # Package marker for imports
│   ├── __main__.py             # python -m scripts.provision support
│   ├── _errors.py              # Exception hierarchy (internal)
│   ├── _config.py              # Path resolution, BMAD detection (internal)
│   ├── _output.py              # CLI formatting (internal)
│   ├── validate.py             # Agent validation (standalone + module)
│   ├── register.py             # Manifest registration (standalone + module)
│   ├── init_sidecar.py         # Sidecar initialization (standalone + module)
│   └── provision.py            # Main orchestrator (standalone + module)
├── tests/
│   ├── conftest.py             # Shared pytest fixtures
│   ├── test_validate.py
│   ├── test_register.py
│   ├── test_init_sidecar.py
│   ├── test_provision.py
│   └── fixtures/
│       ├── valid_agent/        # Complete, valid agent package
│       ├── missing_yaml/       # agent.yaml missing
│       ├── large_knowledge/    # Knowledge file > 500 lines
│       └── duplicate_name/     # Name already in manifest
├── agents/
│   ├── phuong-trang/           # Secretary agent package
│   ├── go-dev/                 # Go specialist agent package
│   └── python-dev/             # Python specialist agent package
└── references/
    ├── agent-schema.md         # Agent file specifications
    └── contribution-guide.md   # How to contribute agents
```

### Module Naming Convention

**Underscore prefix for internal modules:**

| Module | Type | Purpose |
|--------|------|---------|
| `_errors.py` | Internal | Exception hierarchy (E001-E006) |
| `_config.py` | Internal | BmadContext, path resolution |
| `_output.py` | Internal | CLI formatting, progress, colors |
| `validate.py` | Public | Runnable standalone + importable |
| `register.py` | Public | Runnable standalone + importable |
| `init_sidecar.py` | Public | Runnable standalone + importable |
| `provision.py` | Public | Main entry point |

### Config Resolution (_config.py)

**BmadContext class responsibilities:**

```python
class BmadContext:
    """Resolves BMAD and skill paths"""

    skill_root: Path      # .claude/skills/bmad-skills/
    bmad_root: Path       # .bmad/
    agents_dir: Path      # .bmad/custom/agents/
    manifest_path: Path   # .bmad/_cfg/agent-manifest.csv
    sidecar_dir: Path     # .bmad/agent-sidecar/

    @classmethod
    def discover() -> BmadContext:
        """Auto-discover from current directory"""
```

**Discovery algorithm:**

1. Find SKILL.md → skill_root
2. Walk up to find .bmad/ → bmad_root
3. Derive other paths from bmad_root

### Test Strategy

**Framework:** unittest (stdlib) for MVP, pytest as optional dev dependency

**Test Structure:**

```
tests/
├── conftest.py             # Shared fixtures (if using pytest)
├── test_validate.py        # Validation unit tests
├── test_register.py        # Registration unit tests
├── test_init_sidecar.py    # Sidecar unit tests
├── test_provision.py       # Integration tests
└── fixtures/
    ├── valid_agent/        # Complete agent for happy path
    ├── missing_yaml/       # Missing agent.yaml
    ├── large_knowledge/    # Knowledge > 500 lines
    └── duplicate_name/     # Conflict scenario
```

**Fixture strategy:** Real agent package structures for comprehensive testing

### Code Quality Requirements

**Type Hints:** Required for all public functions (Python 3.8+ compatible)

```python
def validate_agent(agent_path: Path, *, strict: bool = True) -> ValidationResult:
    """Validate agent package structure and contents."""
```

**Docstrings:** Required for all public functions (enables --help integration)

**Dual Execution:** Each public script supports both modes:

```python
# As standalone script
if __name__ == '__main__':
    sys.exit(main())

# As imported module
from scripts.validate import validate_agent
result = validate_agent(Path("agents/go-dev"))
```

### Initialization Steps

No CLI command needed - manual structure creation following conventions.

**Build order:**

1. Create `scripts/__init__.py`, `scripts/__main__.py`
2. Implement `scripts/_errors.py` (exception hierarchy)
3. Implement `scripts/_config.py` (BmadContext)
4. Implement `scripts/_output.py` (CLI formatting)
5. Build scripts in dependency order: validate → register → init_sidecar → provision
6. Create `tests/` structure with fixtures
7. Build agent packages: phuong-trang → go-dev → python-dev

## Core Architectural Decisions

### Decision Summary

| # | Category | Decision | Rationale |
|---|----------|----------|-----------|
| 1 | Schema Validation | dataclasses | Stdlib, type-safe, self-documenting |
| 2 | Knowledge Format | Markdown + YAML frontmatter | BMAD convention compatibility |
| 3 | Error Messages | Detailed with suggestions | Actionable per FR24 |
| 4 | Validation Mode | --strict flag (lenient default) | Flexible per FR10 |
| 5 | Conflict Resolution | Fail with clear options | Per User Journey Tuấn |
| 6 | Manifest Backup | Single .backup with atomic swap | Safe, simple |
| 7 | Progress Output | Tree style with emoji | Clear UX |
| 8 | Sidecar Init | Template content | User-friendly |
| 9 | Agent Catalog | In SKILL.md description | Per FR19 |

### Data Architecture

#### Schema Validation (dataclasses)

**AgentMetadata dataclass:**

```python
from dataclasses import dataclass, field
from typing import List, Optional, Dict
from pathlib import Path

@dataclass
class AgentMetadata:
    """Agent metadata from agent.yaml"""
    version: str
    requires_bmad: str
    author: str
    created: str
    updated: str
    tags: List[str] = field(default_factory=list)
    dependencies: Optional[Dict[str, List[str]]] = None

    @classmethod
    def from_yaml(cls, path: Path) -> 'AgentMetadata':
        """Parse and validate agent.yaml file"""
        import yaml
        with open(path) as f:
            data = yaml.safe_load(f)
        return cls(**data)
```

**ValidationResult dataclass:**

```python
@dataclass
class ValidationResult:
    """Result of agent validation"""
    valid: bool
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    agent_name: Optional[str] = None
    metadata: Optional[AgentMetadata] = None
```

#### Knowledge File Format

**Accepted format:** Markdown (.md) with optional YAML frontmatter

```markdown
---
title: Go Idioms Reference
category: language-patterns
priority: high
---

# Go Idioms

Content here...
```

**Validation rules:**
- Max 500 lines per file
- UTF-8 encoding required
- YAML frontmatter optional but validated if present

#### Manifest Backup Strategy

**Atomic swap pattern:**

```python
def safe_write_manifest(manifest_path: Path, rows: List[Dict]) -> None:
    """Write manifest with atomic swap for safety"""
    backup_path = manifest_path.with_suffix('.csv.backup')
    tmp_path = manifest_path.with_suffix('.csv.tmp')

    # 1. Write to temp file
    write_csv(tmp_path, rows)

    # 2. Backup existing (if exists)
    if manifest_path.exists():
        shutil.copy2(manifest_path, backup_path)

    # 3. Atomic rename
    tmp_path.rename(manifest_path)
```

### CLI UX Decisions

#### Error Message Format

**Structured error with suggestions:**

```python
class AgentNotFoundError(BmadSkillsError):
    """E001: Agent not found in library"""
    code = 'E001'

    def __init__(self, agent_name: str, available: List[str]):
        self.agent_name = agent_name
        self.available = available

    def __str__(self) -> str:
        return (
            f"E001: Agent '{self.agent_name}' not found in library.\n"
            f"Available agents: {', '.join(self.available)}\n"
            f"Hint: Check spelling or run with --list to see all agents."
        )
```

#### Validation Mode

**--strict flag behavior:**

| Check | Lenient (default) | Strict (--strict) |
|-------|-------------------|-------------------|
| Missing agent.md | ❌ Error | ❌ Error |
| Missing agent.yaml | ❌ Error | ❌ Error |
| Missing manifest-entry.csv | ❌ Error | ❌ Error |
| Missing knowledge/ folder | ⚠️ Warning | ❌ Error |
| Missing CHANGELOG.md | ⚠️ Warning | ❌ Error |
| Knowledge file > 500 lines | ⚠️ Warning | ❌ Error |
| Invalid YAML syntax | ❌ Error | ❌ Error |

#### Progress Output Format

**Tree style with emoji:**

```
🚀 Provisioning go-dev agent...
  ├── Validating agent package... ✅
  ├── Copying agent files... ✅
  ├── Registering in manifest... ✅
  └── Initializing sidecar... ✅

✅ Agent 'go-dev' provisioned successfully!

Next steps:
  - Test in party-mode: /bmad:core:workflows:party-mode
  - Direct invoke: /bmad:custom:agents:go-dev
```

**Error output:**

```
🚀 Provisioning invalid-agent agent...
  ├── Validating agent package... ❌

❌ E001: Agent 'invalid-agent' not found in library.
Available agents: phuong-trang, go-dev, python-dev
Hint: Check spelling or run with --list to see all agents.
```

#### Color Scheme

**ANSI 16 colors for cross-platform compatibility:**

| Element | Color | ANSI Code |
|---------|-------|-----------|
| Success | Green | \033[32m |
| Error | Red | \033[31m |
| Warning | Yellow | \033[33m |
| Info | Cyan | \033[36m |
| Reset | - | \033[0m |

**Color detection:** Check `NO_COLOR` env var and terminal capability

### Agent Package Validation

#### Required Files

| File | Validation |
|------|------------|
| `agent.md` | Must exist, valid YAML frontmatter |
| `agent.yaml` | Must exist, valid schema |
| `manifest-entry.csv` | Must exist, valid CSV format |

#### Optional Files

| File/Folder | Validation (if exists) |
|-------------|------------------------|
| `knowledge/` | Each .md file < 500 lines |
| `sidecar/` | Valid template structure |
| `CHANGELOG.md` | Valid markdown |

#### Agent.md Frontmatter Schema

```yaml
---
name: agent-name              # Required: hyphen-case
displayName: Human Name       # Required: display name
title: Agent Title            # Required: formal title
icon: 🎯                       # Required: single emoji
role: Brief description       # Required: role summary
identity: Background          # Required: expertise background
communicationStyle: Style     # Required: how they communicate
principles: Guidelines        # Required: decision philosophy
---
```

### BMAD Integration

#### Conflict Resolution

**Behavior when agent name already exists:**

```
❌ E002: Agent 'go-dev' already exists in manifest.

Resolution options:
  --force      Overwrite existing agent
  --rename     Use different name: provision.py --agent go-dev --rename go-dev-v2

Current agent location: .bmad/custom/agents/go-dev/
```

#### Sidecar Initialization

**Template content for new sidecars:**

```markdown
# memory.md
---
agent: {{agent_name}}
created: {{timestamp}}
---

# Persistent Memory

_Agent will record learned context and preferences here._

## Project Context

## User Preferences

## Learned Patterns
```

```markdown
# context.md
---
agent: {{agent_name}}
session: null
---

# Working Context

_Current session context and temporary notes._

## Current Task

## Recent Decisions

## Open Questions
```

### Agent Catalog in SKILL.md

**SKILL.md description format:**

```yaml
---
name: bmad-skills
description: |
  Agent library extension for BMAD Framework. Provision specialized agents
  with complete knowledge bases and BMAD integration.

  **Available Agents:**
  - phuong-trang: Secretary for party-mode meetings and decision tracking
  - go-dev: Go language specialist with idioms, testing, concurrency expertise
  - python-dev: Python expert with async patterns, testing, packaging knowledge

  **Usage:**
  - Provision single agent: provision.py --agent <name>
  - Provision all agents: provision.py --all
  - Preview changes: provision.py --agent <name> --dry-run

  **Triggers:**
  - "provision agents", "add BMAD agents", "setup specialized agents"
  - "Go development agent", "Python development agent"
  - "secretary agent", "meeting agent for party-mode"
---
```

### Decision Impact Analysis

#### Implementation Sequence

1. `_errors.py` - Exception hierarchy with formatted messages
2. `_config.py` - BmadContext with path discovery
3. `_output.py` - ProgressTree, colors, formatting
4. `validate.py` - Schema validation with dataclasses
5. `register.py` - Manifest operations with atomic swap
6. `init_sidecar.py` - Template-based sidecar creation
7. `provision.py` - Orchestration with rollback

#### Cross-Component Dependencies

```
_errors.py ←── All scripts (exception handling)
    ↓
_config.py ←── All scripts (path resolution)
    ↓
_output.py ←── All scripts (formatting)
    ↓
validate.py ←── register.py, provision.py
    ↓
register.py ←── provision.py
    ↓
init_sidecar.py ←── provision.py
    ↓
provision.py (entry point)
```

## Implementation Patterns & Consistency Rules

### Pattern Categories Defined

**Critical Conflict Points Identified:** 6 areas where AI agents could make different choices

### Naming Patterns

#### Python Naming Conventions

| Category | Pattern | Example |
|----------|---------|---------|
| Modules (public) | snake_case | `validate.py`, `register.py` |
| Modules (internal) | underscore prefix | `_errors.py`, `_config.py`, `_output.py` |
| Functions | snake_case, verb-first | `validate_agent()`, `register_agent()` |
| Classes | PascalCase | `BmadContext`, `ValidationResult` |
| Constants | SCREAMING_SNAKE_CASE | `MAX_KNOWLEDGE_LINES = 500` |
| Private methods | single underscore prefix | `_parse_frontmatter()` |

#### CLI Naming Conventions

| Element | Pattern | Example |
|---------|---------|---------|
| Flags (boolean) | kebab-case, double dash | `--dry-run`, `--force`, `--verbose` |
| Options (value) | kebab-case, double dash | `--agent <name>`, `--rename <name>` |
| Short flags | single dash, single letter | `-v`, `-f`, `-q` |
| Positional args | lowercase | `agent_name` |

#### Error Code Format

| Code | Meaning |
|------|---------|
| E001 | Agent not found |
| E002 | Manifest conflict |
| E003 | Sidecar init failure |
| E004 | Knowledge validation failure |
| E005 | BMAD version incompatible |
| E006 | Partial provision (rollback triggered) |

### Structure Patterns

#### Import Order (Mandatory)

All Python files must follow this exact import order:

```python
# 1. Standard library imports (alphabetically)
import csv
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

# 2. Blank line

# 3. Internal module imports (alphabetically)
from ._config import BmadContext
from ._errors import AgentNotFoundError, ValidationError
from ._output import ProgressTree
```

#### File Organization

```
scripts/
├── __init__.py          # Package marker, exports public API
├── __main__.py          # Entry point for python -m scripts
├── _errors.py           # Internal: Exception hierarchy
├── _config.py           # Internal: Path resolution
├── _output.py           # Internal: CLI formatting
├── validate.py          # Public: Standalone + importable
├── register.py          # Public: Standalone + importable
├── init_sidecar.py      # Public: Standalone + importable
└── provision.py         # Public: Main orchestrator
```

#### Test Organization

```
tests/
├── conftest.py          # Shared fixtures
├── test_validate.py     # Unit tests for validate.py
├── test_register.py     # Unit tests for register.py
├── test_init_sidecar.py # Unit tests for init_sidecar.py
├── test_provision.py    # Integration tests
└── fixtures/
    ├── valid_agent/     # Complete valid agent package
    ├── missing_yaml/    # Missing agent.yaml scenario
    ├── invalid_frontmatter/  # Schema validation scenario
    └── over_500_lines/  # Knowledge limit scenario
```

### Format Patterns

#### Validation Result Format

```python
@dataclass
class ValidationResult:
    valid: bool
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    agent_name: Optional[str] = None
    metadata: Optional[AgentMetadata] = None
```

#### Error Message Format

All errors must include:
1. Error code (E001-E006)
2. Human-readable message
3. Actionable suggestion

```python
class AgentNotFoundError(BmadSkillsError):
    code = 'E001'

    def __str__(self) -> str:
        return (
            f"E001: Agent '{self.agent_name}' not found in library.\n"
            f"Available agents: {', '.join(self.available)}\n"
            f"Hint: Check spelling or run with --list to see all agents."
        )
```

#### CSV Format

| Aspect | Rule |
|--------|------|
| Encoding | UTF-8 (handle BOM) |
| Quoting | QUOTE_ALL for fields with special characters |
| Line endings | Read: universal newlines; Write: `\n` |
| Header | Always include, match BMAD manifest schema |

### Process Patterns

#### Validation Pattern (Accumulate Errors)

**MUST accumulate all errors, never fail-fast:**

```python
def validate_agent(path: Path) -> ValidationResult:
    errors = []
    warnings = []

    # Check ALL requirements, accumulate issues
    if not (path / 'agent.md').exists():
        errors.append('Missing required agent.md')
    if not (path / 'agent.yaml').exists():
        errors.append('Missing required agent.yaml')
    if not (path / 'manifest-entry.csv').exists():
        errors.append('Missing required manifest-entry.csv')

    # Check optional items for warnings
    knowledge_dir = path / 'knowledge'
    if knowledge_dir.exists():
        for md_file in knowledge_dir.glob('*.md'):
            line_count = len(md_file.read_text().splitlines())
            if line_count > 500:
                warnings.append(f'{md_file.name} exceeds 500 lines ({line_count})')

    return ValidationResult(
        valid=len(errors) == 0,
        errors=errors,
        warnings=warnings
    )
```

#### File I/O Pattern (Context Managers)

**MUST use context managers for all file operations:**

```python
# ✅ Correct pattern
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# ✅ Correct pattern for writing
with open(tmp_path, 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=MANIFEST_COLUMNS)
    writer.writeheader()
    writer.writerows(rows)

# ❌ Anti-pattern - never do this
f = open(path)
content = f.read()
f.close()
```

#### Atomic Write Pattern

**MUST use temp file + rename for manifest writes:**

```python
def safe_write_manifest(manifest_path: Path, rows: List[Dict]) -> None:
    backup_path = manifest_path.with_suffix('.csv.backup')
    tmp_path = manifest_path.with_suffix('.csv.tmp')

    # 1. Write to temp file first
    with open(tmp_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=MANIFEST_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    # 2. Backup existing manifest
    if manifest_path.exists():
        shutil.copy2(manifest_path, backup_path)

    # 3. Atomic rename
    tmp_path.rename(manifest_path)
```

#### Rollback Pattern (Transaction Log)

**MUST record undo operations before executing:**

```python
class ProvisionTransaction:
    def __init__(self):
        self._operations: List[Callable[[], None]] = []

    def record(self, undo_fn: Callable[[], None]) -> None:
        """Record undo operation BEFORE executing the actual operation"""
        self._operations.append(undo_fn)

    def rollback(self) -> None:
        """Execute undo operations in reverse order"""
        for undo_fn in reversed(self._operations):
            try:
                undo_fn()
            except Exception as e:
                # Log but continue rollback
                print(f"Warning: Rollback step failed: {e}")

    def clear(self) -> None:
        """Clear transaction on success"""
        self._operations.clear()
```

### Test Patterns

#### Test Naming Convention

```
test_<function>_<scenario>_<expected>
```

Examples:
- `test_validate_agent_missing_yaml_returns_error`
- `test_register_agent_duplicate_raises_e002`
- `test_provision_with_dry_run_no_filesystem_changes`
- `test_rollback_on_sidecar_failure_restores_manifest`

#### Assertion Pattern (Specific Over General)

```python
# ✅ Correct - specific assertion
assert result.errors == ['Missing required agent.yaml']
assert error.code == 'E001'
assert 'go-dev' in error.available

# ❌ Anti-pattern - too vague
assert not result.valid
assert isinstance(error, BmadSkillsError)
```

#### Idempotency Test Pattern

```python
def test_provision_idempotent():
    # First run
    result1 = provision_agent('go-dev')
    state1 = snapshot_filesystem()

    # Second run with force (should produce identical state)
    result2 = provision_agent('go-dev', force=True)
    state2 = snapshot_filesystem()

    assert state1 == state2
    assert result1.success and result2.success
```

#### Fixture Strategy

Each test fixture is a **complete agent package** with realistic content:

| Fixture | Purpose | Contents |
|---------|---------|----------|
| `valid_agent/` | Happy path baseline | All required + optional files |
| `missing_yaml/` | E001 error path | agent.md only |
| `invalid_frontmatter/` | Schema validation | Malformed YAML |
| `over_500_lines/` | Knowledge limit | 600-line knowledge file |
| `duplicate_name/` | E002 conflict | Name matching existing manifest entry |

### Enforcement Guidelines

**All AI Agents MUST:**

1. Use underscore prefix for internal modules (`_errors.py`, not `errors.py`)
2. Accumulate all validation errors, never fail-fast
3. Use context managers for all file I/O operations
4. Follow exact error code format: E + 3 digits
5. Include actionable suggestion in every error message
6. Use atomic write pattern (temp + rename) for manifest updates
7. Record rollback operations BEFORE executing mutations
8. Follow import order: stdlib → blank line → internal modules

**Pattern Verification:**

| Check | Method |
|-------|--------|
| Import order | Pylint with isort configuration |
| Error code format | Unit test schema validation |
| Context managers | Code review checklist |
| Atomic writes | Integration tests with failure injection |
| Rollback coverage | Tests verify state restoration |

### Anti-Patterns (Reject These)

| Anti-Pattern | Correct Pattern |
|--------------|-----------------|
| `f = open(); f.close()` | `with open() as f:` |
| Fail-fast validation | Accumulate all errors |
| Error without suggestion | Include `Hint:` or `Try:` |
| Direct manifest write | Atomic temp + rename |
| Mixed import order | stdlib → internal |
| Generic assertions | Specific value checks |
| Synthetic test data | Real agent fixtures |

## Project Structure & Boundaries

### Complete Project Directory Structure

```
.claude/skills/bmad-skills/
├── SKILL.md                        # Skill definition with agent catalog
├── LICENSE.txt                     # License terms
├── scripts/
│   ├── __init__.py                 # Package marker, explicit exports
│   ├── __main__.py                 # python -m scripts.provision support
│   ├── py.typed                    # PEP 561 type hint marker
│   ├── _errors.py                  # Internal: Exception hierarchy (E001-E006)
│   ├── _config.py                  # Internal: BmadContext, path resolution
│   ├── _output.py                  # Internal: ProgressTree, colors, formatting
│   ├── templates/                  # Sidecar templates (centralized)
│   │   ├── memory.md.template      # Template for persistent memory
│   │   └── context.md.template     # Template for working context
│   ├── validate.py                 # Public: Agent validation (standalone + module)
│   ├── register.py                 # Public: Manifest registration (standalone + module)
│   ├── init_sidecar.py             # Public: Sidecar initialization (standalone + module)
│   └── provision.py                # Public: Main orchestrator (standalone + module)
├── tests/
│   ├── __init__.py                 # Test package marker
│   ├── conftest.py                 # Shared pytest fixtures
│   ├── helpers.py                  # Test utilities (mock_bmad, snapshot, assertions)
│   ├── test_validate.py            # Unit tests for validate.py
│   ├── test_register.py            # Unit tests for register.py
│   ├── test_init_sidecar.py        # Unit tests for init_sidecar.py
│   ├── test_provision.py           # Integration tests for provision.py
│   └── fixtures/
│       ├── valid_agent/            # Complete valid agent package
│       │   ├── agent.md
│       │   ├── agent.yaml
│       │   ├── manifest-entry.csv
│       │   ├── CHANGELOG.md
│       │   ├── knowledge/
│       │   │   ├── core.md         # 100 lines
│       │   │   └── patterns.md     # 200 lines
│       │   └── sidecar/
│       │       ├── memory.md
│       │       └── context.md
│       ├── minimal_valid/          # Minimum required files only
│       │   ├── agent.md
│       │   ├── agent.yaml
│       │   └── manifest-entry.csv
│       ├── missing_yaml/           # E001: Missing agent.yaml
│       │   └── agent.md
│       ├── missing_manifest/       # E001: Missing manifest-entry.csv
│       │   ├── agent.md
│       │   └── agent.yaml
│       ├── invalid_frontmatter/    # Schema validation error
│       │   ├── agent.md            # Malformed YAML frontmatter
│       │   └── agent.yaml
│       ├── over_500_lines/         # Knowledge limit warning/error
│       │   ├── agent.md
│       │   ├── agent.yaml
│       │   ├── manifest-entry.csv
│       │   └── knowledge/
│       │       └── large.md        # 600 lines
│       └── mock_bmad/              # Simulated BMAD environment
│           ├── _cfg/
│           │   └── agent-manifest.csv
│           ├── core/
│           │   └── config.yaml     # BMAD version info
│           ├── custom/
│           │   └── agents/         # Target for provisions
│           └── agent-sidecar/      # Target for sidecars
├── agents/
│   ├── phuong-trang/               # Secretary agent package
│   │   ├── agent.md                # Agent definition with frontmatter
│   │   ├── agent.yaml              # Metadata (version, requires_bmad, author)
│   │   ├── manifest-entry.csv      # Ready-to-append manifest row
│   │   ├── CHANGELOG.md            # Version history
│   │   ├── knowledge/
│   │   │   ├── meeting-protocols.md
│   │   │   └── decision-tracking.md
│   │   └── sidecar/
│   │       ├── memory.md           # Template for persistent memory
│   │       └── context.md          # Template for working context
│   ├── go-dev/                     # Go specialist agent package
│   │   ├── agent.md
│   │   ├── agent.yaml
│   │   ├── manifest-entry.csv
│   │   ├── CHANGELOG.md
│   │   ├── knowledge/
│   │   │   ├── go-idioms.md
│   │   │   ├── testing-patterns.md
│   │   │   └── concurrency.md
│   │   └── sidecar/
│   │       ├── memory.md
│   │       └── context.md
│   └── python-dev/                 # Python specialist agent package
│       ├── agent.md
│       ├── agent.yaml
│       ├── manifest-entry.csv
│       ├── CHANGELOG.md
│       ├── knowledge/
│       │   ├── async-patterns.md
│       │   ├── testing-best-practices.md
│       │   └── packaging.md
│       └── sidecar/
│           ├── memory.md
│           └── context.md
└── references/
    ├── agent-schema.md             # Agent file specifications for contributors
    └── contribution-guide.md       # How to contribute new agents
```

### Architectural Boundaries

#### Script Boundaries

| Script | Responsibility | Inputs | Outputs |
|--------|----------------|--------|---------|
| `validate.py` | Schema + content validation | Agent path, strict flag | ValidationResult |
| `register.py` | Manifest manipulation | Agent metadata, manifest path | Success/Error |
| `init_sidecar.py` | Sidecar directory creation | Agent name, templates | Created paths |
| `provision.py` | Orchestration + rollback | Agent name, CLI flags | Success/Error + rollback |

#### Data Flow

```
User invokes provision.py --agent go-dev
       │
       ▼
┌─────────────────────────────────────────┐
│ provision.py                            │
│   1. Parse CLI args                     │
│   2. Create ProvisionTransaction        │
│   3. Discover BmadContext               │
└─────────────────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────────┐
│ validate.validate_agent(agent_path)     │
│   - Check required files exist          │
│   - Parse and validate frontmatter      │
│   - Check knowledge file sizes          │
│   - Return ValidationResult             │
└─────────────────────────────────────────┘
       │ if valid
       ▼
┌─────────────────────────────────────────┐
│ register.register_agent(metadata)       │
│   - Read current manifest               │
│   - Check for duplicates                │
│   - Backup manifest                     │
│   - Append new row                      │
│   - Record rollback operation           │
└─────────────────────────────────────────┘
       │ if registered
       ▼
┌─────────────────────────────────────────┐
│ init_sidecar.init_sidecar(agent_name)   │
│   - Create sidecar directory            │
│   - Copy/render templates               │
│   - Record rollback operation           │
└─────────────────────────────────────────┘
       │ if any step fails
       ▼
┌─────────────────────────────────────────┐
│ transaction.rollback()                  │
│   - Execute undo operations in reverse  │
│   - Restore manifest from backup        │
│   - Remove created directories          │
└─────────────────────────────────────────┘
```

#### BMAD Ecosystem Integration Points

| Integration Point | Location | Operation |
|-------------------|----------|-----------|
| Agent Manifest | `.bmad/_cfg/agent-manifest.csv` | Append row |
| Agent Storage | `.bmad/custom/agents/{name}/` | Copy agent files |
| Sidecar Storage | `.bmad/agent-sidecar/{name}/` | Create memory/context |
| Config Detection | `.bmad/core/config.yaml` | Read BMAD version |

### Requirements to Structure Mapping

#### FR Category to Location Mapping

| FR Category | Primary Script | Supporting Modules |
|-------------|----------------|-------------------|
| Agent Provisioning (FR1-6) | `provision.py` | `_errors.py`, `_output.py` |
| Agent Validation (FR7-10) | `validate.py` | `_config.py` |
| BMAD Registration (FR11-14) | `register.py` | `_config.py` |
| BMAD Integration (FR15-18) | `init_sidecar.py` | `templates/` |
| Agent Library (FR19-22) | `agents/` | `SKILL.md` |
| User Experience (FR23-27) | `_output.py` | All public scripts |

#### Agent Package Requirements

Each agent package in `agents/` MUST have:

```
agents/{name}/
├── agent.md              # REQUIRED - frontmatter schema
├── agent.yaml            # REQUIRED - metadata
├── manifest-entry.csv    # REQUIRED - pre-formatted row
├── CHANGELOG.md          # OPTIONAL - version history
├── knowledge/            # OPTIONAL - knowledge files
│   └── *.md              # Each file < 500 lines
└── sidecar/              # OPTIONAL - template overrides
    ├── memory.md
    └── context.md
```

### Public API Exports

#### scripts/__init__.py

```python
"""bmad-skills: Agent provisioning for BMAD Framework"""

from .validate import validate_agent, ValidationResult
from .register import register_agent
from .init_sidecar import init_sidecar
from .provision import provision_agent
from ._errors import (
    BmadSkillsError,
    AgentNotFoundError,
    ManifestConflictError,
    SidecarInitError,
    KnowledgeValidationError,
    BmadIncompatibleError,
    PartialProvisionError,
)

__all__ = [
    # Core functions
    'validate_agent',
    'register_agent',
    'init_sidecar',
    'provision_agent',
    # Data classes
    'ValidationResult',
    # Exceptions
    'BmadSkillsError',
    'AgentNotFoundError',
    'ManifestConflictError',
    'SidecarInitError',
    'KnowledgeValidationError',
    'BmadIncompatibleError',
    'PartialProvisionError',
]

__version__ = '1.0.0'
```

### Test Utilities

#### tests/helpers.py

```python
"""Test utilities for bmad-skills"""

from pathlib import Path
from typing import Dict, Set
import shutil
import csv

def create_mock_bmad(tmp_path: Path) -> Path:
    """Create a minimal BMAD structure for testing.

    Returns the path to the mock .bmad directory.
    """
    bmad = tmp_path / '.bmad'
    (bmad / '_cfg').mkdir(parents=True)
    (bmad / 'core').mkdir()
    (bmad / 'custom' / 'agents').mkdir(parents=True)
    (bmad / 'agent-sidecar').mkdir()

    # Create empty manifest with header
    manifest = bmad / '_cfg' / 'agent-manifest.csv'
    with open(manifest, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['name', 'displayName', 'title', 'icon',
                         'role', 'identity', 'communicationStyle',
                         'principles', 'module', 'path'])

    # Create config with version
    config = bmad / 'core' / 'config.yaml'
    config.write_text('version: 6.1.0\n')

    return bmad

def snapshot_directory(path: Path) -> Dict[str, str]:
    """Capture directory state for comparison.

    Returns dict of relative_path -> file_content.
    """
    snapshot = {}
    for file_path in path.rglob('*'):
        if file_path.is_file():
            rel_path = str(file_path.relative_to(path))
            try:
                snapshot[rel_path] = file_path.read_text()
            except UnicodeDecodeError:
                snapshot[rel_path] = '<binary>'
    return snapshot

def assert_manifest_contains(manifest_path: Path, agent_name: str) -> None:
    """Assert agent exists in manifest."""
    with open(manifest_path, newline='') as f:
        reader = csv.DictReader(f)
        names = [row['name'] for row in reader]
    assert agent_name in names, f"Agent '{agent_name}' not found in manifest"

def assert_sidecar_exists(sidecar_dir: Path, agent_name: str) -> None:
    """Assert sidecar directory was created correctly."""
    agent_sidecar = sidecar_dir / agent_name
    assert agent_sidecar.exists(), f"Sidecar dir not found: {agent_sidecar}"
    assert (agent_sidecar / 'memory.md').exists(), "memory.md not found"
    assert (agent_sidecar / 'context.md').exists(), "context.md not found"
```

### Development Workflow

#### Dual-Mode Script Execution

Each public script supports both CLI and import usage:

```python
# validate.py - example pattern

def validate_agent(agent_path: Path, *, strict: bool = False) -> ValidationResult:
    """Validate agent package structure and contents.

    Args:
        agent_path: Path to agent package directory
        strict: If True, treat warnings as errors

    Returns:
        ValidationResult with valid flag, errors, and warnings
    """
    # Implementation...

def main(argv: List[str] = None) -> int:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Validate a BMAD agent package'
    )
    parser.add_argument('agent_path', type=Path, help='Path to agent package')
    parser.add_argument('--strict', action='store_true', help='Treat warnings as errors')

    args = parser.parse_args(argv)
    result = validate_agent(args.agent_path, strict=args.strict)

    # Output formatting...
    return 0 if result.valid else 1

if __name__ == '__main__':
    sys.exit(main())
```

#### Package Execution

```bash
# All equivalent ways to run provision
python scripts/provision.py --agent go-dev
python -m scripts.provision --agent go-dev
python -m scripts --agent go-dev  # via __main__.py
```

## Architecture Validation Results

### Coherence Validation ✅

**Decision Compatibility:**

All architectural decisions work together without conflicts:

| Decision | Compatible With | Status |
|----------|-----------------|--------|
| Python 3.8+ stdlib | dataclasses, pathlib, argparse | ✅ |
| argparse CLI | --dry-run, --force, --strict flags | ✅ |
| dataclasses validation | ValidationResult, AgentMetadata | ✅ |
| Atomic writes | pathlib + shutil | ✅ |
| unittest/pytest | fixtures/ structure | ✅ |
| Direct import pattern | Fast execution, shared state | ✅ |

**Pattern Consistency:**

- Naming: PEP 8 (Python) + kebab-case (CLI) - No conflicts
- Import order: stdlib → internal - Documented and enforceable
- Error handling: E001-E006 taxonomy - Complete coverage
- File I/O: Context managers + atomic writes - Consistent across all scripts

**Structure Alignment:**

- `scripts/` module supports dual-mode execution
- `tests/fixtures/` matches all error scenarios
- `agents/` structure matches validation rules
- `templates/` centralized for reuse

### Requirements Coverage Validation ✅

**Functional Requirements Coverage:**

| FR Category | Architectural Support | Status |
|-------------|----------------------|--------|
| FR1-6: Agent Provisioning | provision.py + ProvisionTransaction | ✅ |
| FR7-10: Agent Validation | validate.py + ValidationResult | ✅ |
| FR11-14: BMAD Registration | register.py + atomic writes | ✅ |
| FR15-18: BMAD Integration | init_sidecar.py + templates | ✅ |
| FR19-22: Agent Library | agents/ + SKILL.md catalog | ✅ |
| FR23-27: User Experience | _output.py + ProgressTree | ✅ |
| FR28-37: Post-MVP | Deferred (documented in PRD) | ⏳ |

**Non-Functional Requirements Coverage:**

| NFR | Architectural Support | Status |
|-----|----------------------|--------|
| Performance (<10s single agent) | Direct import, no subprocess | ✅ |
| Reliability (rollback) | ProvisionTransaction pattern | ✅ |
| Cross-platform | pathlib + shutil abstraction | ✅ |
| Python 3.8+ compatibility | stdlib-only, dataclasses | ✅ |
| Idempotency | Check-before-write pattern | ✅ |

### Implementation Readiness Validation ✅

**Decision Completeness:**

| Component | Documentation | Examples | Status |
|-----------|---------------|----------|--------|
| Exception hierarchy | E001-E006 with messages | Code samples | ✅ |
| Data classes | AgentMetadata, ValidationResult | Full definitions | ✅ |
| CLI interface | All flags documented | Usage examples | ✅ |
| Test fixtures | 7 scenarios | Directory structures | ✅ |
| Public API | `__init__.py` exports | Import patterns | ✅ |

**Structure Completeness:**

All files and directories explicitly defined with purposes.

**Pattern Completeness:**

All potential AI agent conflict points addressed with enforceable patterns.

### CLI Interface Reference

```bash
# Primary Commands
python -m scripts.provision --agent <name>        # Provision single agent
python -m scripts.provision --all                 # Provision all agents
python -m scripts.provision --agent <name> --dry-run   # Preview only
python -m scripts.provision --agent <name> --force     # Overwrite existing
python -m scripts.provision --list                # List available agents

# Validation Commands
python -m scripts.validate <path>                 # Validate agent package
python -m scripts.validate <path> --strict        # Strict validation mode

# Global Flags (applicable to all commands)
--verbose, -v    # Detailed output
--quiet, -q      # Minimal output (errors only)
--help, -h       # Show help
```

### BMAD Version Compatibility

| bmad-skills Version | BMAD Version | Status |
|---------------------|--------------|--------|
| 1.0.x | 6.0.x - 6.1.x | ✅ Supported |
| 1.0.x | < 6.0 | ❌ E005 Error |
| 1.0.x | 7.x+ | ⚠️ Untested |

### Quality Gates

**Pre-Commit:**

- All unit tests pass (`python -m pytest tests/`)
- No type errors (`mypy --strict scripts/`)
- Import order correct (`isort --check scripts/`)
- Code formatted (`black --check scripts/`)

**Pre-Release:**

- Integration tests pass with `mock_bmad/` fixture
- Idempotency tests pass (provision twice → same state)
- All error paths covered (E001-E006)
- Cross-platform validation (macOS, Linux, Windows)

**Test Coverage Requirements:**

| Category | Minimum Coverage |
|----------|------------------|
| Unit tests | 80% line coverage |
| Error paths | 100% (all E001-E006) |
| Integration | All user journeys |

### Architecture Completeness Checklist

**✅ Requirements Analysis**

- [x] Project context thoroughly analyzed
- [x] Scale and complexity assessed (Low-Medium CLI tool)
- [x] Technical constraints identified (Python 3.8+ stdlib)
- [x] Cross-cutting concerns mapped (7 concerns)

**✅ Architectural Decisions**

- [x] Critical decisions documented with rationale
- [x] Technology stack fully specified (Python stdlib)
- [x] Integration patterns defined (direct import)
- [x] Performance considerations addressed (<10s)

**✅ Implementation Patterns**

- [x] Naming conventions established (PEP 8 + CLI kebab-case)
- [x] Structure patterns defined (underscore prefix for internal)
- [x] Communication patterns specified (dataclasses)
- [x] Process patterns documented (accumulate errors, atomic writes)

**✅ Project Structure**

- [x] Complete directory structure defined
- [x] Component boundaries established
- [x] Integration points mapped
- [x] Requirements to structure mapping complete

### Architecture Readiness Assessment

**Overall Status:** ✅ READY FOR IMPLEMENTATION

**Confidence Level:** HIGH

Based on:
- Complete requirements coverage for MVP
- Comprehensive patterns preventing AI agent conflicts
- Clear examples for all major patterns
- Explicit test strategy with real fixtures

**Key Strengths:**

1. **Stdlib-only constraint** ensures portability and simplicity
2. **Transaction pattern** provides reliable rollback
3. **Explicit error taxonomy** enables actionable error messages
4. **Dual-mode scripts** support both CLI and programmatic usage
5. **Comprehensive test fixtures** cover all error scenarios

**Areas for Future Enhancement (Post-MVP):**

1. PyPI packaging (`setup.py` / `pyproject.toml`)
2. Shell completion (argcomplete integration)
3. Configuration file support (`.bmad-skills.yaml`)
4. Agent pack support (FR28-30)
5. Community contribution workflow (FR31-33)

### Implementation Handoff

**AI Agent Guidelines:**

1. Follow all architectural decisions exactly as documented
2. Use implementation patterns consistently across all components
3. Respect project structure and boundaries
4. Refer to this document for all architectural questions
5. Implement in dependency order: `_errors.py` → `_config.py` → `_output.py` → `validate.py` → `register.py` → `init_sidecar.py` → `provision.py`

**First Implementation Priority:**

1. Create project directory structure
2. Implement `scripts/_errors.py` (exception hierarchy)
3. Implement `scripts/_config.py` (BmadContext)
4. Create test fixtures in `tests/fixtures/`
5. Implement `scripts/validate.py` with tests

## Architecture Completion Summary

### Workflow Completion

**Architecture Decision Workflow:** COMPLETED ✅
**Total Steps Completed:** 8
**Date Completed:** 2025-12-09
**Document Location:** docs/architecture.md

### Final Architecture Deliverables

**📋 Complete Architecture Document**

- All architectural decisions documented with specific versions
- Implementation patterns ensuring AI agent consistency
- Complete project structure with all files and directories
- Requirements to architecture mapping
- Validation confirming coherence and completeness

**🏗️ Implementation Ready Foundation**

- 9 core architectural decisions made
- 8 implementation pattern categories defined
- 4 public scripts + 3 internal modules specified
- 37 functional requirements supported (MVP: FR1-27)

**📚 AI Agent Implementation Guide**

- Technology stack: Python 3.8+ stdlib-only
- Consistency rules: PEP 8 + kebab-case CLI + E001-E006 error taxonomy
- Project structure with clear boundaries
- Integration patterns: Direct import, atomic writes, transaction rollback

### Implementation Handoff

**For AI Agents:**
This architecture document is your complete guide for implementing bmad-skills. Follow all decisions, patterns, and structures exactly as documented.

**Development Sequence:**

1. Create project directory structure at `.claude/skills/bmad-skills/`
2. Implement internal modules: `_errors.py` → `_config.py` → `_output.py`
3. Create test fixtures: `valid_agent/`, `minimal_valid/`, `missing_yaml/`, etc.
4. Build public scripts in order: `validate.py` → `register.py` → `init_sidecar.py` → `provision.py`
5. Create agent packages: `phuong-trang/`, `go-dev/`, `python-dev/`
6. Write `SKILL.md` with agent catalog
7. Validate all patterns and run complete test suite

### Quality Assurance Checklist

**✅ Architecture Coherence**

- [x] All decisions work together without conflicts
- [x] Technology choices are compatible (Python 3.8+ stdlib)
- [x] Patterns support the architectural decisions
- [x] Structure aligns with all choices

**✅ Requirements Coverage**

- [x] All functional requirements FR1-27 are supported
- [x] All non-functional requirements are addressed
- [x] Cross-cutting concerns are handled (7 concerns mapped)
- [x] Integration points are defined (4 BMAD ecosystem points)

**✅ Implementation Readiness**

- [x] Decisions are specific and actionable
- [x] Patterns prevent agent conflicts
- [x] Structure is complete and unambiguous
- [x] Examples are provided for clarity

### Project Success Factors

**🎯 Clear Decision Framework**
Every technology choice was made collaboratively with clear rationale, ensuring all stakeholders understand the architectural direction.

**🔧 Consistency Guarantee**
Implementation patterns and rules ensure that multiple AI agents will produce compatible, consistent code that works together seamlessly.

**📋 Complete Coverage**
All project requirements are architecturally supported, with clear mapping from business needs to technical implementation.

**🏗️ Solid Foundation**
Python stdlib-only approach with direct import pattern provides a production-ready foundation following current best practices.

---

**Architecture Status:** READY FOR IMPLEMENTATION ✅

**Next Phase:** Begin implementation using the architectural decisions and patterns documented herein.

**Document Maintenance:** Update this architecture when major technical decisions are made during implementation.

