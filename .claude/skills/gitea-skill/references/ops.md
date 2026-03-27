# Gitea Server Operations

> Procedures for backup, restore, upgrade, and health check of Gitea at git.microai.club.

## Table of Contents

1. [Server Info](#server-info)
2. [Backup](#backup)
3. [Restore](#restore)
4. [Upgrade](#upgrade)
5. [Health Check](#health-check)
6. [Rollback](#rollback)

---

## Server Info

| Item | Value |
|------|-------|
| Host | git.microai.club |
| OS | Ubuntu 24.04.3 LTS (aarch64) |
| Database | SQLite3 |
| Binary | `/usr/local/bin/gitea` |
| Config | `/etc/gitea/app.ini` |
| Data dir | `/var/lib/gitea/data` |
| Service | `systemctl {start,stop,status} gitea` |
| Run as user | `git` |
| Architecture | linux-arm64 |

### Check current version

```bash
# Via API (no SSH needed)
source ~/.claude/skills/gitea-skill/.env
curl -s "$GITEA_URL/api/v1/version" | jq -r '.version'

# Via SSH
ssh git@git.microai.club '/usr/local/bin/gitea --version'
```

---

## Backup

### Full backup (database + repos + config)

```bash
# Stop Gitea first to ensure consistency
ssh git@git.microai.club 'sudo systemctl stop gitea'

# Backup SQLite database
ssh git@git.microai.club 'sudo mkdir -p /opt/backups && \
  sqlite3 /var/lib/gitea/data/gitea.db ".backup /opt/backups/gitea-db-$(date +%Y%m%d-%H%M).db"'

# Backup config
ssh git@git.microai.club 'sudo cp /etc/gitea/app.ini /opt/backups/app.ini.$(date +%Y%m%d)'

# Backup binary (useful before upgrade)
ssh git@git.microai.club 'sudo cp /usr/local/bin/gitea /opt/backups/gitea-bin.$(date +%Y%m%d)'

# Optional: backup all repos
ssh git@git.microai.club 'sudo tar czf /opt/backups/gitea-repos-$(date +%Y%m%d).tar.gz /var/lib/gitea/data/gitea-repositories'

# Restart Gitea
ssh git@git.microai.club 'sudo systemctl start gitea'
```

### Quick backup (database only, no downtime)

```bash
ssh git@git.microai.club 'sudo mkdir -p /opt/backups && \
  sqlite3 /var/lib/gitea/data/gitea.db ".backup /opt/backups/gitea-db-$(date +%Y%m%d-%H%M).db"'
```

### Using Gitea's built-in dump

```bash
ssh git@git.microai.club 'sudo -u git /usr/local/bin/gitea dump \
  -c /etc/gitea/app.ini \
  --file /opt/backups/gitea-dump-$(date +%Y%m%d).zip'
```

### List existing backups

```bash
ssh git@git.microai.club 'ls -lah /opt/backups/gitea-*'
```

---

## Restore

### Restore database from backup

```bash
# Stop Gitea
ssh git@git.microai.club 'sudo systemctl stop gitea'

# Restore SQLite (replace YYYYMMDD with actual date)
ssh git@git.microai.club 'sudo sqlite3 /var/lib/gitea/data/gitea.db ".restore /opt/backups/gitea-db-YYYYMMDD-HHMM.db"'

# Restart
ssh git@git.microai.club 'sudo systemctl start gitea'
```

### Restore from full dump

```bash
ssh git@git.microai.club 'sudo systemctl stop gitea && \
  cd /tmp && sudo unzip /opt/backups/gitea-dump-YYYYMMDD.zip && \
  sudo -u git /usr/local/bin/gitea restore -c /etc/gitea/app.ini --file /tmp/gitea-dump-YYYYMMDD.zip && \
  sudo systemctl start gitea'
```

---

## Upgrade

### Pre-flight checks

```bash
# Check current version
source ~/.claude/skills/gitea-skill/.env
CURRENT=$(curl -s "$GITEA_URL/api/v1/version" | jq -r '.version')
echo "Current: $CURRENT"

# Check latest release from Gitea downloads
LATEST=$(curl -s https://dl.gitea.com/gitea/version.json | jq -r '.latest.version')
echo "Latest: $LATEST"
```

### Patch upgrade (e.g., 1.25.3 -> 1.25.5)

Patch upgrades are safe: no database migration, no breaking changes.

```bash
# 1. Backup (always backup before upgrade)
ssh git@git.microai.club 'sudo mkdir -p /opt/backups && \
  sqlite3 /var/lib/gitea/data/gitea.db ".backup /opt/backups/gitea-pre-upgrade-$(date +%Y%m%d).db" && \
  sudo cp /usr/local/bin/gitea /usr/local/bin/gitea.bak'

# 2. Stop, upgrade, start
VERSION="1.25.5"  # Set target version
ssh git@git.microai.club "sudo systemctl stop gitea && \
  sudo wget -O /usr/local/bin/gitea https://dl.gitea.com/gitea/$VERSION/gitea-$VERSION-linux-arm64 && \
  sudo chmod +x /usr/local/bin/gitea && \
  sudo systemctl daemon-reload && \
  sudo systemctl start gitea"

# 3. Verify
curl -s "$GITEA_URL/api/v1/version" | jq -r '.version'
```

### Minor/major upgrade (e.g., 1.25.x -> 1.26.x)

Minor/major upgrades may include database migrations. Extra caution required.

```bash
# 1. Full backup (database + binary + config + repos)
ssh git@git.microai.club 'sudo mkdir -p /opt/backups && \
  sudo systemctl stop gitea && \
  sqlite3 /var/lib/gitea/data/gitea.db ".backup /opt/backups/gitea-pre-major-$(date +%Y%m%d).db" && \
  sudo cp /usr/local/bin/gitea /opt/backups/gitea-bin-pre-major.$(date +%Y%m%d) && \
  sudo cp /etc/gitea/app.ini /opt/backups/app.ini.pre-major.$(date +%Y%m%d)'

# 2. Download new version and start (migrations run automatically)
VERSION="1.26.0"  # Set target version
ssh git@git.microai.club "sudo wget -O /usr/local/bin/gitea https://dl.gitea.com/gitea/$VERSION/gitea-$VERSION-linux-arm64 && \
  sudo chmod +x /usr/local/bin/gitea && \
  sudo systemctl daemon-reload && \
  sudo systemctl start gitea"

# 3. Check logs for migration errors
ssh git@git.microai.club 'sudo journalctl -u gitea --since "5 minutes ago" --no-pager | tail -30'

# 4. Verify
curl -s "$GITEA_URL/api/v1/version" | jq -r '.version'
```

### Post-upgrade verification

```bash
# Check version
curl -s "$GITEA_URL/api/v1/version" | jq -r '.version'

# Check service status
ssh git@git.microai.club 'sudo systemctl status gitea --no-pager'

# Check logs for errors
ssh git@git.microai.club 'sudo journalctl -u gitea --since "5 minutes ago" --no-pager | grep -i error'

# Run doctor check
ssh git@git.microai.club 'sudo -u git /usr/local/bin/gitea doctor check -c /etc/gitea/app.ini'

# Test API
source ~/.claude/skills/gitea-skill/.env
curl -s -H "Authorization: token $GITEA_TOKEN" "$GITEA_URL/api/v1/user" | jq .login
```

---

## Health Check

```bash
source ~/.claude/skills/gitea-skill/.env

# API health
curl -s -o /dev/null -w "%{http_code}" "$GITEA_URL/api/v1/version"

# Version info
curl -s "$GITEA_URL/api/v1/version" | jq .

# Service status (via SSH)
ssh git@git.microai.club 'sudo systemctl status gitea --no-pager'

# Disk usage
ssh git@git.microai.club 'df -h /var/lib/gitea && du -sh /var/lib/gitea/data/gitea-repositories'

# Doctor check
ssh git@git.microai.club 'sudo -u git /usr/local/bin/gitea doctor check -c /etc/gitea/app.ini'

# Recent errors in log
ssh git@git.microai.club 'sudo journalctl -u gitea --since "1 hour ago" --no-pager | grep -i error | tail -10'
```

---

## Rollback

If an upgrade fails, restore the previous binary and database:

```bash
ssh git@git.microai.club 'sudo systemctl stop gitea && \
  sudo cp /usr/local/bin/gitea.bak /usr/local/bin/gitea && \
  sqlite3 /var/lib/gitea/data/gitea.db ".restore /opt/backups/gitea-pre-upgrade-YYYYMMDD.db" && \
  sudo systemctl start gitea'

# Verify rollback
source ~/.claude/skills/gitea-skill/.env
curl -s "$GITEA_URL/api/v1/version" | jq -r '.version'
```
