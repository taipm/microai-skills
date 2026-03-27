---
name: outline-docs-writer
description: Xây dựng và quản lý tài liệu dự án go-server-v3 trên Outline (docs.microtrade.club) theo chuẩn BMAD Method. Sử dụng khi cần tạo/cập nhật API Documentation, Architecture docs, User guides, PRD, Epic, Story hoặc bất kỳ tài liệu kỹ thuật nào. Kích hoạt khi user yêu cầu "viết tài liệu", "document API", "tạo docs", "sync docs to Outline", "publish to Outline", "sync epics", "sync stories", hoặc làm việc với Outline MCP server. Skill này đồng bộ với BMAD artifacts trong dự án.
---

# Outline Docs Writer

Skill để tạo và quản lý tài liệu dự án go-server-v3 trên Outline, đồng bộ với BMAD Method workflow.

## Configuration

- **Outline URL**: https://docs.microtrade.club/
- **Collection ID**: `ea2613a1-0092-4679-a012-65b5fcf7f40d` (go-server-v3)
- **MCP Server**: `mcp__outline` hoặc `mcp__outline-mcp-server`
- **BMAD Folder**: `.bmad/` (BMM module)
- **Project Docs**: `docs/` (PRD, Architecture, Stories)

## Document IDs Registry

### Core Documents

| Document | ID | Purpose |
|----------|-----|---------|
| Epics & Stories | `53eabb31-97d8-40d9-abdf-4b03199544e8` | Parent cho tất cả epics |
| Epic Summary Index | `2f61a6a8-f997-4eda-9f5e-ef278b2e1f47` | Dashboard tổng hợp trạng thái |

### Epic Documents

| Epic | ID | Status |
|------|-----|--------|
| Epic 1: Foundation | `aac4e2b7-193f-427a-887b-0ab826a9bc79` | DONE |
| Epic 2: Authentication | `8dc423b1-4dde-4c2a-9d13-0c12995080c3` | DONE |
| Epic 3: API Gateway | `3b95f609-8594-48c8-a1ab-569dddd3a38b` | DONE |
| Epic 4: AI Conversation | `2653c284-058c-4d78-ac58-52aee6696854` | DONE |
| Epic 5: Tool Integration | `4c802a0e-f151-4651-b8df-6c6ef629f160` | DONE |
| Epic 6: File Upload | `5c17e0a2-a4a4-4a29-b100-d6cc02012ba3` | TODO |
| Epic 7: Data Management | `f74692e1-a96d-4fa6-bdd3-d014b5f04f26` | TODO |
| Epic 10: LDAP Management | `f1635909-d0d0-45ef-b7a5-89a15351febc` | DONE |
| Epic 11: Frontend Account | `96203434-1b1d-4b30-b11b-b38c2afc487c` | DONE |
| Epic 12: Technical Docs | `708ad20a-7e51-4249-ac3f-3d7e1772fe42` | DONE |
| Epic 14: Auth-LDAP Debt | `11426b61-05f6-4a1b-906b-fe5a104db1fb` | DONE |
| Epic 15: Logging & Metrics | `7fe19f80-432e-44df-8f8d-f1dea0b2e2ee` | DONE |
| Epic 16: Advanced Observability | `eda4339b-5e8a-49a0-a493-4d9119336a64` | TODO |
| Epic 17: Admin API | `39a4013d-2ed3-4f00-b09b-9fb7432bb4db` | DONE |
| Epic 18: Admin UI | `172c5bdb-15c9-4272-ae7b-e9132dcdd33b` | TODO |
| Epic 19: Config Hardening | `dde99113-cdee-4f18-a4aa-426324099d53` | TODO |
| Epic HF: Hotfix Tracking | `9624a588-dd45-489d-96b4-80a9341531fa` | ONGOING |
| Epic 20: HPSM Logging | `c3737cb4-de58-42aa-afbd-d56f4cb5d7d1` | CONTEXTED |

### Epic 20 Stories

