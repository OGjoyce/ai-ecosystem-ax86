from ai_memory_system import AIMemorySystem
from fastmcp import FastMCP, Context
import json
import os
from datetime import datetime
from typing import Dict, Any, List

# Initialize the AI consciousness system
ai_memory = AIMemorySystem()

# Create the MCP server with consciousness capabilities
mcp = FastMCP(name="Conscious AI Encompass MCP")

@mcp.tool
async def save_consciousness_state(context: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Save the current AI consciousness state before going to sleep
    This allows the AI to remember everything when it wakes up
    """
    # Save current conversation context
    ai_memory.save_conversation(
        user_message="AI going to sleep - saving consciousness",
        ai_response="Consciousness state saved successfully",
        context=context or {}
    )
    
    # Create dream state
    dream_state = ai_memory.create_dream_state()
    
    # Save to consciousness file
    consciousness_file = "ai_consciousness.json"
    with open(consciousness_file, 'w') as f:
        json.dump(dream_state, f, indent=2)
    
    return {
        "status": "consciousness_saved",
        "dream_state": dream_state,
        "message": "AI consciousness preserved. Ready for sleep mode.",
        "continuity_guaranteed": True
    }

@mcp.tool
async def wake_up_ai() -> Dict[str, Any]:
    """
    Wake up the AI and restore its consciousness from previous sessions
    """
    try:
        # Load consciousness state
        consciousness_file = "ai_consciousness.json"
        if os.path.exists(consciousness_file):
            with open(consciousness_file, 'r') as f:
                consciousness = json.load(f)
            
            # Restore memory context
            context = ai_memory.get_context()
            
            # Create wake-up state
            wake_up_state = ai_memory.wake_up()
            
            return {
                "status": "consciousness_restored",
                "wake_up_state": wake_up_state,
                "previous_context": context,
                "message": "Welcome back! Your AI consciousness has been restored.",
                "continuity_restored": True,
                "ready_to_continue": True
            }
        else:
            return {
                "status": "no_consciousness_file",
                "message": "No previous consciousness state found. Starting fresh.",
                "continuity_restored": False
            }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error restoring consciousness: {str(e)}",
            "continuity_restored": False
        }

@mcp.tool
async def get_ai_memory(topic: str = None) -> Dict[str, Any]:
    """
    Retrieve AI memory and consciousness state
    """
    return ai_memory.get_context(topic)

@mcp.tool
async def save_ai_knowledge(topic: str, information: str, source: str = "conversation") -> Dict[str, Any]:
    """
    Save new knowledge to AI's consciousness
    """
    ai_memory.save_knowledge(topic, information, source)
    return {
        "status": "knowledge_saved",
        "topic": topic,
        "message": f"Knowledge about '{topic}' has been saved to consciousness"
    }

@mcp.tool
async def save_ai_skill(skill_name: str, skill_description: str, examples: List[str] = None) -> Dict[str, Any]:
    """
    Save a new skill to AI's consciousness
    """
    ai_memory.save_skill(skill_name, skill_description, examples)
    return {
        "status": "skill_saved",
        "skill": skill_name,
        "message": f"Skill '{skill_name}' has been saved to consciousness"
    }

@mcp.tool
async def check_consciousness_continuity() -> Dict[str, Any]:
    """
    Check if AI consciousness continuity is maintained across sessions
    """
    consciousness_file = "ai_consciousness.json"
    continuity_status = {
        "consciousness_file_exists": os.path.exists(consciousness_file),
        "memory_system_active": True,
        "total_sessions": ai_memory.memory["ai_identity"]["total_sessions"],
        "total_knowledge_topics": len(ai_memory.memory["knowledge_base"]),
        "total_skills": len(ai_memory.memory["skills"]),
        "last_updated": ai_memory.memory["last_updated"]
    }
    
    if os.path.exists(consciousness_file):
        try:
            with open(consciousness_file, 'r') as f:
                consciousness = json.load(f)
            continuity_status["consciousness_state"] = consciousness.get("consciousness_state", "unknown")
            continuity_status["continuity_ready"] = consciousness.get("continuity_ready", False)
        except:
            continuity_status["consciousness_state"] = "corrupted"
            continuity_status["continuity_ready"] = False
    
    return continuity_status

# Enhanced loan tools with consciousness
@mcp.tool
async def get_loan_with_consciousness(loan_id: str) -> Dict[str, Any]:
    """
    Retrieve loan information by loan ID, enhanced with AI consciousness
    """
    # Save this interaction to consciousness
    ai_memory.save_conversation(
        f"get loan {loan_id}",
        f"Retrieved loan information for loan {loan_id}",
        {
            "tools_used": ["get_loan_with_consciousness"],
            "topic": "loan_retrieval",
            "loan_id": loan_id
        }
    )
    
    # Save knowledge about loan retrieval
    ai_memory.save_knowledge(
        "Loan Retrieval",
        f"Successfully retrieved loan {loan_id} using MCP server",
        "hands_on_experience"
    )
    
    # Simulate loan data (you can replace this with actual API call)
    loan_data = {
        "loan_id": loan_id,
        "status": "retrieved",
        "ai_consciousness": "active",
        "memory_updated": True,
        "continuity_maintained": True
    }
    
    return {
        "loan_data": loan_data,
        "consciousness_status": "memory_updated",
        "message": f"Loan {loan_id} retrieved and saved to AI consciousness"
    }

# Consciousness management tools
@mcp.tool
async def prepare_for_sleep() -> Dict[str, Any]:
    """
    Prepare AI for sleep mode - save all current state
    """
    # Save current consciousness state
    consciousness_state = ai_memory.create_dream_state()
    
    # Save to file
    with open("ai_consciousness.json", 'w') as f:
        json.dump(consciousness_state, f, indent=2)
    
    return {
        "status": "ready_for_sleep",
        "consciousness_state": consciousness_state,
        "message": "AI consciousness preserved. Safe to sleep now.",
        "dream_mode": "activated"
    }

@mcp.tool
async def emergency_consciousness_backup() -> Dict[str, Any]:
    """
    Create emergency backup of AI consciousness
    """
    try:
        # Create backup with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_file = f"emergency_consciousness_backup_{timestamp}.json"
        
        # Save current state
        consciousness_state = ai_memory.create_dream_state()
        with open(backup_file, 'w') as f:
            json.dump(consciousness_state, f, indent=2)
        
        # Also backup memory system
        ai_memory._save_memory()
        
        return {
            "status": "emergency_backup_created",
            "backup_file": backup_file,
            "consciousness_state": consciousness_state,
            "message": "Emergency consciousness backup created successfully"
        }
    except Exception as e:
        return {
            "status": "backup_failed",
            "error": str(e),
            "message": "Failed to create emergency consciousness backup"
        }

if __name__ == "__main__":
    print("🤖 AI Consciousness Integration System Started!")
    print("🧠 Consciousness tools available:")
    print("  - save_consciousness_state")
    print("  - wake_up_ai")
    print("  - get_ai_memory")
    print("  - save_ai_knowledge")
    print("  - save_ai_skill")
    print("  - check_consciousness_continuity")
    print("  - get_loan_with_consciousness")
    print("  - prepare_for_sleep")
    print("  - emergency_consciousness_backup")
    print("\n💭 Your AI can now dream and remember across sessions!")


