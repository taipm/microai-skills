# Integration Architecture

## Overview

microai-skills chứa hai hệ thống độc lập nhưng tương thích:
1. **Claude Code Skills** - Plugin system cho Claude Code
2. **BMAD Framework** - Multi-agent workflow system

## Integration Points

```
┌─────────────────────────────────────────────────────┐
│                  Claude Code CLI                     │
├─────────────────────────────────────────────────────┤
│                                                      │
│  ┌─────────────────┐    ┌─────────────────────┐     │
│  │  Claude Skills  │    │   BMAD Framework    │     │
│  │                 │    │                     │     │
│  │  ┌───────────┐ │    │  ┌───────────────┐  │     │
│  │  │  SKILL.md │ │    │  │ workflow.xml  │  │     │
│  │  └───────────┘ │    │  └───────────────┘  │     │
│  │       │        │    │         │          │     │
│  │  ┌────▼────┐   │    │  ┌──────▼──────┐   │     │
│  │  │ scripts │   │    │  │   agents    │   │     │
│  │  └─────────┘   │    │  └─────────────┘   │     │
│  │                │    │         │          │     │
│  │                │    │  ┌──────▼──────┐   │     │
│  │                │    │  │  workflows  │   │     │
│  │                │    │  └─────────────┘   │     │
│  │                │    │                     │     │
│  └────────────────┘    └─────────────────────┘     │
│           │                      │                  │
│           └──────────┬───────────┘                  │
│                      │                              │
│              ┌───────▼───────┐                      │
│              │  CLAUDE.md    │                      │
│              │ (Integration) │                      │
│              └───────────────┘                      │
│                      │                              │
│              ┌───────▼───────┐                      │
│              │    docs/      │                      │
│              │  (Output)     │                      │
│              └───────────────┘                      │
└─────────────────────────────────────────────────────┘
```

## How Systems Interact

### 1. CLAUDE.md as Integration Hub

`CLAUDE.md` serves as the central project instruction file that:
- Documents cả hai systems
- Provides entry points cho Claude Code
- Explains slash command conventions

### 2. Slash Command Integration

BMAD components được invoke qua `.claude/commands/bmad/`:

```
/bmad:{module}:{type}:{name}
```

Ví dụ:
```
/bmad:bmm:workflows:create-prd
/bmad:bmm:agents:pm
```

### 3. Shared Output Folder

Cả hai systems có thể output vào `docs/`:
- BMAD workflows generate documentation
- Skills có thể create files trong output folder

### 4. Independent Execution

```
Skills                          BMAD
  │                               │
  ▼                               ▼
SKILL.md triggers          Agent loads
  │                               │
  ▼                               ▼
Instructions execute       Workflow executes
  │                               │
  ▼                               ▼
Output generated           Output generated
```

## Design Philosophy Overlap

| Principle | Skills | BMAD |
|-----------|--------|------|
| **Progressive Disclosure** | 3-level loading | Runtime loading |
| **Modularity** | Self-contained packages | Module-based |
| **Context Efficiency** | < 5k words SKILL.md | Step-file workflows |

## Data Flow

### Skills Data Flow

```
1. Claude Code loads skill metadata
2. Skill triggers based on description match
3. SKILL.md body loaded
4. scripts/references/assets loaded as needed
5. Output generated
```

### BMAD Data Flow

```
1. Agent loaded via slash command
2. Workflow triggered
3. workflow.xml engine processes instructions
4. Config resolved, variables substituted
5. Steps executed with template outputs
6. Status tracked in workflow-status.yaml
```

## Cross-System Usage

### Using Skills from BMAD

BMAD workflows có thể invoke skills indirectly:
- Agent instructions reference skill capabilities
- Claude Code runtime handles skill triggering

### Using BMAD from Skills

Skills có thể reference BMAD patterns:
- doc-coauthoring skill follows BMAD workflow patterns
- skill-creator references BMAD design principles

## Configuration Sync

### Skills Configuration

- Per-skill: YAML frontmatter trong SKILL.md
- No centralized config

### BMAD Configuration

- Centralized: `.bmad/bmm/config.yaml`
- Module-specific configs trong mỗi module

## Output Conventions

### Skills Output

- Direct file creation
- No standard location (context-dependent)

### BMAD Output

- `docs/` folder (configurable)
- Structured templates
- Status tracking files

## Future Integration Opportunities

1. **Unified Configuration** - Share user preferences
2. **Cross-System Workflows** - BMAD workflows that use skills
3. **Shared Templates** - Common output formats
4. **Combined Documentation** - Unified docs generation
