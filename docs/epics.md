---
stepsCompleted: [1]
inputDocuments:
  - 'docs/prd.md'
  - 'docs/architecture.md'
project_name: 'bmad-skills'
user_name: 'Đại ca Tài'
date: '2025-12-09'
---

# bmad-skills - Epic Breakdown

## Overview

This document provides the complete epic and story breakdown for bmad-skills, decomposing the requirements from the PRD and Architecture into implementable stories organized by user value.

## Requirements Inventory

### Functional Requirements

**Agent Provisioning (FR1-FR6):**
- FR1: User can provision a single agent by name
- FR2: User can provision all available agents
- FR3: User can preview actions without changes (dry-run)
- FR4: User can force overwrite existing agent
- FR5: System detects and warns about name conflicts
- FR6: System rollbacks on provision failure

**Agent Validation (FR7-FR10):**
- FR7: Validate agent package structure against schema
- FR8: Validate knowledge files < 500 lines
- FR9: Validate manifest-entry.csv format
- FR10: User can run validation independently

**BMAD Registration (FR11-FR14):**
- FR11: Register agent entry in manifest
- FR12: Backup manifest before modification
- FR13: Detect duplicate agent names
- FR14: Initialize sidecar memory structure

**BMAD Integration (FR15-FR18):**
- FR15: Agent participates in party-mode automatically
- FR16: Agent invocable via slash command
- FR17: Agent accesses knowledge base files
- FR18: Agent reads/writes sidecar memory

**Agent Library (FR19-FR22):**
- FR19: View available agents with descriptions
- FR20: Agent package includes definition, knowledge, sidecar
- FR21: Agent package includes metadata (version, requires-bmad)
- FR22: Agent package includes changelog

**User Experience (FR23-FR27):**
- FR23: Progress indicators during provisioning
- FR24: Clear error messages with resolution steps
- FR25: Comprehensive help with examples
- FR26: Verbose mode for detailed logging
- FR27: Quiet mode for minimal output

**Post-MVP (FR28-FR37):**
- FR28-29: Agent Packs
- FR30-32: Contribution scaffolding
- FR33-37: Maintenance commands

### Non-Functional Requirements

**Performance:**
- NFR1: Single agent < 10 seconds
- NFR2: Full pack < 30 seconds
- NFR3: Validation < 2 seconds
- NFR4: Dry-run adds < 1 second overhead

**Reliability:**
- NFR5: Idempotent operations
- NFR6: Graceful failure recovery with rollback
- NFR7: Manifest backup before modification
- NFR8: Atomic operations (no partial state)

**Integration:**
- NFR9: Immediate party-mode availability
- NFR10: Same-session slash command resolution
- NFR11: BMAD manifest CSV format compliance
- NFR12: Sidecar structure matches BMAD conventions

**Maintainability:**
- NFR13: Knowledge files < 500 lines
- NFR14: Self-contained agent packages
- NFR15: Comprehensive --help
- NFR16: Actionable error messages

**Security:**
- NFR17: Scoped to .bmad/ directory only
- NFR18: Protected backup files
- NFR19: Safe failure (no partial writes)

**Compatibility:**
- NFR20: BMAD v6.x+
- NFR21: Agent declares minimum BMAD version
- NFR22: Cross-platform (macOS, Linux, Windows, Python 3.8+)

### Additional Requirements (from Architecture)

**AR1**: Direct import pattern - provision.py imports validate, register, init_sidecar as modules
**AR2**: Transaction pattern - ProvisionTransaction class with rollback capability
**AR3**: Exception hierarchy - BmadSkillsError with E001-E006 codes
**AR4**: Atomic write pattern - temp file + rename for manifest safety
**AR5**: Context managers for all file I/O
**AR6**: Accumulate errors pattern - never fail-fast, report all issues
**AR7**: Underscore prefix for internal modules (_errors.py, _config.py, _output.py)
**AR8**: Python 3.8+ stdlib-only (no external dependencies)
**AR9**: dataclasses for schema validation (AgentMetadata, ValidationResult)
**AR10**: PEP 8 naming + kebab-case CLI flags

### FR Coverage Map

