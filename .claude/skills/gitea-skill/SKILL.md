---
name: gitea
description: |
  GitHub-like operations and server management for self-hosted Gitea at https://git.microai.club.
  Use when Claude needs to: clone repos, push code, create PRs, manage issues, search repos/users,
  manage webhooks, CI/CD workflows, fork/mirror repos on Gitea.
  Also use for: backup Gitea database, restore Gitea, upgrade Gitea version, health check Gitea server.
  Triggers: gitea clone, gitea push, gitea PR, gitea issues, push to git.microai.club,
  gitea backup, gitea restore, gitea upgrade, gitea health, gitea version, nang cap gitea
---

# Gitea Skill v3.0

> Full-featured Gitea operations for https://git.microai.club (Gitea 1.25+)

## Setup

```bash
source ~/.claude/skills/gitea-skill/.env
# Provides: GITEA_URL, GITEA_TOKEN
```

### Credential helper (one-time)

```bash
source ~/.claude/skills/gitea-skill/.env
git config --global credential."$GITEA_URL".helper '!f() {
    echo "username=token"
    echo "password='"$GITEA_TOKEN"'"
}; f'
```

### Verify

```bash
source ~/.claude/skills/gitea-skill/.env
curl -s -H "Authorization: token $GITEA_TOKEN" "$GITEA_URL/api/v1/user" | jq .login
```

---

## API Helper

Define `gitea_api()` at the start of each session:

```bash
source ~/.claude/skills/gitea-skill/.env
gitea_api() {
  local method="${1:-GET}" endpoint="$2"; shift 2
  curl -s -X "$method" \
    -H "Authorization: token $GITEA_TOKEN" \
    -H "Content-Type: application/json" \
    "$@" "$GITEA_URL/api/v1$endpoint"
}
```

Examples:
```bash
gitea_api GET /user
gitea_api POST /user/repos -d '{"name":"test","auto_init":true}'
gitea_api DELETE /repos/taipm/test
gitea_api GET "/user/repos?page=2&limit=50"
```

Pagination helper for large result sets:
```bash
gitea_list() {
  local endpoint="$1" page=1 sep="?"
  [[ "$endpoint" == *"?"* ]] && sep="&"
  local all="[]"
  while true; do
    local result=$(gitea_api GET "${endpoint}${sep}limit=50&page=$page")
    all=$(echo "$all" "$result" | jq -s '.[0] + .[1]')
    [ "$(echo "$result" | jq length)" -lt 50 ] && break
    ((page++))
  done
  echo "$all"
}
```

---

## References

### API Operations

For repos, branches, PRs, issues, labels, releases, webhooks, CI/CD, search, fork/mirror:
See [references/api.md](references/api.md)

### Server Operations

For backup, restore, upgrade, health check, rollback:
See [references/ops.md](references/ops.md)

---

## Key Differences from GitHub

| Feature | GitHub | Gitea |
|---------|--------|-------|
| Workflow dir | `.github/workflows/` | `.gitea/workflows/` |
| Push-to-create | Supported | **Not supported** (create repo first) |
| API base | `api.github.com` | `{host}/api/v1` |
| CLI tool | `gh` | `tea` or `curl` |
| Auth header | `Bearer` | `token` |
| PR merge | `PUT .../merge` | `POST .../merge` |
| Swagger docs | N/A | `{host}/api/swagger` |

---

## Security

- **Never** echo `$GITEA_TOKEN` directly
- **Never** embed token in git remote URL
- `.env` is gitignored
- Use scoped tokens with minimal permissions
- Swagger docs: `https://git.microai.club/api/swagger`
