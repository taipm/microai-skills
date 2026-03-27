# BMAD Document Sync Guide

Hướng dẫn đồng bộ tài liệu từ BMAD artifacts trong repo lên Outline.

## BMAD Document Lifecycle

```
┌─────────────────────────────────────────────────────────────────┐
│                    BMAD Method Phases                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Phase 1: Analysis    Phase 2: Planning    Phase 3: Solutioning │
│  ┌──────────────┐    ┌──────────────┐     ┌──────────────┐     │
│  │ Product Brief│───▶│     PRD      │────▶│ Architecture │     │
│  │   Research   │    │   UX Design  │     │    Epics     │     │
│  └──────────────┘    └──────────────┘     └──────────────┘     │
│                                                   │              │
│                                                   ▼              │
│                              Phase 4: Implementation             │
│                              ┌──────────────┐                   │
│                              │   Stories    │                   │
│                              │ Sprint Status│                   │
│                              │  Code Review │                   │
│                              └──────────────┘                   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  Outline Sync    │
                    │  (This Skill)    │
                    └──────────────────┘
```

## Document Mapping

### Source Files in Repository

| BMAD Artifact | Local Path | Description |
|---------------|------------|-------------|
| PRD | `docs/prd.md` | Product Requirements Document |
| Architecture | `docs/architecture.md` | System architecture |
| UX Design | `docs/ux-design-specification.md` | UI/UX specifications |
| Stories | `docs/sprint-artifacts/stories/*.md` | User stories |
| Sprint Status | `docs/sprint-artifacts/sprint-status.yaml` | Sprint tracking |
| Implementation Report | `docs/implementation-readiness-report-*.md` | Readiness checks |

### Outline Document Structure

```yaml
Collection: go-server-v3 (ea2613a1-0092-4679-a012-65b5fcf7f40d)
Documents:
  - title: "Overview"
    source: docs/prd.md (Executive Summary section)

  - title: "PRD - Product Requirements"
    source: docs/prd.md (Full document)

  - title: "Architecture"
    children:
      - title: "System Design"
        source: docs/architecture.md
      - title: "UX Design"
        source: docs/ux-design-specification.md
      - title: "Database Schema"
        source: Generated from code analysis

  - title: "API Documentation"
    children:
      - title: "Gateway Server"
        source: Generated from servers/backend/gateway-server
      - title: "Auth LDAP Server"
        source: Generated from servers/backend/auth-ldap-server
      - title: "Ask-IT Server"
        source: Generated from servers/backend/ask-it-server

  - title: "Development"
    children:
      - title: "Stories"
        source: docs/sprint-artifacts/stories/
      - title: "Sprint Status"
        source: docs/sprint-artifacts/sprint-status.yaml
```

## Sync Operations

### 1. Full Sync (Initial)

Đồng bộ toàn bộ tài liệu lần đầu:

```python
# 1. Create parent documents first
overview_id = mcp__outline__create_document(
    collectionId="ea2613a1-0092-4679-a012-65b5fcf7f40d",
    title="Architecture",
    content="# Architecture\n\nTài liệu kiến trúc hệ thống."
)

# 2. Create child documents with parentId
mcp__outline__create_document(
    collectionId="ea2613a1-0092-4679-a012-65b5fcf7f40d",
    title="System Design",
    content=read_file("docs/architecture.md"),
    parentId=overview_id
)
```

### 2. Incremental Sync (Update)

Cập nhật document đã tồn tại:

```python
# 1. Search for existing document
results = mcp__outline__search_documents(query="System Design")

# 2. Get document ID from results
doc_id = results[0].id

# 3. Update with new content
mcp__outline__update_document(
    documentId=doc_id,
    content=read_file("docs/architecture.md")
)
```

### 3. Story Sync

Đồng bộ stories từ sprint artifacts:

```python
# For each story file in docs/sprint-artifacts/stories/
for story_file in glob("docs/sprint-artifacts/stories/*.md"):
    story_content = read_file(story_file)
    story_title = extract_title(story_content)  # From # heading

    # Check if exists
    existing = mcp__outline__search_documents(query=story_title)

    if existing:
        mcp__outline__update_document(
            documentId=existing[0].id,
            content=story_content
        )
    else:
        mcp__outline__create_document(
            collectionId="ea2613a1-0092-4679-a012-65b5fcf7f40d",
            title=story_title,
            content=story_content,
            parentId=stories_parent_id
        )
```

## Document Metadata Template

Thêm metadata vào đầu mỗi document khi sync:

```markdown
---
source: {local_file_path}
version: {document_version}
last_sync: {sync_timestamp}
bmad_phase: {phase_name}
sync_by: outline-docs-writer skill
---

{original_content}

---
*Synced from repository on {sync_timestamp}*
```

## Revision Tracking

### View History

```python
# Get revision history for a document
revisions = mcp__outline__list_revisions(documentId="<doc-id>")

# Get specific revision content
revision = mcp__outline__get_revision(revisionId="<revision-id>")
```

### Compare Changes

Khi sync, so sánh với revision cuối:
1. Get latest revision từ Outline
2. Compare với local file content
3. Nếu khác nhau → Update
4. Nếu giống → Skip (avoid unnecessary updates)

## Best Practices

### Sync Frequency

| Document Type | Sync Trigger |
|---------------|--------------|
| PRD | After PRD workflow completion |
| Architecture | After architecture decisions |
| Stories | After story creation/update |
| API Docs | After endpoint changes |
| Sprint Status | Daily or after status changes |

### Conflict Resolution

1. **Local wins**: Repository là source of truth
2. **Preserve Outline edits**: Nếu có edit trực tiếp trên Outline, cần merge manual
3. **Version tracking**: Luôn ghi nhận version và timestamp

### Error Recovery

```python
# If sync fails, retry with exponential backoff
def sync_with_retry(doc_id, content, max_retries=3):
    for attempt in range(max_retries):
        try:
            mcp__outline__update_document(documentId=doc_id, content=content)
            return True
        except Exception as e:
            wait_time = 2 ** attempt
            time.sleep(wait_time)
    return False
```

## Related BMAD Workflows

| Workflow | Description | Sync Impact |
|----------|-------------|-------------|
| `/bmad:bmm:workflows:prd` | Create PRD | Sync PRD document |
| `/bmad:bmm:workflows:architecture` | Architecture decisions | Sync architecture docs |
| `/bmad:bmm:workflows:create-story` | Create user story | Sync to Stories folder |
| `/bmad:bmm:workflows:sprint-planning` | Sprint planning | Sync sprint status |
| `/bmad:bmm:workflows:document-project` | Full documentation | Full sync all docs |
