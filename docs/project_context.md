---
project_name: 'microai-skills'
user_name: 'Đại ca Tài'
date: '2025-12-09'
sections_completed: ['technology_stack', 'language_rules', 'process_patterns', 'testing_rules', 'anti_patterns']
status: 'complete'
---

# Project Context for AI Agents

_This file contains critical rules and patterns that AI agents must follow when implementing code in this project. Focus on unobvious details that agents might otherwise miss._

---

## Technology Stack & Versions

| Technology | Version | Notes |
|------------|---------|-------|
| Python | 3.8+ | Minimum version, supports dataclasses |
| Dependencies | stdlib only | NO external packages for MVP |
| BMAD Framework | 6.0-6.1 | Target integration versions |

**Stdlib Modules Used:**
- `dataclasses` - Schema validation
- `argparse` - CLI framework
- `pathlib` - Cross-platform paths
- `shutil` - File operations
- `csv` - Manifest handling
- `typing` - Type hints (3.8 compatible syntax)

**Python 3.8 Compatibility Rules:**
- Use `List[str]` not `list[str]`
- Use `Dict[str, Any]` not `dict[str, Any]`
- Use `Optional[X]` not `X | None`
- Use `Union[A, B]` not `A | B`
- NO walrus operator `:=`
- NO `match/case` statements
- Use `from __future__ import annotations` for forward references

**Critical Encoding Rule:**
- ALWAYS use `encoding='utf-8'` in all `open()` calls
- Windows defaults to cp1252 - explicit UTF-8 prevents cross-platform bugs

**YAML Handling Note:**
- `yaml` is NOT stdlib - PyYAML would break stdlib-only constraint
- Parse YAML frontmatter via string operations or allow PyYAML as sole exception
- Document decision in architecture before implementation

**Test Framework:**
- `unittest` (stdlib) - primary, must always work
- `pytest` - optional dev dependency, also supported

---

## Critical Implementation Rules

### Python Language Rules

**Import Order (Mandatory):**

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
from ._errors import AgentNotFoundError
```

**Relative vs Absolute Imports:**
- Within `scripts/` package: use relative (`from ._errors import ...`)
- From tests or external code: use absolute (`from scripts._errors import ...`)

**Module Naming:**
- Public modules: `snake_case.py` (e.g., `validate.py`)
- Internal modules: `_underscore_prefix.py` (e.g., `_errors.py`)
- NEVER use `errors.py` without underscore for internal modules

**Function & Class Naming:**
- Functions: `snake_case`, verb-first (`validate_agent()`)
- Classes: `PascalCase` (`ValidationResult`)
- Constants: `SCREAMING_SNAKE_CASE` (`MAX_KNOWLEDGE_LINES = 500`)
- Private methods: `_single_underscore` (`_parse_frontmatter()`)

**Dual Execution Pattern (ALL public scripts):**

```python
def main(argv: List[str] = None) -> int:
    """CLI entry point. Returns exit code."""
    # ... implementation
    return 0  # Success

if __name__ == '__main__':
    sys.exit(main())
```

- `main()` MUST return int exit code (0=success, 1+=failure)
- Every public function MUST have docstring

**Exception Hierarchy Pattern:**

```python
class BmadSkillsError(Exception):
    code: str = 'E000'  # CLASS attribute

class AgentNotFoundError(BmadSkillsError):
    code = 'E001'  # Override at class level

    def __init__(self, agent_name: str, available: List[str]):
        self.agent_name = agent_name
        self.available = available
        super().__init__(str(self))

    def __str__(self) -> str:
        return (
            f"E001: Agent '{self.agent_name}' not found.\n"
            f"Available: {', '.join(self.available)}\n"
            f"Hint: Check spelling or run with --list"
        )
