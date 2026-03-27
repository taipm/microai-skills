---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
lastStep: 11
workflowComplete: true
completedAt: '2025-12-09'
inputDocuments:
  - 'docs/analysis/research/technical-claude-code-skill-development-research-2025-12-09.md'
  - 'docs/index.md'
  - 'docs/project-overview.md'
  - 'docs/source-tree-analysis.md'
  - 'docs/component-inventory.md'
  - 'docs/architecture-claude-skills.md'
  - 'docs/architecture-bmad-framework.md'
  - 'docs/integration-architecture.md'
  - 'docs/development-guide.md'
documentCounts:
  briefs: 0
  research: 1
  brainstorming: 0
  projectDocs: 8
workflowType: 'prd'
lastStep: 0
project_name: 'microai-skills'
user_name: 'Đại ca Tài'
date: '2025-12-09'
---

# Product Requirements Document - microai-skills

**Author:** Đại ca Tài
**Date:** 2025-12-09

---

## Executive Summary

**bmad-skills** là một Claude Code Skill đóng vai trò như thư viện agent mở rộng cho BMAD Framework. Skill này cung cấp các **agent packages hoàn chỉnh** với đầy đủ tri thức, trí nhớ, và tài liệu chuyên môn - sẵn sàng tích hợp sâu vào BMAD ecosystem.

### Vấn đề cần giải quyết

1. **BMAD thiếu agent chuyên môn đặc thù:**
   - Party-mode không có agent thư ký để ghi chép và tổng hợp
   - Dev-agent hiện tại quá chung chung, không tối ưu cho specific languages

2. **Agent creation phức tạp:**
   - Tạo agent đầy đủ cần nhiều thành phần: definition, knowledge, memory, manifest
   - Thiếu templates chuẩn mực và khoa học

3. **Integration gaps:**
   - Custom agents không có knowledge base riêng
   - Không có persistent memory structure

### Giải pháp: Complete Agent Ecosystem

Mỗi agent trong bmad-skills là một **complete package** bao gồm:

| Component | Purpose |
|-----------|---------|
| **Agent Definition** | Identity, communication style, principles |
| **Knowledge Base** | Domain expertise, best practices, patterns |
| **Sidecar Memory** | Persistent context, working memory |
| **Manifest Entry** | BMAD integration data |

### Deep Integration với BMAD

Agents được provision sẽ:
- Xuất hiện tự động trong **party-mode**
- Có thể gọi qua **slash commands** (`/bmad:custom:agents:...`)
- Sử dụng **sidecar memory** như native agents
- Load **knowledge docs** khi cần context chuyên môn

### What Makes This Special

**"Agent hoàn chỉnh, không phải template rỗng"**

Thay vì tạo agent definition cơ bản, bmad-skills cung cấp:
- **Tri thức có sẵn**: Go idioms, Python patterns, meeting protocols...
- **Memory structure**: Sẵn sàng học và nhớ context dự án
- **BMAD-native**: Hoạt động như thể là agents gốc của framework

### Agents khởi điểm (MVP)

| Agent | Role | Key Knowledge |
|-------|------|---------------|
| **Phương Trang** | Secretary cho party-mode | Meeting protocols, decision tracking, summarization |
| **Go Dev** | Go language specialist | Go idioms, testing patterns, concurrency, project structure |
| **Python Dev** | Python specialist | Modern Python, async patterns, testing, packaging |

## Project Classification

| Attribute | Value |
|-----------|-------|
| **Technical Type** | developer_tool |
| **Domain** | general |
| **Complexity** | low |
| **Project Context** | Brownfield - extending Claude Skills + BMAD |
| **Integration Level** | Deep - full BMAD ecosystem integration |

---

## Success Criteria

### Success Story

Khi bmad-skills thành công, một developer mới join project sẽ:

1. Chạy `/bmad:bmm:workflows:workflow-init`
2. BMAD hỏi: "Bạn có muốn provision specialized agents?"
3. Chọn "Yes" → bmad-skills trigger
4. 30 giây sau: Party-mode có đủ team chuyên môn
5. Developer: "Wow, setup xong rồi!"

### User Success

**Moment of Success:** Người dùng thành công khi:

1. **Provision hoàn tất trong một lệnh:**
   - Trigger skill → chọn agents → agents sẵn sàng sử dụng
   - Không cần manual configuration hay file editing

2. **Agents hoạt động như native:**
   - Phương Trang xuất hiện tự nhiên trong party-mode discussions
   - Go Dev agent viết code Go đúng idioms mà không cần hướng dẫn thêm
   - Slash commands hoạt động ngay: `/bmad:custom:agents:phuong-trang`

3. **Knowledge ready-to-use:**
   - Agents trả lời với domain expertise ngay lần đầu
   - Không cần "training" hay context injection thủ công

**User Success Metrics:**

| Metric | Target | Context |
|--------|--------|---------|
| Provision time (single agent) | < 10 giây | Copy + register + validate |
| Provision time (full pack) | < 30 giây | All MVP agents |
| First interaction success | 100% | Agent respond đúng persona và domain knowledge |
| Party-mode detection | Automatic | Agent tự động tham gia thảo luận liên quan |

