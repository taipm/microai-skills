# Gitea API Reference

> All examples assume `gitea_api()` helper is defined (see SKILL.md Setup).

## Table of Contents

1. [Repository Operations](#1-repository-operations)
2. [Organization Operations](#2-organization-operations)
3. [Branch Operations](#3-branch-operations)
4. [Pull Request Operations](#4-pull-request-operations)
5. [Issue Operations](#5-issue-operations)
6. [Labels & Milestones](#6-labels--milestones)
7. [Release & Tag Operations](#7-release--tag-operations)
8. [File Content API](#8-file-content-api)
9. [Search](#9-search)
10. [Fork & Mirror](#10-fork--mirror)
11. [Webhook Management](#11-webhook-management)
12. [Gitea Actions (CI/CD)](#12-gitea-actions-cicd)
13. [Pagination](#pagination)

---

## 1. Repository Operations

```bash
# List repos (paginated)
gitea_api GET "/user/repos?limit=50&page=1" | jq -r '.[].full_name'

# Create private repo
gitea_api POST /user/repos -d '{
  "name": "my-repo", "description": "My new repo",
  "private": true, "auto_init": true, "default_branch": "main"
}'

# Create public repo
gitea_api POST /user/repos -d '{"name":"my-repo","private":false,"auto_init":true}'

# Get repo details
gitea_api GET /repos/{owner}/{repo} | jq '{name,default_branch,stars_count,forks_count,open_issues_count}'

# Delete repo
gitea_api DELETE /repos/{owner}/{repo}

# Clone
git clone "$GITEA_URL/{owner}/{repo}.git"

# Push (must create repo first - Gitea does NOT support push-to-create)
git remote add origin "$GITEA_URL/{owner}/{repo}.git"
git push -u origin main
```

## 2. Organization Operations

```bash
# List orgs
gitea_api GET /user/orgs | jq -r '.[].username'

# Create org
gitea_api POST /orgs -d '{"username":"new-org","description":"Description","visibility":"public"}'

# Create repo in org
gitea_api POST /orgs/{org}/repos -d '{"name":"org-repo","private":false,"auto_init":true}'

# List org repos / members / teams
gitea_api GET "/orgs/{org}/repos?limit=50" | jq -r '.[].full_name'
gitea_api GET /orgs/{org}/members | jq -r '.[].login'
gitea_api GET /orgs/{org}/teams | jq '.[] | {id, name, permission}'
```

## 3. Branch Operations

```bash
# List branches
gitea_api GET /repos/{owner}/{repo}/branches | jq -r '.[].name'

# Create branch
gitea_api POST /repos/{owner}/{repo}/branches -d '{
  "new_branch_name": "feature/new-feature", "old_branch_name": "main"
}'

# Delete branch
gitea_api DELETE /repos/{owner}/{repo}/branches/{branch}

# Add branch protection
gitea_api POST /repos/{owner}/{repo}/branch_protections -d '{
  "branch_name": "main", "enable_push": false,
  "enable_merge_whitelist": true, "required_approvals": 1
}'

# List protections
gitea_api GET /repos/{owner}/{repo}/branch_protections | jq '.[] | {branch_name, enable_push}'
```

## 4. Pull Request Operations

```bash
# Create PR
gitea_api POST /repos/{owner}/{repo}/pulls -d '{
  "title": "Feature: Add new feature",
  "body": "## Summary\n- Added X\n- Fixed Y",
  "head": "feature-branch", "base": "main", "labels": [1, 2]
}'

# List PRs (open / all)
gitea_api GET "/repos/{owner}/{repo}/pulls?state=open" | jq '.[] | {number, title, user: .user.login}'
gitea_api GET "/repos/{owner}/{repo}/pulls?state=all" | jq '.[] | {number, title, state}'

# Get PR details
gitea_api GET /repos/{owner}/{repo}/pulls/{index} | jq '{title, state, mergeable, body}'

# PR Review (approve / request changes / comment)
gitea_api POST /repos/{owner}/{repo}/pulls/{index}/reviews -d '{"event":"APPROVED","body":"LGTM!"}'
gitea_api POST /repos/{owner}/{repo}/pulls/{index}/reviews -d '{"event":"REQUEST_CHANGES","body":"Please fix..."}'
gitea_api POST /repos/{owner}/{repo}/pulls/{index}/reviews -d '{"event":"COMMENT","body":"Some notes..."}'

# List reviews
gitea_api GET /repos/{owner}/{repo}/pulls/{index}/reviews | jq '.[] | {id, user: .user.login, state}'

# Merge PR (merge / squash / rebase)
gitea_api POST /repos/{owner}/{repo}/pulls/{index}/merge -d '{"Do":"merge"}'
gitea_api POST /repos/{owner}/{repo}/pulls/{index}/merge -d '{"Do":"squash"}'
gitea_api POST /repos/{owner}/{repo}/pulls/{index}/merge -d '{"Do":"rebase"}'

# PR files changed
gitea_api GET /repos/{owner}/{repo}/pulls/{index}/files | jq '.[].filename'
```

## 5. Issue Operations

```bash
# Create issue
gitea_api POST /repos/{owner}/{repo}/issues -d '{
  "title": "Bug: Something broken",
  "body": "## Steps to reproduce\n1. ...",
  "labels": [1], "milestone": 1, "assignees": ["taipm"]
}'

# List issues (open / with label filter)
gitea_api GET "/repos/{owner}/{repo}/issues?state=open&type=issues" | jq '.[] | {number, title, state}'
gitea_api GET "/repos/{owner}/{repo}/issues?labels=bug&state=open" | jq '.[] | {number, title}'

# Update issue
gitea_api PATCH /repos/{owner}/{repo}/issues/{index} -d '{"state":"closed","title":"Updated title"}'

# Add comment
gitea_api POST /repos/{owner}/{repo}/issues/{index}/comments -d '{"body":"Comment text"}'
```

## 6. Labels & Milestones

```bash
# Create / list labels
gitea_api POST /repos/{owner}/{repo}/labels -d '{"name":"bug","color":"#ee0701","description":"Something is broken"}'
gitea_api GET /repos/{owner}/{repo}/labels | jq '.[] | {id, name, color}'

# Create / list milestones
gitea_api POST /repos/{owner}/{repo}/milestones -d '{"title":"v1.0.0","description":"First release","due_on":"2026-04-01T00:00:00Z"}'
gitea_api GET /repos/{owner}/{repo}/milestones | jq '.[] | {id, title, state, open_issues, closed_issues}'
```

## 7. Release & Tag Operations

```bash
# Create release
gitea_api POST /repos/{owner}/{repo}/releases -d '{
  "tag_name": "v1.0.0", "target_commitish": "main",
  "name": "Release v1.0.0", "body": "## Changelog\n- Feature A\n- Fix B",
  "draft": false, "prerelease": false
}'

# Upload release asset
source ~/.claude/skills/gitea-skill/.env
RELEASE_ID=1
curl -s -X POST \
  -H "Authorization: token $GITEA_TOKEN" \
  -F "attachment=@./build/app.zip" \
  "$GITEA_URL/api/v1/repos/{owner}/{repo}/releases/$RELEASE_ID/assets?name=app.zip"

# List releases / tags
gitea_api GET /repos/{owner}/{repo}/releases | jq '.[] | {id, tag_name, name, published_at}'
gitea_api GET /repos/{owner}/{repo}/tags | jq -r '.[].name'

# Delete tag
gitea_api DELETE /repos/{owner}/{repo}/tags/{tag}
```

## 8. File Content API

> No clone needed - operate on files directly via API.

```bash
# Read file
gitea_api GET /repos/{owner}/{repo}/contents/{filepath} | jq -r '.content' | base64 -d

# Create file
gitea_api POST /repos/{owner}/{repo}/contents/{filepath} -d '{
  "message": "Add new file",
  "content": "'$(echo -n "file content here" | base64)'"
}'

# Update file (get SHA first)
SHA=$(gitea_api GET /repos/{owner}/{repo}/contents/{filepath} | jq -r '.sha')
gitea_api PUT /repos/{owner}/{repo}/contents/{filepath} -d '{
  "message": "Update file",
  "content": "'$(echo -n "updated content" | base64)'",
  "sha": "'$SHA'"
}'

# Delete file
SHA=$(gitea_api GET /repos/{owner}/{repo}/contents/{filepath} | jq -r '.sha')
gitea_api DELETE /repos/{owner}/{repo}/contents/{filepath} -d '{"message":"Delete file","sha":"'$SHA'"}'

# List directory
gitea_api GET /repos/{owner}/{repo}/contents/{dirpath} | jq '.[] | {name, type, size}'
```

## 9. Search

```bash
# Search repos / users / issues
gitea_api GET "/repos/search?q=keyword&limit=20" | jq '.data[] | {full_name, description}'
gitea_api GET "/users/search?q=username" | jq '.data[] | {login, email}'
gitea_api GET "/repos/{owner}/{repo}/issues?type=issues&state=open&q=search+term" | jq '.[] | {number, title}'
```

## 10. Fork & Mirror

```bash
# Fork to personal / org
gitea_api POST /repos/{owner}/{repo}/forks -d '{}'
gitea_api POST /repos/{owner}/{repo}/forks -d '{"organization":"BITC"}'

# Mirror from GitHub
gitea_api POST /repos/migrate -d '{
  "clone_addr": "https://github.com/user/repo.git",
  "repo_name": "mirrored-repo", "repo_owner": "taipm",
  "mirror": true, "service": "github"
}'

# One-time import (no sync)
gitea_api POST /repos/migrate -d '{
  "clone_addr": "https://github.com/user/repo.git",
  "repo_name": "imported-repo", "repo_owner": "taipm",
  "mirror": false, "service": "github"
}'
```

## 11. Webhook Management

```bash
# Create webhook
gitea_api POST /repos/{owner}/{repo}/hooks -d '{
  "type": "gitea", "active": true,
  "config": {"url":"https://your-server.com/webhook","content_type":"json","secret":"your-secret"},
  "events": ["push", "pull_request", "issues"]
}'

# List / delete / test webhooks
gitea_api GET /repos/{owner}/{repo}/hooks | jq '.[] | {id, type, active, url: .config.url}'
gitea_api DELETE /repos/{owner}/{repo}/hooks/{id}
gitea_api POST /repos/{owner}/{repo}/hooks/{id}/tests
```

## 12. Gitea Actions (CI/CD)

Workflows go in `.gitea/workflows/` (NOT `.github/workflows/`).

```yaml
# .gitea/workflows/ci.yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: make build
      - run: make test
```

```bash
# List runners
gitea_api GET "/repos/{owner}/{repo}/actions/runners" | jq '.runners[] | {id, name, status}'

# Set / delete repo secret
gitea_api PUT /repos/{owner}/{repo}/actions/secrets/{secretname} -d '{"data":"secret-value"}'
gitea_api DELETE /repos/{owner}/{repo}/actions/secrets/{secretname}
```

## Pagination

Gitea defaults to 30 items/page, max 50. Use this helper for complete results:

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

# Usage
gitea_list /user/repos | jq -r '.[].full_name'
gitea_list "/orgs/BITC/repos" | jq -r '.[].full_name'
```

---

## API Quick Reference

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/user` | GET | Current user |
| `/user/repos` | GET/POST | User repositories |
| `/user/orgs` | GET | User organizations |
| `/orgs/{org}/repos` | GET/POST | Org repositories |
| `/repos/{o}/{r}` | GET/DELETE/PATCH | Repo CRUD |
| `/repos/{o}/{r}/branches` | GET/POST | Branches |
| `/repos/{o}/{r}/contents/{path}` | GET/POST/PUT/DELETE | File content |
| `/repos/{o}/{r}/pulls` | GET/POST | Pull requests |
| `/repos/{o}/{r}/pulls/{i}/merge` | POST | Merge PR |
| `/repos/{o}/{r}/pulls/{i}/reviews` | GET/POST | PR reviews |
| `/repos/{o}/{r}/issues` | GET/POST | Issues |
| `/repos/{o}/{r}/labels` | GET/POST | Labels |
| `/repos/{o}/{r}/milestones` | GET/POST | Milestones |
| `/repos/{o}/{r}/releases` | GET/POST | Releases |
| `/repos/{o}/{r}/hooks` | GET/POST | Webhooks |
| `/repos/{o}/{r}/actions/secrets/{n}` | PUT/DELETE | Action secrets |
| `/repos/{o}/{r}/forks` | POST | Fork repo |
| `/repos/migrate` | POST | Import/mirror |
| `/repos/search?q=` | GET | Search repos |
| `/users/search?q=` | GET | Search users |
