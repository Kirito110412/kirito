from typing import TypedDict, Optional, List, Dict, Any
from pydantic import BaseModel

class AgentState(TypedDict):
    """LangGraph State Definition."""
    messages: List[Dict[str, Any]]
    current_soul: str
    active_skills: List[str]
    context: Dict[str, Any]
    error: Optional[str]
    next_action: Optional[str]

class ActionResponse(BaseModel):
    action: str
    data: Dict[str, Any]
