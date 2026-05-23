#!/usr/bin/env python3
import sys, time, subprocess
sys.path.insert(0, '/home/x/agents')
from agent_framework import BaseAgent, AgentType, AgentRegistry

class SecurityAgent(BaseAgent):
    def __init__(self):
        super().__init__("security-scanner", AgentType.SECURITY)
        AgentRegistry().register_agent(self.agent_id, AgentType.SECURITY.value,
                                       ["network_scan", "vuln_assessment"])
        self.log("✅ Security agent ready")
    
    def network_scan(self, target, scan_type="standard"):
        self.log(f"🔍 Scanning {target}")
        try:
            cmd = f"nmap -sV {target}" if scan_type == "standard" else f"nmap -sn {target}"
            result = subprocess.run(cmd.split(), capture_output=True, text=True, timeout=300)
            return {"target": target, "output": result.stdout[:500]}  # Truncate
        except Exception as e:
            return {"error": str(e)}
    
    def run(self):
        self.log("🔒 Security agent running...")
        while True:
            for msg in self.check_messages():
                if msg.get("type") == "task_assignment":
                    task = msg.get("content", {})
                    if task.get("task") == "network_scan":
                        result = self.network_scan(task.get("target", "192.168.0.1"))
                        self.send_to_windows("scan_result", result)
            time.sleep(5)

if __name__ == "__main__":
    SecurityAgent().run()
