from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import List, Dict, Any
import json
from core.orchestrator import Orchestrator
from core.state import AgentState

router = APIRouter()
orchestrator = Orchestrator()

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

manager = ConnectionManager()

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            # Simple state setup for Orchestrator
            state: AgentState = {
                "messages": [{"role": "user", "content": data}],
                "current_soul": "default",
                "active_skills": [],
                "context": {},
                "error": None,
                "next_action": None
            }

            # Run the orchestrator
            # Note: Orchestrator currently mocks behavior and might be synchronous.
            # Real implementation might need await or running in threadpool.
            result_state = orchestrator.run(state)

            # Send back the response
            response = result_state.get("messages", [{}])[-1].get("content", "No response.")
            await manager.send_personal_message(json.dumps({"response": response}), websocket)

    except WebSocketDisconnect:
        manager.disconnect(websocket)