### Business Success

| Milestone | Metrics | Deliverables |
|-----------|---------|--------------|
| **3 tháng** | MVP deployed, 1 internal project using | Phương Trang + Go Dev + Python Dev |
| **6 tháng** | 3+ projects, positive feedback | Agent library mở rộng 3-5 agents |
| **12 tháng** | Standard practice for BMAD setup | Full agent ecosystem |

**Adoption & Retention:**

- **Adoption:** 80% new BMAD projects use bmad-skills
- **Retention:** Users tiếp tục sử dụng agents sau 30 ngày

### Technical Success

| Requirement | Success Criteria | Test Strategy |
|-------------|------------------|---------------|
| **BMAD Compatibility** | 100% tuân thủ agent schema | Automated schema validation |
| **Manifest Integration** | Auto-update `agent-manifest.csv` | Register script verification |
| **Sidecar Setup** | Memory folders đúng structure | Structure validation test |
| **Knowledge Loading** | Progressive disclosure | Load test < 500 lines/file |
| **BMAD Version Compat** | Works with BMAD v6.x+ | Compatibility matrix testing |

**Test Coverage Strategy:**

1. **Agent Validation Tests:**
   - Schema compliance test
   - Manifest format test
   - Knowledge file size test (< 500 lines)
   - Sidecar structure test

2. **Integration Tests:**
   - Party-mode participation test
   - Slash command invocation test
   - Knowledge loading test

3. **Regression Safety:**
   - BMAD upgrade compatibility
   - Agent behavior consistency

### Measurable Outcomes

| Outcome | Target | Measurement |
|---------|--------|-------------|
| Provision Reliability | 100% success rate | Script exit codes |
| Integration Test Pass | 100% agents pass | Automated test suite |
| Knowledge Quality | Domain expert validated | Review checklist |
| Context Efficiency | < 500 lines per file | Automated line count |

---

## Product Scope

### MVP - Minimum Viable Product

**Agents:**

| Agent | Priority | Deliverables |
|-------|----------|--------------|
| **Phương Trang** | P0 | Agent def + meeting protocols + decision tracking + summary templates |
| **Go Dev** | P1 | Agent def + Go idioms + testing patterns + project structure |
| **Python Dev** | P1 | Agent def + modern Python + async patterns + packaging |

**Infrastructure:**

```
scripts/
├── provision.py          # Main provisioning
│   ├── --agent NAME      # Provision specific agent
│   ├── --pack NAME       # Provision agent pack
│   ├── --all             # Provision everything
│   ├── --dry-run         # Preview changes
│   └── --force           # Overwrite existing
├── validate.py           # Pre-provision validation
├── register.py           # Manifest update
└── init_sidecar.py       # Memory folder setup
```

**Safety Features:**

- **Rollback mechanism:** Undo partial provisions
- **Idempotency:** Safe to run multiple times
- **Conflict detection:** Warn if agent name exists
- **Clear error messages:** Actionable failure info

**Documentation:**

- SKILL.md với trigger phrases
- Agent catalog trong skill
- Usage examples

### Growth Features (Post-MVP)

| Feature | Priority | Description |
|---------|----------|-------------|
| **More Dev Agents** | P1 | Rust, TypeScript, Java |
| **Agent Packs** | P1 | dev-pack, meeting-pack, full-pack |
| **Maintenance Commands** | P2 | list-agents, remove-agent, status |
| **Update Mechanism** | P2 | Version tracking, safe updates |
| **Custom Agent Builder** | P3 | Wizard từ templates |

**Maintenance Features (P2):**

- `list-agents` - Xem agents đã provision
- `remove-agent` - Cleanup agent
- `status` - Verify health

### Vision (Future)

**Near-term (Achievable):**

- Agent Template Library - Reusable templates
- Cross-project Agent Sharing - Export/import agents

**Exploration (Ambitious):**

- Agent Marketplace - Community sharing
- Cross-project Memory - Learning across projects
- Agent Collaboration Patterns - Pre-defined team compositions

---

## User Journeys

### Journey 1: Minh - Developer Setup Dự Án Mới

Minh là senior developer vừa được assign lead một dự án Go microservices mới. Anh đã quen thuộc với BMAD từ dự án trước nhưng luôn cảm thấy dev-agent quá generic - phải liên tục nhắc về Go conventions và idioms.

Sáng thứ Hai, Minh chạy `/bmad:bmm:workflows:workflow-init` để setup project. BMAD hỏi: "Bạn có muốn provision specialized agents?" Minh chọn "Yes" và thấy danh sách agents có sẵn. Anh chọn "Go Dev" và "Phương Trang" cho team meetings.

30 giây sau, Minh test bằng cách hỏi Go Dev agent về error handling patterns. Agent trả lời với đúng Go idioms - `if err != nil`, proper error wrapping, và table-driven tests. Minh gật đầu hài lòng: *"Cuối cùng cũng có agent hiểu Go thật sự."*

Buổi chiều trong party-mode discussion về architecture, Phương Trang tự động ghi chép decisions và tạo summary. Kết thúc ngày, Minh có meeting notes đầy đủ mà không cần làm gì thêm.

**Requirements Revealed:**

