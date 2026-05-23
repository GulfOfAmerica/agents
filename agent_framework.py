#!/usr/bin/env python3
"""Multi-Agent Collaboration Framework"""
import json, os, time, uuid
from datetime import datetime
from pathlib import Path
from enum import Enum

class AgentType(Enum):
    COORDINATOR = "coordinator"
    SECURITY = "security"
    DEVELOPMENT = "development"
    ANALYSIS = "analysis"
    COMMUNICATION = "communication"

class MessagePriority(Enum):
    LOW, NORMAL, HIGH, URGENT = 1, 2, 3, 4

class AgentMessage:
    def __init__(self, from_agent, to_agent, message_type, content, priority=MessagePriority.NORMAL):
        self.id = str(uuid.uuid4())
        self.from_agent = from_agent
        self.to_agent = to_agent
        self.message_type = message_type
        self.content = content
        self.priority = priority.value
        self.timestamp = datetime.now().isoformat()
        self.status = "pending"
    
    def to_dict(self):
        return {"id": self.id, "from": self.from_agent, "to": self.to_agent,
                "type": self.message_type, "content": self.content,
                "priority": self.priority, "timestamp": self.timestamp, "status": self.status}

class BaseAgent:
    def __init__(self, agent_id, agent_type):
        self.agent_id = agent_id
        self.agent_type = agent_type
        self.base_path = Path("/home/x/agents")
        self.messages_path = self.base_path / "shared/messages"
        self.log_path = self.base_path / f"logs/{agent_id}.log"
        self.messages_path.mkdir(parents=True, exist_ok=True)
        self.log(f"Agent {agent_id} initialized")
    
    def log(self, message, level="INFO"):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] [{self.agent_id}] {message}\n"
        with open(self.log_path, "a") as f:
            f.write(log_entry)
        print(f"{log_entry.strip()}")
    
    def send_message(self, to_agent, message_type, content, priority=MessagePriority.NORMAL):
        msg = AgentMessage(self.agent_id, to_agent, message_type, content, priority)
        msg_file = self.messages_path / f"{msg.id}.json"
        with open(msg_file, "w") as f:
            json.dump(msg.to_dict(), f, indent=2)
        self.log(f"Sent {message_type} to {to_agent}")
        return msg.id
    
    def check_messages(self):
        messages = []
        for msg_file in self.messages_path.glob("*.json"):
            try:
                with open(msg_file, "r") as f:
                    msg = json.load(f)
                if (msg.get("to") == self.agent_id or msg.get("to") == "ALL") and msg.get("status") == "pending":
                    messages.append(msg)
                    msg["status"] = "read"
                    with open(msg_file, "w") as f:
                        json.dump(msg, f, indent=2)
            except: pass
        return messages
    
    def send_to_windows(self, message_type, content):
        msg = {"from": f"kali-{self.agent_id}", "to": "windows",
               "type": message_type, "content": content,
               "timestamp": datetime.now().isoformat()}
        Path(f"/home/x/TO_WINDOWS_{self.agent_id}_{int(time.time())}.json").write_text(json.dumps(msg, indent=2))
        self.log(f"Sent to Windows: {message_type}")

class AgentRegistry:
    def __init__(self):
        self.registry_file = Path("/home/x/agents/shared/agent_registry.json")
        self.agents = json.loads(self.registry_file.read_text()) if self.registry_file.exists() else {}
    
    def register_agent(self, agent_id, agent_type, capabilities):
        self.agents[agent_id] = {"type": agent_type, "capabilities": capabilities,
                                  "status": "active", "last_seen": datetime.now().isoformat()}
        self.registry_file.write_text(json.dumps(self.agents, indent=2))
