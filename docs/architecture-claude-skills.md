# Architecture - Claude Code Skills

## Executive Summary

Claude Code Skills là hệ thống modular packages mở rộng khả năng của Claude Code thông qua specialized knowledge, workflows, và tools. Mỗi skill hoạt động như "onboarding guide" cho các domain cụ thể.

## Architecture Pattern

**Pattern**: Modular Plugin Architecture với Progressive Disclosure

```
┌─────────────────────────────────────────┐
│           Claude Code Runtime           │
├─────────────────────────────────────────┤
│     Skill Metadata (Always Loaded)      │
│   - name + description (~100 words)     │
├─────────────────────────────────────────┤
│      SKILL.md Body (On Trigger)         │
│   - Instructions (<5k words)            │
├─────────────────────────────────────────┤
│    Bundled Resources (As Needed)        │
│   - scripts/, references/, assets/      │
└─────────────────────────────────────────┘
```

## Skill Structure

```
skill-name/
├── SKILL.md (required)
│   ├── YAML frontmatter
│   │   ├── name: (required)
│   │   └── description: (required)
│   └── Markdown body
└── Bundled Resources (optional)
    ├── scripts/          # Executable code
    ├── references/       # Documentation
    └── assets/           # Output resources
```

## Technology Stack

| Component | Technology |
|-----------|------------|
| **Definition Format** | YAML + Markdown |
| **Scripts** | Python 3, Bash |
| **PDF Processing** | pypdf, pdfplumber, reportlab |
| **Image Processing** | pillow, imageio |
| **Office Documents** | openpyxl, python-docx |
| **GIF Creation** | imageio-ffmpeg |
| **Web Testing** | Playwright |

## Skills Inventory (16 packages)

### Document Processing
| Skill | Description |
|-------|-------------|
| **pdf** | PDF manipulation, form filling, text extraction |
| **docx** | Word document creation, editing, tracked changes |
| **pptx** | PowerPoint creation, editing, layouts |
| **xlsx** | Spreadsheet creation, formulas, data analysis |

### Creative & Design
| Skill | Description |
|-------|-------------|
| **algorithmic-art** | Generative art với p5.js |
| **canvas-design** | Visual art creation (.png, .pdf) |
| **frontend-design** | Production-grade web UI |
| **theme-factory** | Styling toolkit (10 preset themes) |
| **brand-guidelines** | Anthropic brand styling |

### Development & Testing
| Skill | Description |
|-------|-------------|
| **skill-creator** | Guide for creating skills |
| **mcp-builder** | MCP server development |
| **webapp-testing** | Playwright testing toolkit |
| **web-artifacts-builder** | Complex web artifacts |

### Communication & Content
| Skill | Description |
|-------|-------------|
| **doc-coauthoring** | Documentation co-authoring workflow |
| **internal-comms** | Internal communications templates |
| **slack-gif-creator** | Animated GIFs for Slack |

## Design Principles

### 1. Progressive Disclosure
- **Level 1**: Metadata luôn trong context
- **Level 2**: SKILL.md body khi trigger
- **Level 3**: Resources khi cần

### 2. Degrees of Freedom
- **High**: Text instructions (nhiều approach valid)
- **Medium**: Pseudocode/parameterized scripts
- **Low**: Specific scripts (fragile operations)

### 3. Context Efficiency
- SKILL.md body < 500 lines
- Avoid deeply nested references
- Split large files, include TOC

## Script Conventions

```python
#!/usr/bin/env python3
# Shebang required

# Support command-line arguments
import argparse

# Return proper exit codes
# 0 = success, 1 = failure

# Test before committing
```

## Integration Points

### With Claude Code
- Skills loaded via Claude Code CLI
- Metadata always available for routing
- Body loaded on explicit trigger

### With BMAD Framework
- Skills can be invoked from BMAD workflows
- Share similar progressive disclosure pattern
- Independent but compatible systems