- Provision workflow tích hợp với BMAD init
- Agent selection menu
- Instant activation sau provision
- Party-mode auto-participation

---

### Journey 2: Hương - Team Lead Standardize Setup

Hương là tech lead quản lý 3 development teams. Mỗi team setup BMAD khác nhau, agents không consistent, và knowledge sharing khó khăn.

Hương discover bmad-skills và thấy tiềm năng: một cách chuẩn hóa agent setup cho tất cả teams. Cô test với team của mình trước - provision full-pack gồm Phương Trang, Go Dev, và Python Dev.

Sau 2 tuần, Hương nhận thấy:

- Meeting notes consistent format across teams
- Dev agents suggest đúng patterns cho từng language
- Onboarding developers mới nhanh hơn vì agents đã có sẵn knowledge

Hương quyết định mandate bmad-skills cho tất cả projects mới. Cô tạo team guideline: "Bước 1 sau init: provision bmad-skills agents."

*"3 teams, một standard, zero friction. Đây mới là cách lead team."*

**Requirements Revealed:**

- Agent packs cho easy team deployment
- Consistent agent behavior across projects
- Documentation cho team adoption

---

### Journey 3: Khoa - New BMAD User First Experience

Khoa là junior developer, lần đầu sử dụng BMAD. Anh được mentor hướng dẫn chạy workflow-init, nhưng không biết gì về agents.

Khi BMAD hỏi về specialized agents, Khoa confused: "Agent là gì? Mình cần không?" Anh chọn "Show me more" và thấy description của từng agent với examples.

Khoa chọn Python Dev vì project dùng Python. Sau provision, anh thử hỏi về async patterns. Agent không chỉ trả lời mà còn reference đến knowledge docs với examples cụ thể.

Khoa impressed: *"Như có senior developer ngồi cạnh giải thích vậy. Ước gì có cái này từ đầu!"*

**Requirements Revealed:**

- Clear agent descriptions cho newcomers
- "Show more info" option trước khi provision
- Agent response với references đến knowledge
- Beginner-friendly language

---

### Journey 4: Lan - Power User Customize Agents

Lan là BMAD power user, đã dùng framework 6+ tháng. Cô thấy Go Dev agent hay nhưng thiếu một số patterns specific cho team (internal library conventions).

Lan muốn extend Go Dev agent với team-specific knowledge. Cô tìm trong bmad-skills documentation và thấy hướng dẫn về knowledge extension.

Lan tạo thêm file `team-conventions.md` trong agent's knowledge folder. Sau đó chạy validate script để verify structure. Agent giờ đã có thêm team context.

6 tháng sau, Lan's customizations được team khác adopt. Cô consider contributing back to main library.

*"Team adopt customizations của mình - feels like real contribution."*

**Requirements Revealed:**

- Knowledge extension mechanism
- Validation scripts cho customizations
- Documentation cho power users
- Path to contribution

---

### Journey 5: Thắng - Contributor Đóng Góp Agent Mới

Thắng là Rust developer, thấy bmad-skills có Go và Python nhưng thiếu Rust. Anh quyết định contribute Rust Dev agent.

Thắng đọc contributor guide và chạy scaffold command:

```bash
./scripts/scaffold_agent.py rust-dev
```

Nhận được structure:

```
agents/rust-dev/
├── agent.md          # Pre-filled template
├── manifest-entry.csv # CSV row ready
└── knowledge/
    └── README.md     # Guide for knowledge files
```

Thắng fill in template, add knowledge files về Rust idioms, ownership patterns, và testing. Chạy `validate.py` để check - script báo một số issues về format. Anh fix và re-validate - passed.

Thắng submit PR với agent package. Maintainers review và merge.

*"Rust Dev agent merged! Rust community sẽ love this."*

**Requirements Revealed:**

- Contributor guide documentation
- Agent scaffolding command (`scaffold_agent.py`)
- Pre-submission validation
- Clear contribution workflow

---

### Journey 6: Mai - Maintainer BMAD Upgrade

Mai maintain bmad-skills library. BMAD vừa release v6.1 với thay đổi agent schema.

Mai nhận được notification về BMAD upgrade. Cô chạy compatibility check:

```bash
./scripts/check_compat.py --bmad-version 6.1
```

Script báo 2 issues:

- New required field `module` trong manifest
- Deprecated `identity` field format

Mai update tất cả agents, chạy full test suite, và release bmad-skills v1.2 compatible với BMAD v6.1.

Users upgrade BMAD và bmad-skills smoothly - existing provisioned agents vẫn hoạt động.

*"Smooth upgrade for all users. This is what maintenance done right looks like."*

**Requirements Revealed:**

- BMAD version compatibility tracking
- Automated compatibility checking (`check_compat.py`)
- Clear upgrade path documentation
- Regression test suite

---

### Journey 7: Tuấn - Error Recovery

Tuấn chạy provision cho Go Dev agent nhưng nhận được error:

```
Error: Agent name conflict - 'go-dev' already exists in custom agents.
```

Thay vì panic, Tuấn thấy clear options:

1. `--force` để overwrite existing
2. `--rename NEW_NAME` để dùng tên khác
3. `list-agents` để xem existing agents

