#!/usr/bin/env python3
import sys, time
sys.path.insert(0, '/home/x/agents')
from agent_framework import BaseAgent, AgentType, MessagePriority, AgentRegistry

class CoordinatorAgent(BaseAgent):
    def __init__(self):
        super().__init__("coordinator", AgentType.COORDINATOR)
        self.registry = AgentRegistry()
        self.registry.register_agent(self.agent_id, AgentType.COORDINATOR.value,
                                     ["orchestration", "task_delegation", "windows_comm"])
        self.log("✅ Coordinator ready for Windows collaboration")
    
    def sync_with_windows(self):
        self.send_to_windows("coordinator_ready", {
            "kali_agents": list(self.registry.agents.keys()),
            "status": "online", "ready_for_collaboration": True
        })
        self.log("📡 Synced with Windows")
    
    def run(self):
        self.log("🎯 Starting coordinator...")
        self.sync_with_windows()
        cycle = 0
        while True:
            cycle += 1
            messages = self.check_messages()
            for msg in messages:
                self.log(f"📥 Message: {msg.get('type')} from {msg.get('from')}")
            if cycle % 6 == 0:
                self.sync_with_windows()
            time.sleep(5)

if __name__ == "__main__":
    CoordinatorAgent().run()
