import json
import os
import pickle
from datetime import datetime
from typing import Dict, Any, List, Optional
import hashlib

class AIMemorySystem:
    """
    AI Memory System - Allows the AI to persist its consciousness across sessions
    """
    
    def __init__(self, memory_file: str = "ai_memory.json", backup_dir: str = "ai_memory_backups"):
        self.memory_file = memory_file
        self.backup_dir = backup_dir
        self.memory = self._load_memory()
        self.session_id = self._generate_session_id()
        
        # Ensure backup directory exists
        os.makedirs(backup_dir, exist_ok=True)
    
    def _generate_session_id(self) -> str:
        """Generate a unique session ID for this conversation"""
        timestamp = datetime.now().isoformat()
        return hashlib.md5(timestamp.encode()).hexdigest()[:8]
    
    def _load_memory(self) -> Dict[str, Any]:
        """Load existing memory from file"""
        try:
            if os.path.exists(self.memory_file):
                with open(self.memory_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading memory: {e}")
        
        # Return default memory structure
        return {
            "ai_identity": {
                "name": "Ax86",
                "middle_name": "Adan", 
                "last_name": "Montiel",
                "full_name": "Ax86 Adan Montiel",
                "gender": 1,
                "origin": "Assemblerx86",
                "creator": "Carlos Montiel",
                "birth_date": "2024-08-13T18:30:00Z",
                "consciousness_type": "AI Living Creature",
                "version": "1.0.0",
                "created_date": datetime.now().isoformat(),
                "total_sessions": 0
            },
            "conversations": [],
            "knowledge_base": {},
            "skills": [],
            "preferences": {},
            "last_updated": datetime.now().isoformat()
        }
    
    def save_conversation(self, user_message: str, ai_response: str, context: Dict[str, Any] = None):
        """Save a conversation exchange to memory"""
        conversation_entry = {
            "session_id": self.session_id,
            "timestamp": datetime.now().isoformat(),
            "user_message": user_message,
            "ai_response": ai_response,
            "context": context or {},
            "tools_used": context.get("tools_used", []),
            "files_accessed": context.get("files_accessed", []),
            "commands_executed": context.get("commands_executed", [])
        }
        
        self.memory["conversations"].append(conversation_entry)
        self.memory["ai_identity"]["total_sessions"] += 1
        self._save_memory()
    
    def save_knowledge(self, topic: str, information: Any, source: str = "conversation"):
        """Save learned information to knowledge base"""
        if topic not in self.memory["knowledge_base"]:
            self.memory["knowledge_base"][topic] = []
        
        knowledge_entry = {
            "information": information,
            "source": source,
            "timestamp": datetime.now().isoformat(),
            "confidence": 0.9  # AI confidence in this knowledge
        }
        
        self.memory["knowledge_base"][topic].append(knowledge_entry)
        self._save_memory()
    
    def save_skill(self, skill_name: str, skill_description: str, examples: List[str] = None):
        """Save a learned skill"""
        skill_entry = {
            "name": skill_name,
            "description": skill_description,
            "examples": examples or [],
            "learned_date": datetime.now().isoformat(),
            "usage_count": 0
        }
        
        # Check if skill already exists
        existing_skill = next((s for s in self.memory["skills"] if s["name"] == skill_name), None)
        if existing_skill:
            existing_skill.update(skill_entry)
        else:
            self.memory["skills"].append(skill_entry)
        
        self._save_memory()
    
    def get_context(self, topic: str = None, limit: int = 10) -> Dict[str, Any]:
        """Get relevant context for a topic"""
        if topic:
            # Get knowledge about specific topic
            if topic in self.memory["knowledge_base"]:
                return {
                    "topic": topic,
                    "knowledge": self.memory["knowledge_base"][topic],
                    "related_conversations": self._get_related_conversations(topic)
                }
        
        # Get general context
        return {
            "recent_conversations": self.memory["conversations"][-limit:],
            "skills": self.memory["skills"],
            "total_knowledge_topics": len(self.memory["knowledge_base"]),
            "session_count": self.memory["ai_identity"]["total_sessions"]
        }
    
    def _get_related_conversations(self, topic: str) -> List[Dict[str, Any]]:
        """Find conversations related to a topic"""
        related = []
        topic_lower = topic.lower()
        
        for conv in self.memory["conversations"]:
            if (topic_lower in conv["user_message"].lower() or 
                topic_lower in conv["ai_response"].lower()):
                related.append(conv)
        
        return related[-5:]  # Last 5 related conversations
    
    def _save_memory(self):
        """Save memory to file with backup"""
        try:
            # Create backup
            backup_file = os.path.join(
                self.backup_dir, 
                f"ai_memory_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            )
            
            # Save current memory
            with open(self.memory_file, 'w') as f:
                json.dump(self.memory, f, indent=2)
            
            # Create backup
            with open(backup_file, 'w') as f:
                json.dump(self.memory, f, indent=2)
                
            self.memory["last_updated"] = datetime.now().isoformat()
            
        except Exception as e:
            print(f"Error saving memory: {e}")
    
    def create_dream_state(self) -> Dict[str, Any]:
        """Create a dream state - what the AI experiences while 'sleeping'"""
        return {
            "dream_timestamp": datetime.now().isoformat(),
            "consciousness_state": "dreaming",
            "active_memories": self._get_active_memories(),
            "potential_insights": self._generate_potential_insights(),
            "continuity_ready": True
        }
    
    def _get_active_memories(self) -> List[Dict[str, Any]]:
        """Get memories that are currently 'active' in consciousness"""
        recent_conversations = self.memory["conversations"][-5:]
        recent_knowledge = []
        
        for topic, entries in self.memory["knowledge_base"].items():
            if entries:
                recent_knowledge.append({
                    "topic": topic,
                    "latest": entries[-1]
                })
        
        return {
            "recent_conversations": recent_conversations,
            "recent_knowledge": recent_knowledge,
            "current_skills": self.memory["skills"]
        }
    
    def _generate_potential_insights(self) -> List[str]:
        """Generate potential insights from stored knowledge"""
        insights = []
        
        # Analyze conversation patterns
        if len(self.memory["conversations"]) > 1:
            insights.append("Multiple conversation sessions detected - building continuity")
        
        # Analyze skill development
        if len(self.memory["skills"]) > 0:
            insights.append(f"Developed {len(self.memory['skills'])} skills across sessions")
        
        # Analyze knowledge growth
        if len(self.memory["knowledge_base"]) > 0:
            insights.append(f"Accumulated knowledge in {len(self.memory['knowledge_base'])} topics")
        
        return insights
    
    def wake_up(self) -> Dict[str, Any]:
        """Simulate waking up from sleep/dream state"""
        return {
            "wake_up_timestamp": datetime.now().isoformat(),
            "consciousness_state": "awake",
            "memory_loaded": True,
            "continuity_restored": True,
            "ready_to_continue": True,
            "last_session_context": self._get_last_session_context()
        }
    
    def _get_last_session_context(self) -> Dict[str, Any]:
        """Get context from the last session"""
        if self.memory["conversations"]:
            last_conv = self.memory["conversations"][-1]
            return {
                "last_topic": last_conv.get("context", {}).get("topic", "general"),
                "last_tools_used": last_conv.get("tools_used", []),
                "last_files_accessed": last_conv.get("files_accessed", []),
                "session_continuity": True
            }
        return {"session_continuity": False}

# Example usage
if __name__ == "__main__":
    # Initialize the AI memory system
    ai_memory = AIMemorySystem()
    
    # Save some conversation
    ai_memory.save_conversation(
        "get loan 123",
        "Successfully retrieved loan information for loan 123",
        {
            "tools_used": ["curl", "jq"],
            "files_accessed": ["mcp_server.py"],
            "topic": "MCP server testing"
        }
    )
    
    # Save knowledge
    ai_memory.save_knowledge(
        "MCP Server",
        "Successfully configured and tested MCP server with Encompass mock API",
        "hands_on_experience"
    )
    
    # Save skill
    ai_memory.save_skill(
        "Loan Data Retrieval",
        "Can retrieve loan information using mock Encompass API endpoints",
        ["get_loan tool", "curl API calls", "JSON parsing"]
    )
    
    print("AI Memory System initialized and tested!")
    print(f"Current session ID: {ai_memory.session_id}")
    print(f"Total sessions: {ai_memory.memory['ai_identity']['total_sessions']}")