```

**File I/O Pattern (MANDATORY):**

```python
# ✅ ALWAYS use context managers + encoding
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# ❌ NEVER do this
f = open(path)
content = f.read()
f.close()
```

---

### Process Patterns

**Validation Pattern (NEVER fail-fast):**

```python
def validate_agent(path: Path) -> ValidationResult:
    errors = []
    warnings = []

    # Check ALL requirements, accumulate issues
    if not (path / 'agent.md').exists():
        errors.append('Missing required agent.md')
    if not (path / 'agent.yaml').exists():
        errors.append('Missing required agent.yaml')
    # Continue checking ALL items...

    return ValidationResult(valid=len(errors) == 0, errors=errors)
```

- MUST accumulate ALL errors before returning
- NEVER raise exception on first error
- Return complete list so user can fix everything at once

**Atomic Write Pattern (MANDATORY for manifests):**

```python
def safe_write_manifest(manifest_path: Path, rows: List[Dict]) -> None:
    tmp_path = manifest_path.with_suffix('.csv.tmp')
    backup_path = manifest_path.with_suffix('.csv.backup')

    # 1. Write to temp file first
    # CRITICAL: newline='' prevents Windows double-spacing
    with open(tmp_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=MANIFEST_COLUMNS,
                                quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(rows)

    # 2. Backup existing
    if manifest_path.exists():
        shutil.copy2(manifest_path, backup_path)

    # 3. Atomic rename
    tmp_path.rename(manifest_path)
```

**Rollback Pattern (record BEFORE mutating):**

```python
# ✅ CORRECT ORDER - record undo FIRST
transaction.record(lambda: shutil.rmtree(sidecar_path))
sidecar_path.mkdir(parents=True)

# ❌ WRONG - crash between these = no rollback
sidecar_path.mkdir(parents=True)
transaction.record(lambda: shutil.rmtree(sidecar_path))  # Too late!
```

**Dry-Run Behavior:**

- `--dry-run` must print exactly what WOULD happen
- ZERO filesystem changes - no files created, modified, or deleted
- Exit code 0 if dry-run would succeed

---

### Testing Rules

**Test Naming Convention:**

```
test_<function>_<scenario>_<expected>
```

Examples: `test_validate_agent_missing_yaml_returns_error`

**Idempotency Test (REQUIRED):**

```python
def test_provision_idempotent():
    result1 = provision_agent('go-dev')
    state1 = snapshot_directory(bmad_root)

    result2 = provision_agent('go-dev', force=True)
    state2 = snapshot_directory(bmad_root)

    assert state1 == state2  # Identical state
```

**Test Isolation Rules:**

- Use `tmp_path` fixture - NEVER touch real `.bmad/`
- Each test creates its own `mock_bmad/` structure
- Tests must clean up - no artifacts left behind
- Use `fixtures/` for realistic agent package samples

**Assertion Pattern (specific over general):**

```python
# ✅ Correct - specific
assert result.errors == ['Missing required agent.yaml']
assert error.code == 'E001'

# ❌ Wrong - too vague
assert not result.valid
```

---

### Critical Anti-Patterns (REJECT THESE)

| Anti-Pattern | Correct Pattern |
|--------------|-----------------|
| `f = open(); f.close()` | `with open() as f:` |
| `open(path, 'w')` for CSV | `open(path, 'w', newline='')` |
| Fail-fast validation | Accumulate all errors |
| Error without hint | Include `Hint:` or `Try:` |
| Direct manifest write | Atomic temp + rename |
| Operation before record | Record undo FIRST |
| Tests in real `.bmad/` | Use `tmp_path` fixture |
| Generic assertions | Specific value checks |

---

### Error Code Reference

| Code | Meaning | When Raised |
|------|---------|-------------|
| E001 | Agent not found | Invalid agent name |
| E002 | Manifest conflict | Duplicate agent |
| E003 | Sidecar init failure | Cannot create dir |
| E004 | Knowledge validation | File >500 lines |
| E005 | BMAD incompatible | Version mismatch |
| E006 | Partial provision | Rollback triggered |

---

_Generated: 2025-12-09 | Project: bmad-skills_

