# microai-skills - Tổng Quan Dự Án

## Mục Đích

**microai-skills** là một repository dual-purpose chứa:

1. **Claude Code Skills** - Các package mở rộng khả năng của Claude Code
2. **BMAD Framework** - Framework AI-Driven cho phát triển phần mềm và đổi mới sáng tạo

## Thông Tin Nhanh

| Thuộc Tính | Giá Trị |
|------------|---------|
| **Loại Repository** | Monorepo |
| **Số Parts** | 2 (Claude Skills + BMAD Framework) |
| **Ngôn Ngữ Chính** | Markdown, Python, YAML, XML |
| **Loại Dự Án** | Library/Framework |
| **Skills** | 16 packages |
| **BMAD Agents** | 22 agents |
| **BMAD Workflows** | 60+ workflows |

## Cấu Trúc Repository

```
microai-skills/
├── .claude/
│   ├── skills/              # 16 Claude Code skill packages
│   └── commands/bmad/       # BMAD slash command integration
├── .bmad/
│   ├── _cfg/                # Manifests (CSV catalogs)
│   ├── core/                # Foundation + orchestration
│   ├── bmb/                 # BMAD Builder module
│   ├── bmm/                 # BMAD Method module (software dev)
│   ├── bmgd/                # Game Development module
│   └── cis/                 # Creative Innovation Strategy
├── bmad-custom-src/         # User custom components
├── bmad-custom-modules-src/ # User custom modules
├── docs/                    # Generated documentation
├── CLAUDE.md                # Project instructions for Claude
└── README.md                # Project readme
```

## Technology Stack

### Part 1: Claude Code Skills

| Category | Technology |
|----------|------------|
| **Skill Format** | SKILL.md (YAML frontmatter + Markdown) |
| **Scripts** | Python 3, Bash |
| **Key Libraries** | pypdf, pdfplumber, reportlab, pillow, imageio, openpyxl |
| **Architecture** | Modular packages với progressive disclosure |

### Part 2: BMAD Framework

| Category | Technology |
|----------|------------|
| **Configuration** | YAML, XML |
| **Workflow Engine** | workflow.xml (XML-based execution engine) |
| **Agent Definitions** | Markdown với persona + principles |
| **Manifests** | CSV catalogs |
| **Diagrams** | Excalidraw JSON |

## Entry Points

### Claude Skills
- **SKILL.md** - Main entry point cho mỗi skill
- **scripts/** - Executable Python/Bash scripts
- **references/** - Documentation được load theo nhu cầu
- **assets/** - Templates, fonts, images

### BMAD Framework
- **CLAUDE.md** - Project instructions
- **.bmad/core/agents/bmad-master.md** - Master orchestrator
- **.bmad/_cfg/*.csv** - Component manifests
- **/bmad:{module}:{type}:{name}** - Slash command pattern

## Tài Liệu Liên Quan

- [Source Tree Analysis](./source-tree-analysis.md)
- [Architecture - Claude Skills](./architecture-claude-skills.md)
- [Architecture - BMAD Framework](./architecture-bmad-framework.md)
- [Development Guide](./development-guide.md)
- [Component Inventory](./component-inventory.md)
