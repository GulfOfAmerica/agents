#!/bin/bash
echo "🤖 Starting Kali Multi-Agent System"
echo ""

# Start coordinator
python3 /home/x/agents/coordinator/coordinator_agent.py > /home/x/agents/logs/coordinator.log 2>&1 &
echo "✅ Coordinator: PID $!"
sleep 1

# Start security
python3 /home/x/agents/security/security_agent.py > /home/x/agents/logs/security.log 2>&1 &
echo "✅ Security: PID $!"
sleep 1

# Start Windows bridge
python3 /home/x/agents/communication/windows_bridge.py > /home/x/agents/logs/bridge.log 2>&1 &
echo "✅ Bridge: PID $!"

echo ""
echo "📊 Agents running!"
ps aux | grep "agent.py" | grep -v grep | awk '{print "   " $2 " - " $11}'
echo ""
echo "�� Monitor: tail -f /home/x/agents/logs/*.log"
echo "🛑 Stop: pkill -f 'agent.py'"
