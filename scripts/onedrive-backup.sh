#!/bin/bash
# OneDrive Automated Backup Script
# Account: hackinsacks@proton.me

set -e

ONEDRIVE_REMOTE="onedrive:"
LOG_FILE="/home/x/agents/logs/onedrive-backup-$(date +%Y%m%d-%H%M%S).log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
log "OneDrive Automated Backup - hackinsacks@proton.me"
log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
log ""

# Check if OneDrive is configured
if ! rclone listremotes | grep -q "onedrive:"; then
    log "❌ OneDrive not configured. Run: rclone config"
    exit 1
fi

# Test connection
log "Testing OneDrive connection..."
if rclone lsd "$ONEDRIVE_REMOTE" >/dev/null 2>&1; then
    log "✅ Connected to OneDrive"
else
    log "❌ Cannot connect to OneDrive"
    exit 1
fi

# Backup Priority 1: Security Research (Critical)
log ""
log "📁 Backing up Security Research..."
if [ -d "/mnt/storage-04/organized/security-research" ]; then
    rclone sync /mnt/storage-04/organized/security-research \
        "$ONEDRIVE_REMOTE/Backups/security-research" \
        --progress --transfers 4 --checkers 8 \
        --exclude ".git/**" --exclude "*.tmp" \
        2>&1 | tee -a "$LOG_FILE"
    log "✅ Security research backed up"
elif [ -d "/mnt/backup-hdd/organized/security-research" ]; then
    rclone sync /mnt/backup-hdd/organized/security-research \
        "$ONEDRIVE_REMOTE/Backups/security-research" \
        --progress --transfers 4 --checkers 8 \
        --exclude ".git/**" --exclude "*.tmp" \
        2>&1 | tee -a "$LOG_FILE"
    log "✅ Security research backed up"
fi

# Backup Priority 2: Active Projects (ArtificialAutism, Hancock)
log ""
log "📁 Backing up Active Projects..."
if [ -d "/home/x/ArtificialAutism" ]; then
    rclone sync /home/x/ArtificialAutism \
        "$ONEDRIVE_REMOTE/Backups/ArtificialAutism" \
        --progress --transfers 4 --checkers 8 \
        --exclude ".git/**" --exclude "__pycache__/**" --exclude "*.pyc" \
        2>&1 | tee -a "$LOG_FILE"
    log "✅ ArtificialAutism backed up"
fi

if [ -d "/home/x/Hancock" ]; then
    rclone sync /home/x/Hancock \
        "$ONEDRIVE_REMOTE/Backups/Hancock" \
        --progress --transfers 4 --checkers 8 \
        --exclude ".git/**" \
        2>&1 | tee -a "$LOG_FILE"
    log "✅ Hancock backed up"
fi

# Backup Priority 3: Agents Configuration
log ""
log "📁 Backing up Agents Configuration..."
if [ -d "/home/x/agents/config" ]; then
    rclone sync /home/x/agents/config \
        "$ONEDRIVE_REMOTE/Backups/agents-config" \
        --progress \
        2>&1 | tee -a "$LOG_FILE"
    log "✅ Agents config backed up"
fi

# Backup Priority 4: Critical Documentation
log ""
log "📁 Backing up Documentation..."
rclone copy /home/x/HANCOCK_AGENT_GUIDE.md "$ONEDRIVE_REMOTE/Backups/docs/" 2>&1 | tee -a "$LOG_FILE"
rclone copy /home/x/NETWORK_DISK_INVENTORY_2026-05-18.md "$ONEDRIVE_REMOTE/Backups/docs/" 2>&1 | tee -a "$LOG_FILE"
rclone copy /home/x/STORAGE_OPTIMIZATION_STATUS.md "$ONEDRIVE_REMOTE/Backups/docs/" 2>&1 | tee -a "$LOG_FILE"
rclone copy /home/x/MASTER_STORAGE_SUMMARY.md "$ONEDRIVE_REMOTE/Backups/docs/" 2>&1 | tee -a "$LOG_FILE"
log "✅ Documentation backed up"

# Backup Priority 5: Master Index Metadata
log ""
log "📁 Backing up MASTER_INDEX..."
if [ -d "/mnt/backup-hdd/MASTER_INDEX" ]; then
    rclone sync /mnt/backup-hdd/MASTER_INDEX \
        "$ONEDRIVE_REMOTE/Backups/MASTER_INDEX" \
        --progress \
        2>&1 | tee -a "$LOG_FILE"
    log "✅ MASTER_INDEX backed up"
fi

log ""
log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
log "✅ OneDrive Backup Complete"
log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
log ""
log "Check cloud storage:"
log "  rclone lsd onedrive:Backups"
log ""
log "Log file: $LOG_FILE"