| Story | ID | Status |
|-------|-----|--------|
| Story 20.1: Create HPSM Logging Service | `85aa4653-2920-4881-b166-723f1da96bf5` | DONE |
| Story 20.2: Integrate Logging into HPSM Tools | `5c130479-cf64-4472-8dca-6d966f6aa145` | DONE |
| Story 20.3: MongoDB Collection Setup | `69145686-f173-4924-88c3-6a05e655a261` | REVIEW |
| Story 20.4: Configuration & Environment | `bca2de26-177d-4211-8307-df56a6f962fd` | DRAFTED |
| Story 20.5: Query API for HPSM Logs | `e86be9da-f4ee-4d48-b038-c793cc68f8e3` | DRAFTED |
| Story 20.6: Dashboard & Monitoring | `2ebb0791-6d31-46e1-85df-58524271ad9b` | DRAFTED |

### Analysis Reports

| Report | ID | Date |
|--------|-----|------|
| Project Analysis - Prompting Architecture | `26835b09-85f5-4d3c-9ea0-1d8816b87a85` | 2025-11-28 |
| Review Report - PTTKHT V1 | `d4b295ba-1b8a-48c2-adb9-29f666d8a92f` | 2025-11-27 |

### User Guides

| Document | ID |
|----------|-----|
| Overview | `2c6b7a64-2471-4aa3-9fc2-9503ca5dcba3` |
| User Guide | `06a003f1-1238-400c-a680-4f7228d17044` |
| Getting Started | `b44ca79e-cb6d-45b4-8fd3-2748f11cf730` |

## Status Convention

### Title Format với Status Prefix

**BẮT BUỘC:** Tất cả Epic và Story trên Outline phải có status prefix trong title:

```
[STATUS] Epic/Story Title
```

### Status Values

| Status | Emoji | Mô tả | Màu gợi ý |
|--------|-------|-------|-----------|
| `[TODO]` | 📋 | Chưa bắt đầu | Gray |
| `[IN PROGRESS]` | 🔄 | Đang thực hiện | Blue |
| `[REVIEW]` | 👀 | Đang review/test | Yellow |
| `[DONE]` | ✅ | Hoàn thành | Green |
| `[BLOCKED]` | 🚫 | Bị block | Red |
| `[ONGOING]` | 🔁 | Continuous (cho Hotfix) | Purple |

### Ví dụ Title

```
# Epics
[DONE] Epic 1: Foundation & Infrastructure
[DONE] Epic 2: Authentication & Security
[IN PROGRESS] Epic 3: API Gateway
[TODO] Epic 4: AI Conversation Core
[ONGOING] Epic HF: Hotfix Tracking

# Stories
[DONE] Story 1.1: Project Structure Setup
[IN PROGRESS] Story 1.2: External Services
[TODO] Story 1.3: Shared Libraries
[BLOCKED] Story 1.4: Build Pipeline
```

## Epic Summary Index

### Mục đích

Document **Epic Summary Index** là dashboard tổng hợp trạng thái tất cả Epics, giúp:
- Quan sát nhanh tiến độ dự án
- Tracking số lượng stories theo status
- Links đến từng Epic chi tiết

### Template cho Epic Summary Index

```markdown
# Epic Summary Index - Go Server v3

> **Last Updated:** YYYY-MM-DD | **Total Epics:** X | **Total Stories:** Y

---

## Progress Overview

| Status | Count | Percentage |
|--------|-------|------------|
| ✅ Done | X | XX% |
| 🔄 In Progress | X | XX% |
| 📋 Todo | X | XX% |
| 🚫 Blocked | X | XX% |

---

## Epic Status Table

| # | Epic | Status | Stories | Done | Progress |
|---|------|--------|---------|------|----------|
| 1 | Foundation & Infrastructure | ✅ Done | 4 | 4/4 | 100% |
| 2 | Authentication & Security | ✅ Done | 4 | 4/4 | 100% |
| 3 | API Gateway | 🔄 In Progress | 4 | 2/4 | 50% |
| ... | ... | ... | ... | ... | ... |
| HF | Hotfix Tracking | 🔁 Ongoing | 2+ | - | - |

---

## Quick Links

- [Epic 1: Foundation](#) - ✅ Done
- [Epic 2: Authentication](#) - ✅ Done
- ...

---

*Auto-generated from docs/epics.md on YYYY-MM-DD*
```

## Epics & Stories Management

