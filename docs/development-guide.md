# Development Guide

## Prerequisites

- Python 3.8+
- Git
- Claude Code CLI (cho skill development)
- BMAD Framework đã được cài đặt

## Project Setup

### Clone Repository

```bash
git clone <repository-url>
cd microai-skills
```

### Cấu Trúc Thư Mục

```
microai-skills/
├── .claude/skills/     # Claude Code skills
├── .bmad/              # BMAD Framework
├── bmad-custom-src/    # Custom BMAD components
├── docs/               # Generated documentation
└── CLAUDE.md           # Project instructions
```

---

## Claude Code Skills Development

### Tạo Skill Mới

```bash
# Sử dụng skill-creator
.claude/skills/skill-creator/scripts/init_skill.py <skill-name> --path .claude/skills
```

### Validate Skill

```bash
.claude/skills/skill-creator/scripts/quick_validate.py <path/to/skill-folder>
```

### Package Skill

```bash
.claude/skills/skill-creator/scripts/package_skill.py <path/to/skill-folder> [output-directory]
```

### SKILL.md Format

```yaml
---
name: skill-name          # hyphen-case, lowercase, max 64 chars
description: |            # Max 1024 chars
  What the skill does.
  When to use it.
---

# Skill Name

## Instructions
...
```

### Python Script Conventions

```python
#!/usr/bin/env python3
"""Script description."""

import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description='Script description')
    # Add arguments
    args = parser.parse_args()

    try:
        # Implementation
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
```

---

## BMAD Framework Development

### Configuration

Edit `.bmad/bmm/config.yaml`:

```yaml
project_name: your-project
user_name: Your Name
communication_language: Vietnamese
document_output_language: Vietnamese
output_folder: '{project-root}/docs'
```

### Slash Commands

```
/bmad:{module}:{type}:{name}
```

Examples:
- `/bmad:core:agents:bmad-master` - Load master agent
- `/bmad:bmm:workflows:create-prd` - Create PRD
- `/bmad:bmb:workflows:create-agent` - Create new agent

### Tạo Agent Mới

```bash
# Sử dụng BMAD Builder
/bmad:bmb:workflows:create-agent
```

### Tạo Workflow Mới

```bash
/bmad:bmb:workflows:create-workflow
```

### Custom Components

Thêm vào `bmad-custom-src/`:
1. Tạo agent/workflow files
2. Register trong `bmad-custom-src/custom.yaml`

---

## Testing

### Skills Testing

```bash
# Test Python scripts
python .claude/skills/<skill>/scripts/<script>.py --help

# Run specific script
python .claude/skills/pdf/scripts/fill_pdf_form_with_annotations.py input.pdf output.pdf
```

### BMAD Workflow Testing

1. Load agent: `/bmad:{module}:agents:{agent}`
2. Run workflow: `/bmad:{module}:workflows:{workflow}`
3. Follow interactive prompts

---

## File Organization

### Skills

```
skill-name/
├── SKILL.md (required)
├── scripts/
│   └── *.py, *.sh
├── references/
│   └── *.md
└── assets/
    └── templates, images
```

### BMAD Workflows

```
workflow-name/
├── workflow.yaml       # Configuration
├── instructions.md     # Steps
├── template.md         # Output template (optional)
├── checklist.md        # Validation (optional)
└── workflows/          # Sub-workflows (optional)
```

---

## Best Practices

### Skills

1. **Keep SKILL.md concise** - < 500 lines
2. **Progressive disclosure** - Split large content into references
3. **Test scripts** - Run before committing
4. **Clear descriptions** - Include "when to use" in frontmatter

### BMAD

1. **Runtime loading** - Never pre-load resources
2. **Agent personas** - Maintain consistent communication style
3. **Step-by-step** - Break complex workflows into steps
4. **Template-driven** - Use consistent output formats

---

## Troubleshooting

### Common Issues

**Skill not triggering**
- Check description in frontmatter
- Ensure trigger keywords are clear

**Workflow not loading**
- Verify config_source path
- Check variable resolution

**Script errors**
- Test with `--help` flag
- Check Python dependencies

### Getting Help

- CLAUDE.md - Project instructions
- BMAD docs - `.bmad/docs/`
- Skill references - `.claude/skills/*/references/`