| Epic | Stories | FRs Covered | NFRs Addressed |
|------|---------|-------------|----------------|
| Epic 1: Foundation | 1.1-1.4 | - | AR1-AR10, NFR22 |
| Epic 2: Validation | 2.1-2.4 | FR7-FR10 | NFR3, NFR13 |
| Epic 3: Registration | 3.1-3.4 | FR11-FR14 | NFR7-8, NFR11-12 |
| Epic 4: Provisioning | 4.1-4.5 | FR1-FR6 | NFR1-2, NFR5-6, NFR8 |
| Epic 5: CLI UX | 5.1-5.4 | FR23-FR27 | NFR15-16 |
| Epic 6: Agent Packages | 6.1-6.4 | FR19-FR22, FR15-FR18 | NFR9-10, NFR14 |
| Epic 7: Integration Testing | 7.1-7.3 | FR15-FR18 | NFR9-10 |

## Epic List

1. **Epic 1: Foundation Infrastructure** - Core modules enabling all scripts
2. **Epic 2: Agent Validation System** - Schema and content validation
3. **Epic 3: BMAD Registration System** - Manifest and sidecar management
4. **Epic 4: Provisioning Orchestration** - Main workflow with rollback
5. **Epic 5: CLI User Experience** - Output formatting and help
6. **Epic 6: Agent Package Library** - Three MVP agents with knowledge
7. **Epic 7: Integration & Smoke Testing** - End-to-end validation

---

## Epic 1: Foundation Infrastructure

**Goal:** Establish the core modules that all scripts depend on, ensuring consistent patterns across the codebase.

**Dependencies:** None (first epic)
**Enables:** All other epics

### Story 1.1: Exception Hierarchy Module

As a developer,
I want a consistent exception hierarchy with error codes,
So that all scripts report errors in a standardized, actionable format.

**Acceptance Criteria:**

**Given** a script encounters an error condition
**When** it raises a BmadSkillsError subclass
**Then** the exception includes error code (E001-E006)
**And** the message includes actionable suggestion
**And** the exception can be caught by parent class

**Technical Notes:**
- File: `scripts/_errors.py`
- Classes: BmadSkillsError, AgentNotFoundError (E001), ManifestConflictError (E002), SidecarInitError (E003), KnowledgeValidationError (E004), BmadIncompatibleError (E005), PartialProvisionError (E006)
- Each exception must have `code` class attribute and `__str__` with suggestion

**Covers:** AR3

---

### Story 1.2: Configuration and Context Module

As a developer,
I want a centralized module for path resolution and BMAD detection,
So that all scripts consistently find BMAD and skill paths.

**Acceptance Criteria:**

**Given** scripts need to locate BMAD directories
**When** BmadContext.discover() is called
**Then** it returns context with skill_root, bmad_root, agents_dir, manifest_path, sidecar_dir
**And** discovery works from any subdirectory in the project
**And** appropriate exception is raised if BMAD not found

**Technical Notes:**
- File: `scripts/_config.py`
- Class: BmadContext with discover() classmethod
- Discovery: Find SKILL.md → skill_root, walk up for .bmad/ → bmad_root

**Covers:** AR1, AR7

---

### Story 1.3: CLI Output Formatting Module

As a developer,
I want shared output formatting utilities,
So that all scripts have consistent progress indicators and color output.

**Acceptance Criteria:**

**Given** a script needs to display progress
**When** it uses ProgressTree class
**Then** output shows tree-style progress with emoji (✅ ❌)
**And** colors use ANSI 16 for cross-platform compatibility
**And** NO_COLOR environment variable is respected

**Technical Notes:**
- File: `scripts/_output.py`
- Classes: ProgressTree, Colors
- Color codes: Green (32m), Red (31m), Yellow (33m), Cyan (36m)

**Covers:** AR7, FR23

---

### Story 1.4: Package and Entry Point Setup

As a developer,
I want proper Python package structure,
So that scripts can be run as modules and import each other.

**Acceptance Criteria:**

**Given** the scripts/ directory exists
**When** user runs `python -m scripts.provision`
**Then** provision.py main() is executed
**And** internal modules can be imported with `from ._errors import ...`
**And** public API is exported from `__init__.py`

**Technical Notes:**
- Files: `scripts/__init__.py`, `scripts/__main__.py`, `scripts/py.typed`
- `__init__.py` exports public API (validate_agent, register_agent, etc.)
- `__main__.py` delegates to provision.main()