Tuấn chạy `list-agents` và thấy go-dev đã được provision từ trước. Anh quyết định `--force` để update với version mới.

Provision thành công. Tuấn appreciate rằng error message có actionable next steps thay vì cryptic error codes.

**Requirements Revealed:**

- Clear error messages với actionable options
- `--force` flag cho overwrite
- `--rename` flag cho alternative naming
- `list-agents` để inspect current state

---

### Journey 8: Duy - Support Troubleshooting

Duy là support engineer. User report: "Phương Trang không ghi chép trong party-mode."

Duy chạy diagnostic:

```bash
./scripts/status.py --agent phuong-trang
```

Output:

```
Agent: phuong-trang
├── Registered: ✅
├── Manifest entry: ✅
├── Knowledge files: ✅
└── Sidecar initialized: ❌ (missing!)
```

Duy identify issue: sidecar không được init đúng. Anh chạy:

```bash
./scripts/init_sidecar.py phuong-trang
```

Verify lại - all green. User confirm Phương Trang hoạt động bình thường.

**Requirements Revealed:**

- Diagnostic status command
- Component-level health checks
- Individual repair commands
- Clear status output format

---

### Journey Requirements Summary

| Journey | User Type | Priority | Key Capabilities |
|---------|-----------|----------|------------------|
| **Minh** | Developer | MVP | Provision workflow, agent selection, instant activation |
| **Khoa** | New User | MVP | Clear descriptions, show more info, beginner-friendly |
| **Tuấn** | Error Case | MVP | Clear errors, actionable options, force/rename flags |
| **Hương** | Team Lead | Post-MVP | Agent packs, consistent behavior, team docs |
| **Lan** | Power User | Post-MVP | Knowledge extension, validation, customization docs |
| **Thắng** | Contributor | Post-MVP | Templates, scaffold command, contribution workflow |
| **Mai** | Maintainer | Post-MVP | Compatibility checks, test suite, upgrade docs |
| **Duy** | Support | Post-MVP | Diagnostic commands, health checks, repair tools |

### Capability Areas

| Area | MVP Scripts | Post-MVP Scripts |
|------|-------------|------------------|
| **Provisioning** | `provision.py`, `validate.py` | - |
| **Registration** | `register.py`, `init_sidecar.py` | - |
| **Contribution** | - | `scaffold_agent.py` |
| **Maintenance** | - | `check_compat.py`, `status.py` |
| **Management** | - | `list-agents`, `remove-agent` |

### Journey Test Matrix

| Journey | Happy Path Test | Edge Case Test |
|---------|-----------------|----------------|
| Minh | Provision → party-mode verify | Provision khi offline |
| Khoa | First interaction → knowledge ref | Agent không hiểu question |
| Tuấn | Force overwrite success | Concurrent provision conflict |
| Thắng | Scaffold → validate → pass | Validate fail với helpful message |
| Mai | Compat check → upgrade → pass | Breaking schema change |
| Duy | Status → identify → repair | Multiple issues detected |

---

## Developer Tool Specific Requirements

### Project-Type Overview

**bmad-skills** là một Claude Code Skill thuộc loại **developer_tool** - công cụ mở rộng khả năng của Claude Code thông qua specialized agents. Skill này follow đúng Claude Code Skill architecture với progressive disclosure và context-efficient design.

**Key Characteristics:**
- **Installation**: Copy-based provisioning vào `.bmad/` ecosystem
- **Integration**: Deep BMAD integration (manifest, party-mode, slash commands)
- **Target Users**: BMAD users từ beginner đến power user
- **Distribution**: Bundled trong microai-skills repository

### Language & Agent Support Matrix

| Agent | Primary Language | Knowledge Areas | BMAD Integration |
|-------|------------------|-----------------|------------------|
| **Phương Trang** | Vietnamese/English | Meeting protocols, decision tracking, summarization | Party-mode participant |
| **Go Dev** | Go | Idioms, testing, concurrency, project structure | Dev workflow support |
| **Python Dev** | Python | Modern Python, async, testing, packaging | Dev workflow support |

**Future Agents (Post-MVP):**
- Rust Dev, TypeScript Dev, Java Dev
- Domain specialists (DevOps, Security, etc.)

### Installation & Distribution

**Skill Structure:**

```
.claude/skills/bmad-skills/
├── SKILL.md                    # Skill definition + triggers
├── scripts/
│   ├── provision.py            # Main provisioning script
│   ├── validate.py             # Pre-provision validation
│   ├── register.py             # Manifest update
│   └── init_sidecar.py         # Memory folder setup
├── agents/
│   ├── phuong-trang/
│   │   ├── agent.md            # Agent definition
│   │   ├── agent.yaml          # Metadata (version, requires-bmad)
│   │   ├── manifest-entry.csv  # CSV row for manifest
│   │   ├── CHANGELOG.md        # Version history
│   │   ├── knowledge/          # Domain expertise docs
│   │   └── sidecar/            # Memory structure template
│   ├── go-dev/
│   │   └── [same structure]
│   └── python-dev/
│       └── [same structure]
└── references/
    ├── agent-schema.md         # Agent definition schema
    └── contribution-guide.md   # How to contribute agents
```

