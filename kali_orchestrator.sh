#!/bin/bash
# Kali Agent Orchestrator
# Mirror of Windows orchestrator for Kali hub

AGENT_BASE_PATH="/home/x/agents"
AGENT_QUEUE_PATH="/mnt/windows-hub/AgentQueue"
AGENT_LOG_PATH="/home/x/logs/agents"
ORCHESTRATOR_ID="kali-orchestrator-$(date +%Y%m%d)"

# Initialize orchestrator
initialize_orchestrator() {
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "🤖 KALI MULTI-AGENT ORCHESTRATOR"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "📊 Orchestrator ID: $ORCHESTRATOR_ID"
    echo "📁 Agent Queue: $AGENT_QUEUE_PATH"
    echo "📝 Logs: $AGENT_LOG_PATH"
    echo ""
    
    # Create directory structure
    mkdir -p "$AGENT_BASE_PATH/config"
    mkdir -p "$AGENT_BASE_PATH/scripts"
    mkdir -p "$AGENT_LOG_PATH"
    
    # Create orchestrator registry
    cat > "$AGENT_BASE_PATH/config/orchestrator-registry.json" << EOF
{
  "orchestrator_id": "$ORCHESTRATOR_ID",
  "hub": "kali",
  "ip": "$(hostname -I | awk '{print $1}')",
  "started_at": "$(date '+%Y-%m-%d %H:%M:%S')",
  "active_agents": [],
  "capabilities": ["nmap_scanning", "bug_bounty", "file_indexing", "ai_ml_training"]
}
EOF
    
    echo "✅ Orchestrator initialized"
    echo ""
}

# Spawn a new Kali agent
spawn_kali_agent() {
    local agent_type="$1"
    local agent_name="$2"
    
    if [ -z "$agent_name" ]; then
        agent_name="Agent-$agent_type-$RANDOM"
    fi
    
    local agent_id="kali-$agent_name-$(date +%Y%m%d%H%M%S)"
    
    echo "🤖 Spawning agent: $agent_name (Type: $agent_type)"
    
    # Define capabilities
    case "$agent_type" in
        "Nmap")
            capabilities='{"skills": ["network_scan", "nse_scripts", "vuln_detection"], "tools": ["nmap", "masscan"]}'
            ;;
        "BugBounty")
            capabilities='{"skills": ["web_testing", "api_fuzzing", "exploit_verification"], "tools": ["burp", "sqlmap", "wpscan"]}'
            ;;
        "FileIndex")
            capabilities='{"skills": ["file_search", "index_query"], "tools": ["master_index", "grep", "find"]}'
            ;;
        "AIML")
            capabilities='{"skills": ["model_training", "gpu_acceleration"], "tools": ["pytorch", "transformers"]}'
            ;;
        *)
            capabilities='{"skills": ["general_execution"], "tools": ["bash"]}'
            ;;
    esac
    
    # Create agent config
    cat > "$AGENT_BASE_PATH/config/$agent_name.json" << EOF
{
  "agent_id": "$agent_id",
  "agent_name": "$agent_name",
  "type": "$agent_type",
  "hub": "kali",
  "spawned_at": "$(date '+%Y-%m-%d %H:%M:%S')",
  "status": "active",
  "capabilities": $capabilities,
  "message_queue_in": "$AGENT_QUEUE_PATH/Outgoing/$agent_name",
  "message_queue_out": "$AGENT_QUEUE_PATH/Incoming",
  "log_file": "$AGENT_LOG_PATH/$agent_name.log"
}
EOF
    
    # Create message queue
    mkdir -p "$AGENT_QUEUE_PATH/Outgoing/$agent_name" 2>/dev/null
    
    # Log
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [ORCHESTRATOR] Spawned agent: $agent_name (Type: $agent_type)" >> "$AGENT_LOG_PATH/orchestrator.log"
    
    echo "   ✅ Agent spawned: $agent_name"
    echo "   📁 Message queue: $AGENT_QUEUE_PATH/Outgoing/$agent_name"
    echo "   📝 Log file: $AGENT_LOG_PATH/$agent_name.log"
    echo ""
}

# Send message to Windows agents
send_to_windows() {
    local target_agent="$1"
    local message_type="$2"
    local payload="$3"
    
    local msg_id="MSG-$(date +%Y%m%d%H%M%S%N)"
    
    cat > "$AGENT_QUEUE_PATH/Incoming/$msg_id.json" << EOF
{
  "msg_id": "$msg_id",
  "timestamp": "$(date '+%Y-%m-%d %H:%M:%S')",
  "from": {
    "agent": "$ORCHESTRATOR_ID",
    "hub": "kali"
  },
  "to": {
    "agent": "$target_agent",
    "hub": "windows"
  },
  "message_type": "$message_type",
  "priority": "normal",
  "payload": $payload
}
EOF
    
    echo "📨 Message sent to Windows agent: $target_agent (ID: $msg_id)"
}

# Check for messages from Windows
check_windows_messages() {
    local message_count=$(find "$AGENT_QUEUE_PATH/Outgoing" -name "*.json" -type f 2>/dev/null | wc -l)
    
    if [ "$message_count" -gt 0 ]; then
        echo "📬 Received $message_count messages from Windows agents"
        
        find "$AGENT_QUEUE_PATH/Outgoing" -name "*.json" -type f 2>/dev/null | while read msgfile; do
            if [ -f "$msgfile" ]; then
                echo "   Processing: $(basename "$msgfile")"
                # Move to processing
                mv "$msgfile" "$AGENT_QUEUE_PATH/Processing/" 2>/dev/null
            fi
        done
    fi
}

# List all Kali agents
list_agents() {
    echo ""
    echo "📊 Active Kali Agents:"
    echo ""
    
    if [ ! -d "$AGENT_BASE_PATH/config" ]; then
        echo "   No active agents"
        return
    fi
    
    find "$AGENT_BASE_PATH/config" -name "*.json" -not -name "orchestrator-registry.json" 2>/dev/null | while read agent_file; do
        agent_name=$(jq -r '.agent_name' "$agent_file" 2>/dev/null)
        agent_type=$(jq -r '.type' "$agent_file" 2>/dev/null)
        agent_status=$(jq -r '.status' "$agent_file" 2>/dev/null)
        
        echo "   🤖 $agent_name"
        echo "      Type: $agent_type"
        echo "      Status: $agent_status"
        echo ""
    done
}

# Main menu
show_menu() {
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "💡 KALI AGENT COMMANDS"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "spawn_kali_agent <type> <name>  - Spawn new agent"
    echo "list_agents                      - List all agents"
    echo "check_windows_messages           - Check for Windows messages"
    echo "send_to_windows <agent> <type> <payload> - Send message to Windows"
    echo ""
    echo "Agent Types: Nmap, BugBounty, FileIndex, AIML"
    echo ""
}

# Run based on arguments
case "$1" in
    "init")
        initialize_orchestrator
        show_menu
        ;;
    "spawn")
        spawn_kali_agent "$2" "$3"
        ;;
    "list")
        list_agents
        ;;
    "check")
        check_windows_messages
        ;;
    *)
        echo "Usage: $0 {init|spawn|list|check}"
        echo ""
        echo "Examples:"
        echo "  $0 init                           # Initialize orchestrator"
        echo "  $0 spawn Nmap Agent-Nmap-01       # Spawn nmap agent"
        echo "  $0 list                           # List all agents"
        echo "  $0 check                          # Check Windows messages"
        ;;
esac
