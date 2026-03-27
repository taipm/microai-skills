# Gitea Skill v2.0

> Skill cho Claude Code tương tác với Gitea self-hosted tại https://git.microai.club (Gitea 1.25+)

## Tổng quan

Skill này cung cấp đầy đủ các thao tác với Gitea thông qua API, tương tự `gh` CLI của GitHub. Được thiết kế để Claude Code có thể tự động thực hiện các tác vụ Git mà không cần sử dụng CLI `tea`.

## Tính năng

| Nhóm | Thao tác |
|------|----------|
| **Repository** | Tạo, liệt kê, clone, push, xóa repo (cá nhân + tổ chức) |
| **Organization** | Quản lý repo, thành viên, nhóm trong tổ chức |
| **Branch** | Tạo/xóa nhánh, quy tắc bảo vệ nhánh |
| **Pull Request** | Tạo PR, đánh giá (approve/request changes), merge (merge/squash/rebase) |
| **Issue** | Tạo/cập nhật issue, bình luận, lọc theo nhãn/trạng thái |
| **Label & Milestone** | Tạo/quản lý nhãn và mốc cho theo dõi dự án |
| **Release & Tag** | Tạo phiên bản, tải lên tài nguyên, quản lý thẻ |
| **File Content** | Đọc/tạo/sửa/xóa file trực tiếp qua API (không cần clone) |
| **Search** | Tìm kiếm repos, người dùng, issues |
| **Fork & Mirror** | Fork repo, nhập/đồng bộ từ GitHub |
| **Webhook** | Tạo/quản lý/kiểm tra webhooks |
| **Gitea Actions** | Quy trình CI/CD, quản lý secrets |
| **Pagination** | Hàm hỗ trợ tự động lấy tất cả trang |

## Cài đặt

### 1. Tạo Personal Access Token

Truy cập: https://git.microai.club/user/settings/applications

### 2. Cấu hình .env

```bash
cp .env.example .env
# Sửa GITEA_TOKEN trong .env
```

### 3. Kiểm tra

```bash
source .env
curl -s -H "Authorization: token $GITEA_TOKEN" "$GITEA_URL/api/v1/user" | jq .login
```

## Sử dụng nhanh

```bash
# Nạp biến môi trường
source ~/.claude/skills/gitea-skill/.env

# Định nghĩa hàm hỗ trợ
gitea_api() {
  local method="${1:-GET}" endpoint="$2"; shift 2
  curl -s -X "$method" \
    -H "Authorization: token $GITEA_TOKEN" \
    -H "Content-Type: application/json" \
    "$@" "$GITEA_URL/api/v1$endpoint"
}

# Ví dụ
gitea_api GET /user/repos | jq -r '.[].full_name'
gitea_api POST /user/repos -d '{"name":"test","private":true,"auto_init":true}'
gitea_api GET /repos/taipm/test/contents/README.md | jq -r '.content' | base64 -d
```

## Cấu trúc file

```
gitea-skill/
├── SKILL.md        # Tài liệu chính (Claude Code đọc khi skill được kích hoạt)
├── README.md       # Tài liệu tham khảo
├── .env.example    # Mẫu cấu hình
├── .env            # Cấu hình thật (đã gitignore)
├── .gitignore      # Bảo vệ .env
└── LICENSE.txt     # Apache 2.0
```

## Danh sách API Endpoints

### Cốt lõi

| Endpoint | Phương thức | Mô tả |
|----------|-------------|-------|
| `/user` | GET | Thông tin người dùng hiện tại |
| `/user/repos` | GET/POST | Repos cá nhân |
| `/user/orgs` | GET | Danh sách tổ chức |

### Kho mã nguồn (Repository)

