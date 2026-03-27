# Source Tree Analysis

## Cấu Trúc Thư Mục Chính

```
microai-skills/
├── .claude/                          # Claude Code integration
│   ├── skills/                       # 16 skill packages
│   │   ├── algorithmic-art/          # Generative art với p5.js
│   │   ├── brand-guidelines/         # Anthropic brand styling
│   │   ├── canvas-design/            # Visual art creation
│   │   ├── doc-coauthoring/          # Documentation workflows
│   │   ├── docx/                     # Word document processing
│   │   │   ├── SKILL.md
│   │   │   ├── ooxml/scripts/        # OOXML manipulation
│   │   │   └── scripts/              # Document utilities
│   │   ├── frontend-design/          # Web UI development
│   │   ├── internal-comms/           # Internal communications
│   │   ├── mcp-builder/              # MCP server creation
│   │   ├── pdf/                      # PDF manipulation
│   │   │   ├── SKILL.md
│   │   │   ├── scripts/              # PDF processing scripts
│   │   │   └── references/           # API documentation
│   │   ├── pptx/                     # PowerPoint processing
│   │   │   ├── SKILL.md
│   │   │   ├── ooxml/scripts/        # OOXML manipulation
│   │   │   └── scripts/              # Presentation utilities
│   │   ├── skill-creator/            # Skill development guide
│   │   │   ├── SKILL.md
│   │   │   ├── scripts/              # init, validate, package
│   │   │   └── references/           # Design patterns
│   │   ├── slack-gif-creator/        # Animated GIF creation
│   │   │   ├── SKILL.md
│   │   │   ├── core/                 # GIF building logic
│   │   │   └── requirements.txt
│   │   ├── theme-factory/            # Theme styling toolkit
│   │   ├── web-artifacts-builder/    # Complex web artifacts
│   │   ├── webapp-testing/           # Playwright testing
│   │   └── xlsx/                     # Excel processing
│   └── commands/bmad/                # BMAD slash commands
│
├── .bmad/                            # BMAD Framework
│   ├── _cfg/                         # Component manifests
│   │   ├── agent-manifest.csv        # 22 agents
│   │   ├── workflow-manifest.csv     # 60+ workflows
│   │   ├── task-manifest.csv
│   │   └── tool-manifest.csv
│   │
│   ├── core/                         # Foundation module
│   │   ├── agents/                   # bmad-master
│   │   ├── tasks/                    # workflow.xml engine
│   │   ├── workflows/                # brainstorming, party-mode
│   │   └── resources/                # Excalidraw, templates
│   │
│   ├── bmb/                          # BMAD Builder module
│   │   ├── agents/                   # bmad-builder
│   │   ├── workflows/                # create-agent, create-workflow
│   │   └── reference/                # Agent examples
│   │
│   ├── bmm/                          # BMAD Method module
│   │   ├── agents/                   # pm, architect, dev, sm, tea...
│   │   ├── workflows/
│   │   │   ├── 1-analysis/           # product-brief, research
│   │   │   ├── 2-plan-workflows/     # prd, ux-design
│   │   │   ├── 3-solutioning/        # architecture, epics-stories
│   │   │   ├── 4-implementation/     # sprint-planning, dev-story
│   │   │   ├── bmad-quick-flow/      # tech-spec, quick-dev
│   │   │   ├── diagrams/             # Excalidraw workflows
│   │   │   ├── document-project/     # Brownfield documentation
│   │   │   ├── testarch/             # Testing workflows
│   │   │   └── workflow-status/      # Status tracking
│   │   ├── data/                     # Templates, patterns
│   │   └── docs/                     # Module documentation
│   │
│   ├── bmgd/                         # Game Development module
│   │   ├── agents/                   # game-architect, game-designer...
│   │   └── workflows/
│   │       ├── 1-preproduction/      # brainstorm, game-brief
│   │       ├── 2-design/             # gdd, narrative
│   │       ├── 3-technical/          # game-architecture
│   │       └── 4-production/         # sprint-planning, dev-story
│   │
│   ├── cis/                          # Creative Innovation Strategy
│   │   ├── agents/                   # brainstorming-coach, storyteller...
│   │   └── workflows/                # design-thinking, innovation-strategy
│   │
│   └── docs/                         # Framework documentation
│
├── bmad-custom-src/                  # User custom components
│   └── custom.yaml                   # Custom registration
│
├── bmad-custom-modules-src/          # User custom modules
│
├── docs/                             # Generated output folder
│
├── CLAUDE.md                         # PROJECT INSTRUCTIONS (Entry Point)
└── README.md                         # Basic readme
```

## Critical Directories

### Claude Skills Critical Paths

| Directory | Purpose |
|-----------|---------|
| `.claude/skills/*/SKILL.md` | Skill definitions (required) |
| `.claude/skills/*/scripts/` | Executable Python/Bash scripts |
| `.claude/skills/*/references/` | Documentation for context |
| `.claude/skills/*/assets/` | Output resources |

### BMAD Framework Critical Paths

| Directory | Purpose |
|-----------|---------|
| `.bmad/_cfg/` | Component manifests (CSV) |
| `.bmad/core/tasks/workflow.xml` | Workflow execution engine |
| `.bmad/*/agents/*.md` | Agent definitions |
| `.bmad/*/workflows/*/workflow.yaml` | Workflow configurations |
| `.bmad/*/workflows/*/instructions.md` | Workflow instructions |

## File Patterns

### Skills
- `SKILL.md` - Skill definition với YAML frontmatter
- `*.py` - Python scripts (45+ files)
- `*.sh` - Bash scripts
- `requirements.txt` - Python dependencies

### BMAD
- `*.yaml` - Workflow configs, templates
- `*.xml` - Workflow engine, tasks
- `*.md` - Agent definitions, instructions
- `*.csv` - Component manifests

## Entry Points

| Part | Entry Point | Purpose |
|------|-------------|---------|
| Project | `CLAUDE.md` | Project instructions |
| Skills | `.claude/skills/*/SKILL.md` | Skill trigger |
| BMAD | `.bmad/core/agents/bmad-master.md` | Master orchestrator |
| Workflows | `.bmad/core/tasks/workflow.xml` | Execution engine |