**Covers:** AR1, AR7, NFR22

---

## Epic 2: Agent Validation System

**Goal:** Validate agent packages before provisioning to catch errors early and provide actionable feedback.

**Dependencies:** Epic 1 (Foundation)
**Enables:** Epic 4 (Provisioning)

### Story 2.1: Required Files Validation

As a user,
I want validation to check all required agent files exist,
So that I know immediately if an agent package is incomplete.

**Acceptance Criteria:**

**Given** an agent package path
**When** validate_agent() is called
**Then** it checks for agent.md, agent.yaml, manifest-entry.csv
**And** all missing files are reported (accumulate, not fail-fast)
**And** ValidationResult contains list of all errors

**Technical Notes:**
- File: `scripts/validate.py`
- Function: validate_agent(path: Path, strict: bool = False) -> ValidationResult
- Pattern: Accumulate all errors, never fail-fast (AR6)

**Covers:** FR7, FR10, AR6

---

### Story 2.2: Schema Validation

As a user,
I want validation to check agent.md frontmatter and agent.yaml schema,
So that malformed metadata is caught before provisioning.

**Acceptance Criteria:**

**Given** agent.md and agent.yaml files exist
**When** validation runs
**Then** YAML frontmatter is parsed and validated
**And** required fields are checked (name, displayName, title, icon, role, identity, communicationStyle, principles)
**And** agent.yaml required fields are checked (version, requires_bmad, author, created, updated)
**And** schema errors are accumulated with specific field names

**Technical Notes:**
- Use yaml.safe_load() for parsing
- Use dataclasses for AgentMetadata validation (AR9)
- Parse YAML frontmatter between `---` delimiters

**Covers:** FR7, FR9, AR9

---

### Story 2.3: Knowledge File Validation

As a user,
I want validation to check knowledge files are within size limits,
So that progressive disclosure principles are maintained.

**Acceptance Criteria:**

**Given** agent has knowledge/ folder
**When** validation runs
**Then** each .md file is checked for line count
**And** files > 500 lines are flagged
**And** in lenient mode: warning; in strict mode: error

**Technical Notes:**
- Use `file.read_text().splitlines()` for line count
- Respect --strict flag for warning vs error
- Knowledge folder is optional (warn if missing in strict mode)

**Covers:** FR8, NFR13

---

### Story 2.4: Standalone Validation CLI

As a user,
I want to run validation independently before provisioning,
So that I can verify agent packages are correct.

**Acceptance Criteria:**

**Given** user runs `python -m scripts.validate <path>`
**When** validation completes
**Then** exit code 0 if valid, 1 if errors
**And** errors and warnings are printed with clear formatting
**And** --strict flag treats warnings as errors
**And** --help shows usage with examples

**Technical Notes:**
- Dual-mode: CLI (argparse) + importable function
- Output uses _output.py formatting

**Covers:** FR10, FR25, NFR3

---

## Epic 3: BMAD Registration System

**Goal:** Safely register agents in BMAD manifest and initialize sidecar memory.

**Dependencies:** Epic 1 (Foundation), Epic 2 (Validation output)
**Enables:** Epic 4 (Provisioning)

### Story 3.1: Manifest Reading and Parsing

As a developer,
I want to read and parse the BMAD agent manifest,
So that I can check for duplicates and append new entries.

**Acceptance Criteria:**

**Given** agent-manifest.csv exists
**When** read_manifest() is called
**Then** CSV is parsed with correct column handling
**And** UTF-8 encoding with BOM is handled
**And** existing agent names are extractable for duplicate check

**Technical Notes:**
- File: `scripts/register.py`
- Use csv.DictReader with proper encoding
- Handle newline='' for cross-platform (project_context.md rule)

**Covers:** FR13, NFR11

---

### Story 3.2: Manifest Backup and Atomic Write

As a user,
I want manifest modifications to be safe,
So that corruption or failure doesn't lose my existing registrations.

**Acceptance Criteria:**

**Given** manifest modification is needed
**When** register_agent() writes to manifest
**Then** existing manifest is backed up to .csv.backup
**And** new content is written to .csv.tmp first
**And** atomic rename replaces original only on success
**And** backup is preserved for recovery