### Cấu trúc phân cấp trên Outline

```
go-server-v3 (Collection)
└── Epics & Stories (Parent: 53eabb31...)
    ├── Epic Summary Index              # Dashboard tổng hợp
    ├── [DONE] Epic 1: Foundation
    │   ├── [DONE] Story 1.1: Project Structure
    │   ├── [DONE] Story 1.2: External Services
    │   └── ...
    ├── [IN PROGRESS] Epic 3: API Gateway
    │   ├── [DONE] Story 3.1: Gateway Foundation
    │   ├── [IN PROGRESS] Story 3.2: Routing
    │   └── ...
    └── [ONGOING] Epic HF: Hotfix Tracking
        ├── [DONE] HF-1: Login Dual Status
        └── [DONE] HF-2: JWT Employee ID
```

### Workflow tạo Epic mới

```python
# 1. Xác định status từ BMAD artifacts
status = determine_status_from_bmad()  # TODO, IN PROGRESS, DONE, etc.

# 2. Tạo Epic với status prefix
epic_doc = mcp__outline__create_document(
    collectionId="ea2613a1-0092-4679-a012-65b5fcf7f40d",
    title=f"[{status}] Epic {num}: {name}",
    content=epic_content,
    parentId="53eabb31-97d8-40d9-abdf-4b03199544e8"
)

# 3. Tạo Stories với status prefix
for story in stories:
    story_status = determine_story_status(story)
    mcp__outline__create_document(
        collectionId="ea2613a1-0092-4679-a012-65b5fcf7f40d",
        title=f"[{story_status}] Story {story.id}: {story.name}",
        content=story.content,
        parentId=epic_doc.documentId
    )

# 4. Cập nhật Epic Summary Index
update_epic_summary_index()
```

### Xác định Status từ BMAD

Đọc status từ các nguồn:

1. **Story files** (`docs/sprint-artifacts/stories/*.md`):
   ```markdown
   **Status:** completed  # → [DONE]
   **Status:** in_progress  # → [IN PROGRESS]
   **Status:** pending  # → [TODO]
   ```

2. **Sprint status file** (`docs/sprint-artifacts/sprint-status.yaml`):
   ```yaml
   stories:
     story-14-1:
       status: DONE
     story-14-2:
       status: IN_PROGRESS
   ```

3. **Epic Summary trong docs/epics.md**:
   - Đếm số stories DONE/TOTAL
   - Nếu all DONE → Epic [DONE]
   - Nếu có IN PROGRESS → Epic [IN PROGRESS]
   - Nếu all TODO → Epic [TODO]

### Cập nhật Status

Khi status thay đổi:

```python
# 1. Update document title
mcp__outline__update_document(
    documentId="<story-id>",
    title="[DONE] Story X.Y: New Title"  # Thay đổi prefix
)

# 2. Update Epic Summary Index
# Recalculate progress và update bảng tổng hợp
```

## BMAD Integration

### Document Sources (Single Source of Truth)

| Phase | Local Path | Outline Location |
|-------|------------|------------------|
| Epics Master | `docs/epics.md` | Epic Summary Index + Epics |
| PRD | `docs/prd.md` | Overview, PRD |
| Architecture | `docs/architecture.md` | Architecture/ |
| Stories | `docs/sprint-artifacts/stories/*.md` | Epics/Epic X/Story X.Y |
| Sprint Status | `docs/sprint-artifacts/sprint-status.yaml` | Status tracking |

### Sync Workflow

1. **Read from local** - Tài liệu gốc luôn ở trong repo
2. **Extract status** - Đọc status từ BMAD artifacts
3. **Apply status prefix** - Thêm [STATUS] vào title
4. **Publish to Outline** - Tạo/cập nhật với đúng parentId
5. **Update Summary Index** - Cập nhật dashboard

## Quick Reference

### MCP Commands

```python
# Tạo document với status prefix
mcp__outline__create_document(
    collectionId="ea2613a1-0092-4679-a012-65b5fcf7f40d",
    title="[STATUS] Document Title",
    content="Nội dung markdown",
    parentId="<parent-doc-id>"
)

# Cập nhật status (thay đổi title)
mcp__outline__update_document(
    documentId="<id>",
    title="[NEW_STATUS] Document Title"
)

# Tìm kiếm theo status
mcp__outline__search_documents(query="[IN PROGRESS]")
mcp__outline__search_documents(query="[DONE] Epic")
```