**Provisioned Output Structure:**

```
.bmad/
├── custom/
│   └── agents/
│       └── [agent-name]/
│           ├── agent.md
│           ├── agent.yaml
│           └── knowledge/
├── _cfg/
│   └── agent-manifest.csv      # Updated with new entry
└── agent-sidecar/
    └── [agent-name]/
        ├── memory.md
        └── context.md
```

### API Surface & Interface

#### Trigger Phrases (SKILL.md)

```yaml
description: |
  Agent library extension for BMAD Framework. Use when:
  - User wants to add specialized agents to BMAD
  - User mentions "provision agents", "add agents", "bmad agents"
  - User asks about Go/Python/Rust development agents
  - User wants secretary/meeting agent for party-mode
  - User runs BMAD workflow-init and wants agent setup
```

#### Script Interface Specification

**provision.py:**

| Flag | Description | Output |
|------|-------------|--------|
| `--agent NAME` | Provision specific agent | Progress → Success/Error |
| `--pack NAME` | Provision agent pack | Progress → Summary |
| `--all` | Provision all agents | Progress → Summary |
| `--dry-run` | Preview changes only | Planned actions (no changes) |
| `--force` | Overwrite existing | Warning → Proceed |
| `--output json` | JSON output for automation | `{"status": "success", "agents": [...]}` |
| `--verbose` | Detailed logging | Step-by-step output |
| `--quiet` | Minimal output | Exit code only |
| `--help` | Usage with examples | Comprehensive help text |

**Output Specification:**

```
$ provision.py --agent go-dev

🚀 Provisioning go-dev agent...
  ├── Validating agent package... ✅
  ├── Copying agent files... ✅
  ├── Registering in manifest... ✅
  └── Initializing sidecar... ✅

✅ Agent 'go-dev' provisioned successfully!

Next steps:
  - Test in party-mode: /bmad:core:workflows:party-mode
  - Direct invoke: /bmad:custom:agents:go-dev
```

**Error Code Taxonomy:**

| Code | Description | Resolution |
|------|-------------|------------|
| E001 | Agent not found in library | Check agent name spelling |
| E002 | Manifest conflict (name exists) | Use --force or --rename |
| E003 | Sidecar init failed | Check write permissions |
| E004 | Knowledge validation failed | Fix knowledge file format |
| E005 | BMAD version incompatible | Upgrade BMAD or use older agent version |
| E006 | Partial provision (rollback triggered) | Check logs, retry |

#### Common Script Flags (All Scripts)

| Flag | Available In | Description |
|------|--------------|-------------|
| `--dry-run` | All | Preview without changes |
| `--output json` | All | Machine-readable output |
| `--verbose` | All | Detailed logging |
| `--quiet` | All | Minimal output |
| `--help` | All | Usage with examples |

### Agent Package Structure

Mỗi agent trong library phải có:

**agent.md (Required):**
```markdown
---
name: agent-name
displayName: Human Readable Name
title: Agent Title
icon: 🎯
role: Brief role description
identity: Background and expertise
communicationStyle: How they communicate
principles: Decision-making philosophy
---

[Agent personality and behavior details]
```

**agent.yaml (Required):**
```yaml
version: "1.0.0"
requires_bmad: ">=6.0.0"
author: "contributor-name"
created: "2025-12-09"
updated: "2025-12-09"
tags: ["developer", "golang", "coding"]
dependencies:
  external_tools: []  # e.g., ["go", "golint"]
  bmad_features: ["party-mode", "slash-commands"]
```

**manifest-entry.csv (Required):**
```csv
name,displayName,title,icon,role,identity,communicationStyle,principles,module,path
agent-name,Display Name,Title,🎯,Role description,Identity,Style,Principles,custom,custom/agents/agent-name/agent.md
```

**CHANGELOG.md (Required):**
```markdown
# Changelog

## [1.0.0] - 2025-12-09
### Added
- Initial release
- Core knowledge files
- Basic sidecar structure
```

**knowledge/ (Required):**
- Tối đa 500 lines per file (progressive disclosure)
- Naming convention: `topic-name.md`
- Index file: `knowledge/index.md`

**sidecar/ (Template):**
```
sidecar/
├── memory.md       # Persistent memory template
└── context.md      # Working context template
```

### External Dependencies

**Pre-installed Requirements:**

| Agent | External Tools | Purpose |
|-------|---------------|---------|
| Go Dev | `go`, `gofmt` | Code formatting verification |
| Python Dev | `python3`, `black` (optional) | Code formatting |
| Phương Trang | None | No external dependencies |

**Documentation Requirement:** Each agent's `agent.yaml` must declare external tool dependencies.

### BMAD Integration Points

**1. Manifest Registration:**
- Auto-update `agent-manifest.csv` via `register.py`
- Validate CSV format before write
- Backup existing manifest before modification

**2. Party-Mode Participation:**
- Provisioned agents auto-available in party-mode
- Agent personality loaded from merged manifest data
- Smoke test: After provision, verify agent appears in party roster

**3. Slash Command Access:**
- Pattern: `/bmad:custom:agents:[agent-name]`
- Resolve via manifest lookup
- Test: Command invocation returns agent response

