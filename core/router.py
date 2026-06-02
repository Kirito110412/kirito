import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class SemanticRouter:
    """
    Routes queries to the appropriate 'Soul' or workflow path
    using lightweight keyword matching or the local model.
    """

    def __init__(self):
        self.routes = {
            "tutor": ["explain", "how", "what is", "teach"],
            "empathy": ["sad", "help", "frustrated", "stress"],
            "default": []
        }

    def route_query(self, query: str) -> str:
        query_lower = query.lower()

        for soul, keywords in self.routes.items():
            if any(kw in query_lower for kw in keywords):
                return soul

        return "default"

    def extract_action(self, state: Dict[str, Any]) -> str:
        messages = state.get("messages", [])
        if not messages:
            return "idle"

        last_message = messages[-1].get("content", "").lower()

        if "calculate" in last_message or "simulate" in last_message:
            return "research"
        elif "browse" in last_message or "search" in last_message:
            return "browse"
        elif "code" in last_message or "build" in last_message or "script" in last_message or "python" in last_message:
            return "code"

        return "respond"