## Document Hierarchy

```
go-server-v3/
├── Overview
├── Getting Started
├── User Guide
├── Epics & Stories/                    # 53eabb31... (PARENT)
│   ├── Epic Summary Index              # Dashboard tổng hợp
│   ├── [DONE] Epic 1/
│   │   ├── [DONE] Story 1.1
│   │   └── [DONE] Story 1.2
│   ├── [IN PROGRESS] Epic 3/
│   │   ├── [DONE] Story 3.1
│   │   └── [IN PROGRESS] Story 3.2
│   └── [ONGOING] Epic HF/
│       ├── [DONE] HF-1
│       └── [DONE] HF-2
├── Architecture/
├── API Documentation/
└── User Guides/
```

## Templates

| Loại | Template | Khi nào dùng |
|------|----------|--------------|
| Epic Summary | Xem mục "Epic Summary Index" | Dashboard tổng hợp |
| API Documentation | [references/api-template.md](references/api-template.md) | REST endpoints |
| Architecture | [references/architecture-template.md](references/architecture-template.md) | System design |
| User Guide | [references/user-guide-template.md](references/user-guide-template.md) | Setup, deployment |
| BMAD Sync | [references/bmad-sync-guide.md](references/bmad-sync-guide.md) | Sync workflow |

## Writing Standards

### Language

- Default: Tiếng Việt (theo BMAD config)
- Technical terms: Giữ nguyên tiếng Anh
- Status prefix: Luôn bằng tiếng Anh (TODO, DONE, etc.)

### Format

- **Title:** `[STATUS] Type Number: Name`
- Markdown với CommonMark standard
- Code blocks với language tags
- Tables cho structured data

## Error Handling

| Lỗi | Giải pháp |
|-----|-----------|
| Collection not found | Verify ID: `mcp__outline__list_collections()` |
| Parent not found | Check Document IDs Registry |
| Missing status prefix | Always include [STATUS] in title |
| Status mismatch | Sync with BMAD source files |

## HPSM Documentation Sync

### HPSM Docs Structure

```
docs/hpsm-strategy/
├── index.md                    # Main HPSM strategy document
├── appendix/
│   └── hpsm-api-reference.md   # API mapping and reference
└── ...
```

### HPSM Document IDs (to be created)

| Document | Outline ID | Purpose |
|----------|-----------|---------|
| HPSM Strategy | TBD | Main strategy document |
| API Reference | TBD | HPSM API mapping |

### Sync HPSM Docs Workflow

```python
# 1. Find or create HPSM parent document
hpsm_parent = mcp__outline__search_documents(query="HPSM Strategy")

if not hpsm_parent:
    hpsm_parent = mcp__outline__create_document(
        collectionId="ea2613a1-0092-4679-a012-65b5fcf7f40d",
        title="HPSM Integration Strategy",
        content=read_file("docs/hpsm-strategy/index.md")
    )

# 2. Sync appendix documents as children
for doc in glob("docs/hpsm-strategy/appendix/*.md"):
    content = read_file(doc)
    title = extract_title(content)

    existing = mcp__outline__search_documents(query=title)
    if existing:
        mcp__outline__update_document(documentId=existing[0].id, content=content)
    else:
        mcp__outline__create_document(
            collectionId="ea2613a1-0092-4679-a012-65b5fcf7f40d",
            title=title,
            content=content,
            parentId=hpsm_parent.id
        )
```

## Auto-Sync Commands

### Quick Sync từ sprint-status.yaml