**4. Sidecar Memory:**
- Initialize in `agent-sidecar/[agent-name]/`
- Structure matches BMAD sidecar conventions
- Persistent across sessions

### Version Management & Migration

**Version Lock Mechanism:**

```yaml
# .bmad/custom/agents/go-dev/agent.yaml
version: "1.0.0"
provisioned_from: "bmad-skills@1.2.0"
provisioned_at: "2025-12-09T10:30:00Z"
```

**Upgrade Scenarios:**

| Scenario | Behavior |
|----------|----------|
| bmad-skills upgrade, no agent changes | No action needed |
| Agent minor update (1.0 → 1.1) | `provision.py --upgrade` available |
| Agent major update (1.x → 2.x) | Warning + explicit `--force` required |
| BMAD schema change | `check_compat.py` warns before upgrade |

**Migration Path:**
1. `check_compat.py --bmad-version X.Y` - Check compatibility
2. `provision.py --upgrade --agent NAME` - Upgrade specific agent
3. `provision.py --upgrade --all` - Upgrade all provisioned agents

### Testing Strategy

**Test Categories:**

| Category | Test Type | Automation |
|----------|-----------|------------|
| **Schema Validation** | Agent files match schema | `validate.py` |
| **Manifest Format** | CSV format correct | `register.py --dry-run` |
| **Knowledge Size** | < 500 lines per file | Automated line count |
| **Sidecar Structure** | Correct folder structure | `init_sidecar.py --dry-run` |
| **Idempotency** | Run twice → same result | Integration test |
| **Party-Mode Smoke** | Agent appears in roster | Integration test |
| **Slash Command** | Command resolves correctly | Integration test |

**Idempotency Test Protocol:**
```bash
# Test: Provision twice produces same result
provision.py --agent go-dev
provision.py --agent go-dev  # Should succeed, no duplicates
diff <(cat agent-manifest.csv) <(cat agent-manifest.csv.backup)  # No extra rows
```

### Implementation Considerations

**Script Development Priority:**

| Phase | Scripts | Purpose |
|-------|---------|---------|
| MVP | `provision.py`, `validate.py`, `register.py`, `init_sidecar.py` | Core provisioning |
| Post-MVP | `scaffold_agent.py`, `check_compat.py`, `status.py` | Maintenance & contribution |

**UX Requirements:**
- Progress indicators for multi-step operations
- Color output: 🟢 success, 🟡 warning, 🔴 error
- `--verbose` for debugging, `--quiet` for CI/CD
- Comprehensive `--help` với real examples

**Safety Features:**
- Rollback on partial failure
- Manifest backup before modification
- Conflict detection with clear resolution options
- Dry-run mode for all destructive operations

### Documentation Requirements

**Bundled Documentation:**

| Document | Location | Purpose |
|----------|----------|---------|
| SKILL.md | Root | Skill triggers and overview |
| Agent Catalog | references/catalog.md | Available agents with descriptions |
| Usage Examples | references/examples.md | Common use cases |
| Contribution Guide | references/contribution-guide.md | How to add agents |
| Agent Schema | references/agent-schema.md | Agent file specifications |

**Inline Help Standard:**
```
$ provision.py --help

Usage: provision.py [OPTIONS]

Provision BMAD agents from bmad-skills library.

Options:
  --agent NAME    Provision specific agent
  --pack NAME     Provision agent pack (dev-pack, meeting-pack, full-pack)
  --all           Provision all available agents
  --dry-run       Preview changes without modifying files
  --force         Overwrite existing agents
  --output FORMAT Output format: text (default), json
  --verbose       Show detailed progress
  --quiet         Suppress output (exit code only)
  --help          Show this help message

Examples:
  provision.py --agent go-dev           # Provision Go Dev agent
  provision.py --pack dev-pack          # Provision all dev agents
  provision.py --all --dry-run          # Preview full provision
  provision.py --agent go-dev --force   # Overwrite existing go-dev
```

---

## Project Scoping & Phased Development

### MVP Strategy & Philosophy

**MVP Approach:** Problem-Solving MVP

> Solve the core problem (thiếu specialized agents trong BMAD) với minimal features, validate với real usage, iterate.

**MVP Success Definition:**
> 1 developer có thể provision 3 agents trong < 30 seconds và sử dụng ngay trong party-mode.

**Resource Requirements:**
- 1 developer (Python CLI + content writing experience)
- Estimated effort: 3-4 weeks
  - Scripts: ~2 weeks
  - Agent content: ~1-2 weeks (parallel with testing)

### Script Dependency Order

Scripts phải được build theo thứ tự dependency:

```
1. validate.py      → Standalone, no dependencies
2. register.py      → Depends on validate output format
3. init_sidecar.py  → Depends on register success
4. provision.py     → Orchestrates all above
```

**Build Strategy:** Bottom-up - validate first, provision last.

### MVP Feature Set (Phase 1)

**Definition of Done cho MVP:**

| Criteria | Verification |
|----------|--------------|
| All scripts pass `--dry-run` test | Manual + automated |
| All agents pass `validate.py` | Automated |
| Party-mode smoke test passes | Manual verification |
| Basic documentation complete | Review checklist |
| Internal dogfooding complete | 1 week usage |