**Technical Notes:**
- Pattern: temp file + rename (AR4)
- Use shutil.copy2 for backup
- Use QUOTE_ALL for CSV fields

**Covers:** FR12, NFR7, NFR8, AR4

---

### Story 3.3: Agent Registration

As a user,
I want to register a new agent in the manifest,
So that BMAD can discover and use the agent.

**Acceptance Criteria:**

**Given** validated agent metadata
**When** register_agent() is called
**Then** agent's manifest-entry.csv row is appended to main manifest
**And** duplicate names are detected and raise ManifestConflictError
**And** operation returns rollback function for transaction

**Technical Notes:**
- Read manifest-entry.csv from agent package
- Append row to manifest
- Return undo function: restore from backup

**Covers:** FR11, FR13, AR2

---

### Story 3.4: Sidecar Initialization

As a user,
I want agent's sidecar memory folder created,
So that the agent can persist context across sessions.

**Acceptance Criteria:**

**Given** agent is being provisioned
**When** init_sidecar() is called
**Then** folder created at .bmad/agent-sidecar/[agent-name]/
**And** memory.md and context.md are created from templates
**And** templates have agent name and timestamp substituted
**And** operation returns rollback function (delete folder)

**Technical Notes:**
- File: `scripts/init_sidecar.py`
- Templates in scripts/templates/memory.md.template, context.md.template
- Use string.Template for substitution

**Covers:** FR14, NFR12, AR2

---

## Epic 4: Provisioning Orchestration

**Goal:** Orchestrate the complete provision workflow with transaction support and rollback.

**Dependencies:** Epic 1, 2, 3
**Enables:** Epic 6 (Agent testing), Epic 7 (Integration)

### Story 4.1: Transaction Pattern Implementation

As a developer,
I want a transaction class to track operations,
So that failures can trigger complete rollback.

**Acceptance Criteria:**

**Given** a provision operation starts
**When** ProvisionTransaction is created
**Then** operations can be recorded with undo functions
**And** rollback() executes undos in reverse order
**And** clear() removes recorded operations on success
**And** rollback errors are logged but don't stop rollback

**Technical Notes:**
- Class: ProvisionTransaction
- Methods: record(undo_fn), rollback(), clear()
- Pattern: Record undo BEFORE executing operation (AR2)

**Covers:** FR6, NFR6, AR2

---

### Story 4.2: Single Agent Provisioning

As a user,
I want to provision a single agent by name,
So that I can add specific agents to my BMAD setup.

**Acceptance Criteria:**

**Given** user runs `provision.py --agent go-dev`
**When** provisioning executes
**Then** agent is validated, files copied, registered, sidecar initialized
**And** progress is shown for each step
**And** success message includes next steps (party-mode, slash command)
**And** failure at any step triggers rollback

**Technical Notes:**
- File: `scripts/provision.py`
- Sequence: validate → copy files → register → init_sidecar
- Copy to: .bmad/custom/agents/[agent-name]/

**Covers:** FR1, NFR1, NFR5

---

### Story 4.3: All Agents Provisioning

As a user,
I want to provision all available agents at once,
So that I can quickly set up my full agent library.

**Acceptance Criteria:**

**Given** user runs `provision.py --all`
**When** provisioning executes
**Then** all agents in library are provisioned
**And** each agent shows individual progress
**And** summary shows total success/failure count
**And** partial failure still provisions successful agents

**Technical Notes:**
- List agents from skill agents/ folder
- Continue on individual failures (log and report)
- Final summary includes which succeeded/failed

**Covers:** FR2, NFR2

---

### Story 4.4: Dry-Run Mode

As a user,
I want to preview provisioning without changes,
So that I can verify what will happen before committing.

**Acceptance Criteria:**

**Given** user runs `provision.py --agent go-dev --dry-run`
**When** dry-run executes
**Then** all validations run
**And** planned file operations are listed
**And** no files are modified
**And** clear message indicates dry-run mode

**Technical Notes:**
- Flag: --dry-run
- Skip actual file operations
- Output: "Would copy...", "Would register...", etc.

**Covers:** FR3, NFR4

---

### Story 4.5: Force Overwrite Mode

As a user,
I want to force overwrite an existing agent,
So that I can update to newer versions.

