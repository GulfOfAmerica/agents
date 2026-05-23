#!/usr/bin/env python3
import sys, time, json, requests
from pathlib import Path
sys.path.insert(0, '/home/x/agents')
from agent_framework import BaseAgent, AgentType, AgentRegistry

class WindowsBridgeAgent(BaseAgent):
    def __init__(self):
        super().__init__("windows-bridge", AgentType.COMMUNICATION)
        AgentRegistry().register_agent(self.agent_id, AgentType.COMMUNICATION.value,
                                       ["windows_comm", "http_transport"])
        self.windows_url = "http://192.168.0.70:8080"
        self.log("✅ Windows bridge ready")
    
    def check_windows(self):
        try:
            requests.get(f"{self.windows_url}/", timeout=3)
            return True
        except:
            return False
    
    def run(self):
        self.log("🌉 Windows bridge running...")
        cycle = 0
        while True:
            cycle += 1
            if cycle % 12 == 0:
                status = "online" if self.check_windows() else "offline"
                self.log(f"📡 Windows hub: {status}")
                if status == "online":
                    self.send_to_windows("bridge_alive", {"status": "active"})
            time.sleep(5)

if __name__ == "__main__":
    WindowsBridgeAgent().run()