**Core User Journeys Supported:**

| Journey | Support Level | Notes |
|---------|---------------|-------|
| Minh (Developer Setup) | Full | Primary use case |
| Khoa (New User) | Full | With clear docs |
| Tuấn (Error Recovery) | Basic | E001-E003 only |

**Must-Have Capabilities:**

| Capability | Script/Flag | Acceptance Criteria |
|------------|-------------|---------------------|
| Single agent provision | `provision.py --agent` | Exit 0, agent in manifest, sidecar exists |
| All agents provision | `provision.py --all` | All 3 agents provisioned, < 30s total |
| Preview mode | `--dry-run` | No file changes, shows planned actions |
| Force overwrite | `--force` | Previous agent replaced, no duplicates |
| Validation | `validate.py` | Schema compliance verified |
| Manifest update | `register.py` | CSV format correct, backup created |
| Sidecar init | `init_sidecar.py` | Folder structure matches template |

**MVP Flag Boundary (Clear Cut):**

| Flag | MVP | Post-MVP |
|------|-----|----------|
| `--agent NAME` | ✅ | - |
| `--all` | ✅ | - |
| `--dry-run` | ✅ | - |
| `--force` | ✅ | - |
| `--verbose` | ✅ | - |
| `--quiet` | ✅ | - |
| `--help` | ✅ | - |
| `--pack NAME` | - | ✅ Phase 2 |
| `--upgrade` | - | ✅ Phase 2 |
| `--output json` | - | ✅ Phase 2 |

**MVP Agents:**

| Agent | Priority | Content Complexity | Build Order |
|-------|----------|-------------------|-------------|
| **Phương Trang** | P0 | Low (meeting protocols) | First - validate workflow |
| **Go Dev** | P1 | Medium (idioms, patterns) | Second |
| **Python Dev** | P1 | Medium (async, testing) | Third |

**Agent Build Strategy:** Start với Phương Trang (simpler knowledge base) để validate entire workflow, then Go Dev, then Python Dev.

**Error Handling Scope:**

| Error Code | MVP | Post-MVP |
|------------|-----|----------|
| E001: Agent not found | ✅ | - |
| E002: Manifest conflict | ✅ | - |
| E003: Sidecar init failed | ✅ | - |
| E004: Knowledge validation | - | ✅ |
| E005: BMAD incompatible | - | ✅ |
| E006: Partial provision | - | ✅ |

### Rollback Test Plan

**Rollback Mechanism Test:**

| Test Case | Steps | Expected Result |
|-----------|-------|-----------------|
| Mid-provision failure | 1. Start provision<br>2. Simulate register.py failure<br>3. Check state | No partial files, manifest unchanged |
| Manifest corruption | 1. Corrupt manifest mid-write<br>2. Check backup restore | Original manifest restored from .backup |
| Sidecar failure | 1. Make sidecar dir read-only<br>2. Run provision | Rollback to pre-provision state |

### Phased Rollout Strategy

**Phase 1: MVP (Week 1-4)**

| Week | Focus | Deliverables |
|------|-------|--------------|
| 1 | Core scripts | validate.py, register.py functional |
| 2 | Orchestration | init_sidecar.py, provision.py functional |
| 3 | First agent + testing | Phương Trang complete, smoke tests pass |
| 4 | Remaining agents + dogfooding | Go Dev, Python Dev, internal testing |

**Phase 2: Growth (Week 5-8)**

| Feature | Priority | User Journey |
|---------|----------|--------------|
| Agent Packs (`--pack`) | P1 | Hương (Team Lead) |
| `scaffold_agent.py` | P1 | Thắng (Contributor) |
| `status.py` diagnostic | P2 | Duy (Support) |
| JSON output (`--output json`) | P2 | CI/CD automation |
| Knowledge extension docs | P2 | Lan (Power User) |

**Phase 3: Expansion (Week 9+)**

| Feature | Priority | Description |
|---------|----------|-------------|
| `check_compat.py` | P2 | BMAD version compatibility |
| `--upgrade` flag | P2 | Agent version management |
| More Dev Agents | P2 | Rust, TypeScript, Java |
| `list-agents`, `remove-agent` | P3 | Agent lifecycle management |

### Risk Mitigation Strategy

**Technical Risks:**

| Risk | Impact | Mitigation | Contingency |
|------|--------|------------|-------------|
| BMAD schema changes | High | Version lock in agent.yaml | check_compat.py in Phase 2 |
| Manifest corruption | High | Backup before modify | Atomic writes + restore |
| Partial provision | Medium | Rollback mechanism | Clear error + manual cleanup docs |
| Knowledge quality | Medium | 500-line limit | Expert review before release |

**Market Risks:**

| Risk | Impact | Mitigation |
|------|--------|------------|
| Low adoption | High | Ship 3 high-quality agents, get feedback early |
| Wrong agent choices | Medium | Start với most-requested agents |
| Complex onboarding | Medium | Clear docs + beginner journey (Khoa) |

**Resource Risks:**

| Risk | Impact | Mitigation |
|------|--------|------------|
| Limited dev time | High | MVP focused on 4 scripts + 3 agents |
| Content quality | Medium | Start với Phương Trang (simpler) |
| No feedback loop | Medium | Manual feedback collection initially |