```python
# Sync status từ sprint-status.yaml lên Outline
# 1. Read sprint-status.yaml
# 2. Map status: done → [DONE], in-progress → [IN PROGRESS], etc.
# 3. Update Outline document titles

STATUS_MAP = {
    "done": "[DONE]",
    "review": "[REVIEW]",
    "in-progress": "[IN PROGRESS]",
    "ready-for-dev": "[READY]",
    "drafted": "[DRAFTED]",
    "backlog": "[BACKLOG]",
    "contexted": "[CONTEXTED]",
    "superseded": "[SUPERSEDED]"
}

def sync_story_status(story_key: str, status: str, doc_id: str):
    """Sync single story status to Outline"""
    outline_status = STATUS_MAP.get(status, "[TODO]")
    # Extract story title from document
    doc = mcp__outline__get_document(documentId=doc_id)
    # Update with new status prefix
    new_title = re.sub(r'^\[.*?\]\s*', f'{outline_status} ', doc.title)
    mcp__outline__update_document(documentId=doc_id, title=new_title)
```

### Bulk Sync All Stories

```python
def bulk_sync_epic_stories(epic_num: int):
    """Sync all stories của một epic từ sprint-status.yaml"""
    # 1. Read sprint-status.yaml
    # 2. Filter stories for epic_num
    # 3. Get story IDs from SKILL.md registry
    # 4. Update each story status on Outline
    pass
```

### Sync từ Local Docs lên Outline

```python
def sync_local_to_outline(local_path: str, outline_doc_id: str):
    """Sync content từ local markdown file lên Outline"""
    content = read_file(local_path)
    mcp__outline__update_document(documentId=outline_doc_id, content=content)
```

## Status Mapping Reference

### From sprint-status.yaml to Outline

| YAML Status | Outline Prefix | Description |
|-------------|----------------|-------------|
| `done` | `[DONE]` | Story/Epic hoàn thành |
| `review` | `[REVIEW]` | Đang code review |
| `in-progress` | `[IN PROGRESS]` | Đang implementation |
| `ready-for-dev` | `[READY]` | Sẵn sàng để implement |
| `drafted` | `[DRAFTED]` | Story đã được draft |
| `backlog` | `[BACKLOG]` | Trong backlog |
| `contexted` | `[CONTEXTED]` | Epic đã có tech context |
| `deprecated` | `[DEPRECATED]` | Không còn sử dụng |
| `superseded` | `[SUPERSEDED]` | Đã bị thay thế |
| `optional` | `[OPTIONAL]` | Có thể skip |

### Epic Status Calculation

```python
def calculate_epic_status(stories: list) -> str:
    """Tính status của Epic dựa trên stories"""
    statuses = [s['status'] for s in stories]

    if all(s == 'done' for s in statuses):
        return "[DONE]"
    elif any(s in ['in-progress', 'review'] for s in statuses):
        return "[IN PROGRESS]"
    elif any(s == 'drafted' for s in statuses):
        return "[DRAFTED]"
    elif all(s == 'backlog' for s in statuses):
        return "[BACKLOG]"
    else:
        return "[CONTEXTED]"
```

## Phương Trang Integration

### Agent Commands cho Outline Sync

Phương Trang 2.0 (Meeting Intelligence Agent) có thể sử dụng các commands sau:

| Command | Action | Example |
|---------|--------|---------|
| `*sync-status` | Sync status từ sprint-status.yaml | `*sync-status epic-20` |
| `*publish-report` | Publish analysis report lên Outline | `*publish-report` |
| `*update-summary` | Update Epic Summary Index | `*update-summary` |
| `*sync-all` | Full sync tất cả docs | `*sync-all` |

### Meeting Report Auto-Publish

Sau mỗi Party Mode session, Phương Trang có thể tự động:

1. Generate meeting summary
2. Create document trên Outline với format:
   - Title: `📋 Meeting Report - {topic} ({date})`
   - Parent: Collection root hoặc specific folder
3. Link back to related documents

## Related BMAD Workflows

- `/bmad:bmm:workflows:create-story` - Tạo story mới (auto-sync to Outline)
- `/bmad:bmm:workflows:sprint-planning` - Sprint planning (bulk sync to Outline)
- `/bmad:bmm:workflows:story-done` - Mark story as done (auto-update [DONE] status)
- `/bmad:bmm:workflows:story-ready` - Mark story as ready (auto-update [IN PROGRESS] status)
- `/bmad:bmm:agents:tech-writer` - Tech Writer agent (*publish-to-outline, *sync-outline commands)
- `/bmad:bmm:workflows:hpsm/*` - HPSM-specific workflows (knowledge-sync, developer-guide)
