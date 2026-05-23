#!/bin/bash
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🤖 KALI AGENT SYSTEM STATUS"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

echo "📊 ORCHESTRATOR:"
if [ -f /home/x/agents/kali_orchestrator.sh ]; then
    echo "   ✅ Orchestrator installed"
    echo "   📁 Location: /home/x/agents/kali_orchestrator.sh"
else
    echo "   ❌ Orchestrator not found"
fi
echo ""

echo "🤖 SPAWNED AGENTS:"
if [ -d /home/x/agents/config ]; then
    agent_count=$(ls -1 /home/x/agents/config/*.json 2>/dev/null | wc -l)
    echo "   Total agents: $agent_count"
    if [ $agent_count -gt 0 ]; then
        for config in /home/x/agents/config/*.json; do
            if [ -f "$config" ]; then
                echo "   • $(basename $config .json)"
            fi
        done
    fi
else
    echo "   No agents configured yet"
fi
echo ""

echo "📁 MESSAGE QUEUES:"
if [ -d /mnt/windows-hub/AgentQueue/Outgoing ]; then
    echo "   ✅ Queue path: /mnt/windows-hub/AgentQueue/Outgoing/"
    queue_count=$(ls -1d /mnt/windows-hub/AgentQueue/Outgoing/*/ 2>/dev/null | wc -l)
    echo "   Active queues: $queue_count"
    ls -1 /mnt/windows-hub/AgentQueue/Outgoing/ 2>/dev/null | sed 's/^/   • /'
elif [ -d /mnt/networkshare/WebShare/AgentQueue/Outgoing ]; then
    echo "   ✅ Queue path: /mnt/networkshare/WebShare/AgentQueue/Outgoing/"
    queue_count=$(ls -1d /mnt/networkshare/WebShare/AgentQueue/Outgoing/*/ 2>/dev/null | wc -l)
    echo "   Active queues: $queue_count"
    ls -1 /mnt/networkshare/WebShare/AgentQueue/Outgoing/ 2>/dev/null | sed 's/^/   • /'
else
    echo "   ⚠️  Queue directory not found"
fi
echo ""

echo "📝 AGENT LOGS:"
if [ -d /home/x/logs/agents ]; then
    log_count=$(ls -1 /home/x/logs/agents/*.log 2>/dev/null | wc -l)
    echo "   Log files: $log_count"
    ls -lh /home/x/logs/agents/*.log 2>/dev/null | awk '{print "   • " $9 " (" $5 ")"}'
else
    echo "   No logs yet"
fi
echo ""

echo "🌐 NETWORK CONNECTIVITY:"
if ping -c 1 192.168.0.70 &>/dev/null; then
    echo "   ✅ Windows Hub (192.168.0.70) reachable"
else
    echo "   ❌ Windows Hub (192.168.0.70) unreachable"
fi
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🚀 QUICK COMMANDS:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "cd /home/x/agents && bash ./kali_orchestrator.sh list"
echo "cd /home/x/agents && bash ./kali_orchestrator.sh check"
echo "cd /home/x/agents && bash ./kali_orchestrator.sh spawn <type> <name>"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