**Acceptance Criteria:**

**Given** agent already exists in manifest
**When** user runs `provision.py --agent go-dev --force`
**Then** existing agent is backed up
**And** new agent replaces existing
**And** manifest entry is updated (not duplicated)
**And** sidecar is preserved (only template files updated)

**Technical Notes:**
- Flag: --force
- Without --force: ManifestConflictError with options
- Backup existing to .backup before overwrite

**Covers:** FR4, FR5

---

## Epic 5: CLI User Experience

**Goal:** Provide excellent command-line experience with clear feedback and comprehensive help.

**Dependencies:** Epic 1, Epic 4
**Enables:** User adoption

### Story 5.1: Progress Indicators

As a user,
I want visual feedback during provisioning,
So that I know what's happening and can see progress.

**Acceptance Criteria:**

**Given** a multi-step operation runs
**When** each step completes
**Then** tree-style progress is shown (├──, └──)
**And** success/failure emoji indicates status (✅ ❌)
**And** final summary shows overall result

**Technical Notes:**
- Use ProgressTree from _output.py
- Format from architecture: 🚀 Provisioning..., ├── Step... ✅

**Covers:** FR23

---

### Story 5.2: Error Messages with Suggestions

As a user,
I want clear error messages with resolution steps,
So that I can fix problems without searching documentation.

**Acceptance Criteria:**

**Given** an error occurs
**When** error is displayed
**Then** error code is shown (E001-E006)
**And** human-readable description is included
**And** actionable suggestion is provided (Hint:, Try:)
**And** available options are listed if applicable

**Technical Notes:**
- Format: "E001: Agent 'x' not found.\nAvailable: ...\nHint: ..."
- Use exception __str__ methods

**Covers:** FR24, NFR16

---

### Story 5.3: Comprehensive Help

As a user,
I want helpful --help output with examples,
So that I can learn how to use each script quickly.

**Acceptance Criteria:**

**Given** user runs `provision.py --help`
**When** help is displayed
**Then** all flags are documented
**And** examples section shows common use cases
**And** flag descriptions are concise but complete

**Technical Notes:**
- Use argparse with epilog for examples
- Examples from PRD: provision single, all, dry-run, force

**Covers:** FR25, NFR15

---

### Story 5.4: Verbose and Quiet Modes

As a user,
I want to control output verbosity,
So that I can get detailed logs or minimal output as needed.

**Acceptance Criteria:**

**Given** user specifies verbosity flag
**When** --verbose is used
**Then** detailed step-by-step logging is shown
**When** --quiet is used
**Then** only errors are shown (exit code for success)

**Technical Notes:**
- Flags: --verbose/-v, --quiet/-q
- Mutually exclusive
- Default: normal progress output

**Covers:** FR26, FR27

---

## Epic 6: Agent Package Library

**Goal:** Create the three MVP agents with complete knowledge bases and proper structure.

**Dependencies:** Epic 2 (validation passes), Epic 3 (registration works)
**Enables:** Epic 7 (integration testing)

### Story 6.1: Phương Trang Secretary Agent

As a party-mode user,
I want a secretary agent,
So that meetings are documented and decisions are tracked.

**Acceptance Criteria:**

**Given** Phương Trang is provisioned
**When** participating in party-mode
**Then** agent has personality: organized, attentive, bilingual (Vi/En)
**And** knowledge includes meeting protocols, decision tracking, summary templates
**And** sidecar has memory.md and context.md templates

**Technical Notes:**
- Location: agents/phuong-trang/
- Files: agent.md, agent.yaml, manifest-entry.csv, CHANGELOG.md
- Knowledge: meeting-protocols.md, decision-tracking.md

**Covers:** FR15-FR22

---

### Story 6.2: Go Dev Specialist Agent

As a Go developer,
I want a Go language specialist agent,
So that code follows Go idioms and best practices.

**Acceptance Criteria:**

**Given** Go Dev is provisioned
**When** consulted about Go code
**Then** agent responds with idiomatic Go patterns
**And** knowledge includes idioms, testing patterns, concurrency, project structure
**And** each knowledge file < 500 lines

**Technical Notes:**
- Location: agents/go-dev/
- Knowledge: go-idioms.md, testing-patterns.md, concurrency.md