| Endpoint | Phương thức | Mô tả |
|----------|-------------|-------|
| `/repos/{o}/{r}` | GET/PATCH/DELETE | Chi tiết repo |
| `/repos/{o}/{r}/branches` | GET/POST | Quản lý nhánh |
| `/repos/{o}/{r}/branch_protections` | GET/POST | Bảo vệ nhánh |
| `/repos/{o}/{r}/contents/{path}` | GET/POST/PUT/DELETE | API nội dung file |
| `/repos/{o}/{r}/tags` | GET | Thẻ phiên bản |

### Tổ chức (Organization)

| Endpoint | Phương thức | Mô tả |
|----------|-------------|-------|
| `/orgs/{org}/repos` | GET/POST | Repos của tổ chức |
| `/orgs/{org}/members` | GET | Thành viên tổ chức |
| `/orgs/{org}/teams` | GET | Nhóm trong tổ chức |

### Yêu cầu kéo (Pull Request)

| Endpoint | Phương thức | Mô tả |
|----------|-------------|-------|
| `/repos/{o}/{r}/pulls` | GET/POST | Yêu cầu kéo |
| `/repos/{o}/{r}/pulls/{i}/merge` | POST | Hợp nhất PR |
| `/repos/{o}/{r}/pulls/{i}/reviews` | GET/POST | Đánh giá PR |
| `/repos/{o}/{r}/pulls/{i}/files` | GET | Các file thay đổi |

### Vấn đề & Theo dõi (Issue & Tracking)

| Endpoint | Phương thức | Mô tả |
|----------|-------------|-------|
| `/repos/{o}/{r}/issues` | GET/POST | Vấn đề |
| `/repos/{o}/{r}/issues/{i}/comments` | GET/POST | Bình luận |
| `/repos/{o}/{r}/labels` | GET/POST | Nhãn |
| `/repos/{o}/{r}/milestones` | GET/POST | Mốc dự án |

### Phiên bản (Release)

| Endpoint | Phương thức | Mô tả |
|----------|-------------|-------|
| `/repos/{o}/{r}/releases` | GET/POST | Phiên bản |
| `/repos/{o}/{r}/releases/{id}/assets` | POST | Tải lên tài nguyên |

### Khác

| Endpoint | Phương thức | Mô tả |
|----------|-------------|-------|
| `/repos/{o}/{r}/hooks` | GET/POST | Webhooks |
| `/repos/{o}/{r}/forks` | POST | Fork repo |
| `/repos/{o}/{r}/actions/secrets/{name}` | PUT/DELETE | Bí mật cho Actions |
| `/repos/migrate` | POST | Nhập/đồng bộ repo |
| `/repos/search?q=` | GET | Tìm kiếm repos |
| `/users/search?q=` | GET | Tìm kiếm người dùng |

## Khác biệt với GitHub

| | GitHub | Gitea |
|---|--------|-------|
| Quy trình CI/CD | `.github/workflows/` | `.gitea/workflows/` |
| Tạo repo khi push | Có | Không (phải tạo qua API trước) |
| Đường dẫn API | `api.github.com` | `{host}/api/v1` |
| Công cụ dòng lệnh | `gh` | `tea` hoặc curl |
| Header xác thực | `Bearer` | `token` |
| Tài liệu Swagger | Không | `{host}/api/swagger` |

## Bảo mật

- **Không bao giờ** hiển thị `$GITEA_TOKEN` trực tiếp
- **Không** nhúng token vào git remote URL
- `.env` được gitignore — giữ nguyên như vậy
- Dùng token có phạm vi quyền tối thiểu
- Tài liệu Swagger: https://git.microai.club/api/swagger

## Lịch sử phiên bản

- **v2.0.0** (2026-03-27): Hỗ trợ đầy đủ API — tổ chức, nhánh, đánh giá PR, phiên bản, nội dung file, tìm kiếm, fork/đồng bộ, webhooks, nhãn, mốc dự án, Gitea Actions, phân trang
- **v1.0.0**: Các thao tác cơ bản với repo/PR/issue

## Giấy phép

Apache 2.0
