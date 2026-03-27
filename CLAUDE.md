# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

microai-skills is a dual-purpose repository containing:

1. **Claude Code Skills** (`.claude/skills/`) - Modular packages that extend Claude Code's capabilities through specialized knowledge, workflows, and tools
2. **BMAD Framework** (`.bmad/`) - Business Method AI-Driven framework providing agents, workflows, and methodologies for software development and creative innovation

These systems work independently but share similar design philosophies around modularity and context management.

## Repository Structure

```
microai-skills/
├── .claude/
│   ├── skills/              # Claude Code skill packages (17 skills)
│   └── commands/bmad/       # BMAD slash command integration
├── .bmad/
│   ├── _cfg/                # Manifests (agent-manifest.csv, workflow-manifest.csv, etc.)
│   ├── core/                # Foundation agents and orchestration
│   ├── bmb/                 # BMAD Builder - tools for creating agents/workflows
│   ├── bmm/                 # BMAD Method - software development workflows
│   ├── bmgd/                # Game Development module
│   └── cis/                 # Creative Innovation Strategy module
├── bmad-custom-src/         # User custom BMAD components (agents, workflows)
├── bmad-custom-modules-src/ # User custom BMAD modules
└── docs/                    # Generated documentation output
```

---

## Part 1: Claude Code Skills

### Skill Structure

Each skill consists of:
- **SKILL.md** (required): YAML frontmatter + markdown instructions
- **scripts/** (optional): Python/Bash scripts for deterministic operations
- **references/** (optional): Documentation loaded into context as needed
- **assets/** (optional): Templates, fonts, images used in output

### Skill Development Commands

```bash
# Initialize a new skill
.claude/skills/skill-creator/scripts/init_skill.py <skill-name> --path .claude/skills

# Validate a skill
.claude/skills/skill-creator/scripts/quick_validate.py <path/to/skill-folder>

# Package for distribution
.claude/skills/skill-creator/scripts/package_skill.py <path/to/skill-folder> [output-directory]
```

### SKILL.md Frontmatter

Required format with allowed properties only:

```yaml
---
name: skill-name          # hyphen-case, lowercase, max 64 chars
description: |            # Max 1024 chars, no angle brackets (< >)
  What the skill does and when to use it.
  Include specific triggers and contexts.
# Optional fields:
license: Complete terms in LICENSE.txt
allowed-tools: [list, of, tools]
metadata: {key: value}
---
```

The description is the primary triggering mechanism - include all "when to use" information here, not in the body.

### Design Principles

**Progressive Disclosure**: Skills use three-level loading:
1. Metadata (name + description): Always in context (~100 words)
2. SKILL.md body: Loaded when skill triggers (<5k words, <500 lines)
3. Bundled resources: Loaded as needed by Claude

**Degrees of Freedom**:
- High (text instructions): Multiple valid approaches exist
- Medium (pseudocode/parameterized scripts): Preferred pattern with variation
- Low (specific scripts): Fragile operations requiring exact sequences

### Python Script Conventions

All Python scripts in skills:
- Include shebang: `#!/usr/bin/env python3`
- Support command-line arguments with clear help text
- Return proper exit codes (0 success, 1 failure)
- Test scripts by running them before committing

---

## Part 2: BMAD Framework

### Configuration

Configuration in `.bmad/core/config.yaml`:
- `user_name`: User's name for personalized interactions
- `communication_language`: Primary language for agent communication
- `document_output_language`: Language for generated documents
- `output_folder`: Where generated documents are saved (default: `docs/`)
- `agent_sidecar_folder`: Storage for agent persistent memory

### Manifests

CSV files in `.bmad/_cfg/` catalog all components:
- `agent-manifest.csv`: All agents with name, role, module, path
- `workflow-manifest.csv`: All workflows with description, module, path
- `task-manifest.csv`: Standalone tasks
- `tool-manifest.csv`: Reusable tools

### Slash Command Convention

BMAD components are invoked via slash commands following the pattern:
```
/bmad:{module}:{type}:{name}
```

Examples:
```
/bmad:core:agents:bmad-master          # Master orchestrator
/bmad:bmm:agents:pm                    # Product Manager agent
/bmad:bmm:workflows:create-prd         # PRD creation workflow
/bmad:cis:workflows:design-thinking    # Design thinking process
/bmad:bmb:workflows:create-agent       # Create new agent
```

### Module Overview

| Module | Purpose | Key Agents |
|--------|---------|------------|
| **core** | Foundation, orchestration | bmad-master |
| **bmb** | BMAD Builder - extend framework | bmad-builder |
| **bmm** | Software development lifecycle | pm, architect, dev, sm, tea, analyst, ux-designer |
| **bmgd** | Game development | game-designer, game-architect, game-dev |
| **cis** | Creative innovation | brainstorming-coach, design-thinking-coach, storyteller |

### Architecture Principles

1. **Runtime Loading**: Resources loaded on-demand, never pre-loaded
2. **Progressive Disclosure**: Information revealed in stages
3. **Agent-First Design**: Agents orchestrate workflows
4. **Step-File Workflows**: Each step is a separate file, loaded sequentially
5. **Template-Driven**: Consistent output formats via reusable templates

### Custom Components

To add custom BMAD components:
- **Custom agents/workflows**: Add to `bmad-custom-src/` and register in `bmad-custom-src/custom.yaml`
- **Custom modules**: Add to `bmad-custom-modules-src/`

### Creating BMAD Components

Use BMAD Builder module workflows:
```
/bmad:bmb:workflows:create-agent       # Create new agent
/bmad:bmb:workflows:create-workflow    # Create new workflow
/bmad:bmb:workflows:create-module      # Create complete module
/bmad:bmb:workflows:edit-agent         # Modify existing agent
/bmad:bmb:workflows:edit-workflow      # Modify existing workflow
```

---

## Cross-System Principles

Both Claude Skills and BMAD share:
- **Context efficiency**: Load only what's needed, when needed
- **Modularity**: Self-contained components with clear boundaries
- **Progressive disclosure**: Information revealed in layers

Key distinction:
- **Skills**: Single-purpose tools extending Claude's capabilities
- **BMAD workflows**: Multi-step processes with state management and specialized agent personas