**Covers:** FR15-FR22, NFR13

---

### Story 6.3: Python Dev Specialist Agent

As a Python developer,
I want a Python language specialist agent,
So that code follows modern Python best practices.

**Acceptance Criteria:**

**Given** Python Dev is provisioned
**When** consulted about Python code
**Then** agent responds with modern Python patterns
**And** knowledge includes async patterns, testing, packaging
**And** each knowledge file < 500 lines

**Technical Notes:**
- Location: agents/python-dev/
- Knowledge: async-patterns.md, testing-best-practices.md, packaging.md

**Covers:** FR15-FR22, NFR13

---

### Story 6.4: Reference Documentation

As a contributor or power user,
I want documentation about agent structure,
So that I can understand, customize, or contribute agents.

**Acceptance Criteria:**

**Given** user looks in references/
**When** reading agent-schema.md
**Then** all required and optional files are documented
**And** frontmatter schema is specified
**And** examples are provided

**Technical Notes:**
- Files: references/agent-schema.md, references/contribution-guide.md
- Schema from architecture document

**Covers:** FR19, NFR14

---

## Epic 7: Integration & Smoke Testing

**Goal:** Validate complete end-to-end functionality and BMAD integration.

**Dependencies:** All previous epics
**Enables:** Release confidence

### Story 7.1: Test Fixtures Setup

As a developer,
I want comprehensive test fixtures,
So that all scenarios can be tested reliably.

**Acceptance Criteria:**

**Given** test suite runs
**When** fixtures are loaded
**Then** valid_agent/ has complete valid package
**And** minimal_valid/ has minimum required files
**And** missing_yaml/, missing_manifest/ test error paths
**And** invalid_frontmatter/ tests schema validation
**And** over_500_lines/ tests knowledge limits
**And** mock_bmad/ simulates BMAD environment

**Technical Notes:**
- Location: tests/fixtures/
- Per architecture document structure

**Covers:** AR test patterns

---

### Story 7.2: Unit Test Suite

As a developer,
I want unit tests for each script,
So that individual components are verified.

**Acceptance Criteria:**

**Given** test suite runs
**When** pytest executes
**Then** validate.py has coverage for all error paths
**And** register.py has coverage for backup, conflict, success
**And** init_sidecar.py has coverage for creation, rollback
**And** provision.py has integration coverage

**Technical Notes:**
- Files: test_validate.py, test_register.py, test_init_sidecar.py, test_provision.py
- Naming: test_<function>_<scenario>_<expected>

**Covers:** NFR5-8

---

### Story 7.3: BMAD Integration Smoke Test

As a user,
I want confidence that provisioned agents work with BMAD,
So that I know the integration is complete.

**Acceptance Criteria:**

**Given** agent is provisioned in real BMAD environment
**When** party-mode is invoked
**Then** agent appears in participant roster
**When** slash command is used
**Then** agent responds correctly
**When** agent accesses sidecar
**Then** memory persists across sessions

**Technical Notes:**
- Manual verification checklist
- Can be automated in CI with mock BMAD

**Covers:** FR15-FR18, NFR9-10

---

## Implementation Priority Order

Based on dependencies and value delivery:

1. **Epic 1: Foundation** (Stories 1.1-1.4) - Required by all
2. **Epic 2: Validation** (Stories 2.1-2.4) - Required by provision
3. **Epic 3: Registration** (Stories 3.1-3.4) - Required by provision
4. **Epic 4: Provisioning** (Stories 4.1-4.5) - Core functionality
5. **Epic 5: CLI UX** (Stories 5.1-5.4) - User experience
6. **Epic 6: Agent Packages** (Stories 6.1-6.4) - Content
7. **Epic 7: Testing** (Stories 7.1-7.3) - Quality assurance

## Story Summary

| Epic | Stories | Est. Complexity |
|------|---------|-----------------|
| Epic 1: Foundation | 4 | Medium |
| Epic 2: Validation | 4 | Medium |
| Epic 3: Registration | 4 | Medium |
| Epic 4: Provisioning | 5 | High |
| Epic 5: CLI UX | 4 | Low |
| Epic 6: Agent Packages | 4 | Medium |
| Epic 7: Testing | 3 | Medium |
| **Total** | **28 stories** | - |