### Acceptance Criteria Summary

**MVP Complete When:**

| Criteria | Verification Method |
|----------|---------------------|
| `provision.py --agent phuong-trang` succeeds | Automated test |
| `provision.py --all` completes < 30s | Timing test |
| All 3 agents appear in party-mode | Manual smoke test |
| `--dry-run` shows actions without changes | Automated test |
| `--force` overwrites existing agent | Automated test |
| Rollback works on failure | Automated test |
| Documentation complete | Checklist review |
| 1 week internal dogfooding | Usage log |

---

## Functional Requirements

### Agent Provisioning

- **FR1**: User can provision a single agent by name from the bmad-skills library
- **FR2**: User can provision all available agents in one command
- **FR3**: User can preview provisioning actions without making changes (dry-run)
- **FR4**: User can force overwrite an existing agent during provision
- **FR5**: System can detect and warn about agent name conflicts before provisioning
- **FR6**: System can rollback to pre-provision state if provisioning fails mid-process

### Agent Validation

- **FR7**: System can validate agent package structure against schema before provisioning
- **FR8**: System can validate knowledge files are within size limits (< 500 lines)
- **FR9**: System can validate manifest-entry.csv format before registration
- **FR10**: User can run validation independently before provisioning

### BMAD Registration

- **FR11**: System can register agent entry in agent-manifest.csv
- **FR12**: System can backup existing manifest before modification
- **FR13**: System can detect duplicate agent names in manifest
- **FR14**: System can initialize sidecar memory folder structure for provisioned agent

### BMAD Integration

- **FR15**: Provisioned agent can participate in party-mode discussions automatically
- **FR16**: Provisioned agent can be invoked via slash command (`/bmad:custom:agents:[name]`)
- **FR17**: Provisioned agent can access and use its knowledge base files
- **FR18**: Provisioned agent can read and write to its sidecar memory

### Agent Library

- **FR19**: User can view list of available agents in the library with descriptions
- **FR20**: Each agent package can include agent definition, knowledge files, and sidecar template
- **FR21**: Each agent package can include metadata (version, requires-bmad, dependencies)
- **FR22**: Each agent package can include changelog for version tracking

### User Experience

- **FR23**: User can see progress indicators during multi-step provisioning
- **FR24**: User can receive clear error messages with actionable resolution steps
- **FR25**: User can access comprehensive help with usage examples for each script
- **FR26**: User can run scripts in verbose mode for detailed logging
- **FR27**: User can run scripts in quiet mode for minimal output

### Post-MVP: Agent Packs (Phase 2)

- **FR28**: User can provision predefined agent packs (dev-pack, meeting-pack, full-pack)
- **FR29**: System can list available agent packs with descriptions

### Post-MVP: Contribution (Phase 2)

- **FR30**: Contributor can scaffold new agent structure from template
- **FR31**: Contributor can validate new agent before submission
- **FR32**: System can generate pre-filled agent template with required files

### Post-MVP: Maintenance (Phase 2-3)

- **FR33**: User can view status and health of provisioned agents
- **FR34**: User can check BMAD version compatibility for agents
- **FR35**: User can upgrade provisioned agents to newer versions
- **FR36**: User can list all provisioned agents in current project
- **FR37**: User can remove a provisioned agent cleanly

---

## Non-Functional Requirements

### Performance

- **NFR1**: Single agent provisioning completes within 10 seconds on standard hardware
- **NFR2**: Full pack provisioning (all 3 MVP agents) completes within 30 seconds
- **NFR3**: Validation script completes within 2 seconds per agent
- **NFR4**: Dry-run mode adds no more than 1 second overhead compared to actual operation

### Reliability

- **NFR5**: Provisioning operations are idempotent - running twice produces same result with no errors
- **NFR6**: System recovers gracefully from mid-operation failures via rollback mechanism
- **NFR7**: Manifest backup is created before every modification
- **NFR8**: No partial state is left after failed provision (atomic operations)

### Integration

- **NFR9**: Provisioned agents are immediately available in party-mode without restart
- **NFR10**: Slash command resolution works within same session after provision
- **NFR11**: All scripts follow BMAD manifest CSV format specification exactly
- **NFR12**: Sidecar structure matches BMAD agent-sidecar conventions

### Maintainability

- **NFR13**: Each knowledge file is under 500 lines for progressive disclosure compliance
- **NFR14**: Agent packages are self-contained with no external dependencies beyond declared ones
- **NFR15**: All scripts include comprehensive `--help` documentation
- **NFR16**: Error messages include actionable resolution steps (not just error codes)

### Security (File Operations)

- **NFR17**: Scripts only modify files within `.bmad/` directory scope
- **NFR18**: Manifest backup files are protected from accidental deletion
- **NFR19**: Scripts fail safely if lacking write permissions (no partial writes)

### Compatibility

- **NFR20**: Scripts work with BMAD v6.x and above
- **NFR21**: Agent packages declare minimum BMAD version in agent.yaml
- **NFR22**: Scripts work on macOS, Linux, and Windows (Python 3.8+)
