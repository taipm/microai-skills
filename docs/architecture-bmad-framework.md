# Architecture - BMAD Framework

## Executive Summary

BMAD (Business Method AI-Driven) Framework là hệ thống multi-agent cung cấp agents, workflows, và methodologies cho phát triển phần mềm và đổi mới sáng tạo.

## Architecture Pattern

**Pattern**: Agent-First Multi-Module Architecture

```
┌─────────────────────────────────────────────────────┐
│                   BMAD Core                          │
│  ┌─────────────────────────────────────────────┐    │
│  │            workflow.xml Engine               │    │
│  │  (Workflow Execution + State Management)     │    │
│  └─────────────────────────────────────────────┘    │
├─────────────────────────────────────────────────────┤
│                    Modules                           │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐   │
│  │  core   │ │   bmb   │ │   bmm   │ │  bmgd   │   │
│  │ Master  │ │ Builder │ │ Method  │ │  Game   │   │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘   │
│                    ┌─────────┐                      │
│                    │   cis   │                      │
│                    │Creative │                      │
│                    └─────────┘                      │
├─────────────────────────────────────────────────────┤
│                  Components                          │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐   │
│  │ Agents  │ │Workflows│ │  Tasks  │ │  Tools  │   │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘   │
└─────────────────────────────────────────────────────┘
```

## Module Overview

| Module | Purpose | Agents | Workflows |
|--------|---------|--------|-----------|
| **core** | Foundation, orchestration | bmad-master | brainstorming, party-mode |
| **bmb** | BMAD Builder - extend framework | bmad-builder | create-agent, create-workflow, create-module |
| **bmm** | Software development lifecycle | pm, architect, dev, sm, tea, analyst, ux-designer, tech-writer | 40+ workflows |
| **bmgd** | Game development | game-architect, game-designer, game-dev, game-scrum-master | 15+ workflows |
| **cis** | Creative innovation | brainstorming-coach, design-thinking-coach, storyteller, innovation-strategist | 4 workflows |

## Workflow Execution Engine

### workflow.xml

Core execution engine cho tất cả BMAD workflows:

```xml
<task id="workflow.xml">
  <objective>Execute workflow by loading config, following instructions</objective>

  <flow>
    <step n="1" title="Load and Initialize">
      <!-- Load config, resolve variables, load instructions -->
    </step>
    <step n="2" title="Process Instructions">
      <!-- Execute each step in order -->
    </step>
    <step n="3" title="Completion">
      <!-- Save outputs, report completion -->
    </step>
  </flow>
</task>
```

### Supported Tags

| Category | Tags |
|----------|------|
| **Structural** | step, optional, if, for-each, repeat |
| **Execution** | action, check, ask, goto, invoke-workflow, invoke-task |
| **Output** | template-output, critical, example |

## Agent Architecture

### Agent Definition Structure

```markdown
# Agent Name

## Identity
- Role and expertise

## Communication Style
- How agent communicates

## Principles
- Core operating principles

## Workflows
- Associated workflows
```

### Agent Roster (22 agents)

| Module | Agents |
|--------|--------|
| **core** | bmad-master |
| **bmb** | bmad-builder |
| **bmm** | analyst, architect, dev, pm, quick-flow-solo-dev, sm, tea, tech-writer, ux-designer |
| **bmgd** | game-architect, game-designer, game-dev, game-scrum-master |
| **cis** | brainstorming-coach, creative-problem-solver, design-thinking-coach, innovation-strategist, presentation-master, storyteller |

## Slash Command Convention

```
/bmad:{module}:{type}:{name}
```

Examples:
- `/bmad:core:agents:bmad-master`
- `/bmad:bmm:workflows:create-prd`
- `/bmad:cis:workflows:design-thinking`

## BMM Software Development Lifecycle

```
Phase 1: Analysis
├── product-brief
└── research

Phase 2: Planning
├── create-prd
└── create-ux-design

Phase 3: Solutioning
├── create-architecture
├── create-epics-stories
├── test-design
└── implementation-readiness

Phase 4: Implementation
├── sprint-planning
├── create-story
├── dev-story
├── code-review
└── retrospective
```

## Key Design Principles

### 1. Runtime Loading
- Resources loaded on-demand
- Never pre-load entire modules

### 2. Agent-First Design
- Agents orchestrate workflows
- Each agent has persona + principles

### 3. Step-File Workflows
- Each step is a separate file
- Loaded sequentially as needed

### 4. Template-Driven
- Consistent output formats
- Reusable templates

### 5. Progressive Disclosure
- Information revealed in stages
- Minimize context bloat

## Configuration

`.bmad/bmm/config.yaml`:
```yaml
project_name: microai-skills
user_name: Đại ca Tài
communication_language: Vietnamese
document_output_language: Vietnamese
output_folder: '{project-root}/docs'
```

## Manifests

CSV files in `.bmad/_cfg/`:
- `agent-manifest.csv` - All agents
- `workflow-manifest.csv` - All workflows
- `task-manifest.csv` - Standalone tasks
- `tool-manifest.csv` - Reusable tools
