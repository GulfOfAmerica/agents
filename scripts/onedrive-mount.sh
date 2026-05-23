#!/bin/bash
# OneDrive Auto-Mount Service Script

MOUNT_POINT="/mnt/onedrive"
REMOTE="onedrive:"
LOG_FILE="/home/x/agents/logs/onedrive-mount.log"

log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# Check if already mounted
if mountpoint -q "$MOUNT_POINT"; then
    log "✅ OneDrive already mounted at $MOUNT_POINT"
    exit 0
fi

# Check if rclone configured
if ! rclone listremotes | grep -q "onedrive:"; then
    log "❌ OneDrive not configured. Run: rclone config"
    exit 1
fi

# Mount OneDrive
log "🔗 Mounting OneDrive at $MOUNT_POINT..."
rclone mount "$REMOTE" "$MOUNT_POINT" \
    --vfs-cache-mode writes \
    --vfs-cache-max-age 48h \
    --vfs-read-chunk-size 128M \
    --vfs-read-chunk-size-limit off \
    --buffer-size 256M \
    --dir-cache-time 5m \
    --allow-other \
    --uid 1000 \
    --gid 1000 \
    --daemon \
    2>&1 | tee -a "$LOG_FILE"

sleep 2

if mountpoint -q "$MOUNT_POINT"; then
    log "✅ OneDrive mounted successfully"
    log "Access at: $MOUNT_POINT"
    ls -la "$MOUNT_POINT" 2>&1 | head -5 | tee -a "$LOG_FILE"
else
    log "❌ Mount failed"
    exit 1
fi
