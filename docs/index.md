# microai-skills - Documentation Index

## Project Overview

| Attribute | Value |
|-----------|-------|
| **Type** | Monorepo với 2 parts |
| **Primary Language** | Markdown, Python, YAML |
| **Architecture** | Modular Plugin + Multi-Agent |
| **Skills** | 16 packages |
| **BMAD Agents** | 22 agents |
| **BMAD Workflows** | 60+ workflows |

## Quick Reference

### Part 1: Claude Code Skills

| Attribute | Value |
|-----------|-------|
| **Location** | `.claude/skills/` |
| **Type** | Library (skill packages) |
| **Tech Stack** | Python, Bash, Markdown |
| **Entry Point** | `SKILL.md` cho mỗi skill |

### Part 2: BMAD Framework

| Attribute | Value |
|-----------|-------|
| **Location** | `.bmad/` |
| **Type** | Library (multi-agent framework) |
| **Tech Stack** | YAML, XML, Markdown |
| **Entry Point** | `.bmad/core/agents/bmad-master.md` |

---

## Generated Documentation

### Core Documents

- [Project Overview](./project-overview.md) - Tổng quan dự án
- [Source Tree Analysis](./source-tree-analysis.md) - Cấu trúc thư mục
- [Component Inventory](./component-inventory.md) - Danh sách components

### Architecture

- [Architecture - Claude Skills](./architecture-claude-skills.md) - Kiến trúc Skills
- [Architecture - BMAD Framework](./architecture-bmad-framework.md) - Kiến trúc BMAD
- [Integration Architecture](./integration-architecture.md) - Cách hai systems tương tác

### Guides

- [Development Guide](./development-guide.md) - Hướng dẫn phát triển

### Status Tracking

- [Workflow Status](./bmm-workflow-status.yaml) - BMAD workflow tracking

---

## Existing Documentation

### Project Root

- [CLAUDE.md](../CLAUDE.md) - **Primary project instructions** (comprehensive guide)
- [README.md](../README.md) - Basic readme

### Claude Skills

Mỗi skill có `SKILL.md` với YAML frontmatter + instructions:
- [pdf/SKILL.md](../.claude/skills/pdf/SKILL.md) - PDF manipulation
- [docx/SKILL.md](../.claude/skills/docx/SKILL.md) - Word documents
- [pptx/SKILL.md](../.claude/skills/pptx/SKILL.md) - PowerPoint
- [xlsx/SKILL.md](../.claude/skills/xlsx/SKILL.md) - Excel
- [skill-creator/SKILL.md](../.claude/skills/skill-creator/SKILL.md) - Skill development
- ... và 11 skills khác

### BMAD Framework

- [.bmad/bmm/README.md](../.bmad/bmm/README.md) - BMM module docs
- [.bmad/bmgd/README.md](../.bmad/bmgd/README.md) - Game dev module docs
- [.bmad/cis/README.md](../.bmad/cis/README.md) - Creative innovation docs
- [.bmad/bmb/README.md](../.bmad/bmb/README.md) - BMAD Builder docs

---

## Getting Started

### Sử Dụng Skills

1. Skills tự động trigger dựa trên description
2. Hoặc reference trực tiếp: "Use the pdf skill to..."

### Sử Dụng BMAD

1. Load agent: `/bmad:bmm:agents:pm`
2. Run workflow: `/bmad:bmm:workflows:create-prd`
3. Check status: `/bmad:bmm:workflows:workflow-status`

### Phát Triển Skills Mới

```bash
# Initialize
.claude/skills/skill-creator/scripts/init_skill.py <name> --path .claude/skills

# Validate
.claude/skills/skill-creator/scripts/quick_validate.py <path>

# Package
.claude/skills/skill-creator/scripts/package_skill.py <path>
```

### Phát Triển BMAD Components

```
/bmad:bmb:workflows:create-agent      # Create agent
/bmad:bmb:workflows:create-workflow   # Create workflow
/bmad:bmb:workflows:create-module     # Create module
```

---

## For AI-Assisted Development

Khi tạo brownfield PRD hoặc planning:
- Reference `docs/index.md` làm entry point
- Sử dụng architecture docs cho technical context
- Component inventory cho understanding existing systems

---

*Generated: 2025-12-09*
*Scan Level: Exhaustive*
*Mode: Initial Scan*
