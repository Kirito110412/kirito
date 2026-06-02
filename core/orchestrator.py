from langgraph.graph import StateGraph, END
from typing import Dict, Any

from core.state import AgentState
from core.router import SemanticRouter

# Assuming we have basic mock functions for the nodes for now,
# which will be hooked up to real logic later.

class Orchestrator:
    def __init__(self):
        self.router = SemanticRouter()
        self.workflow = StateGraph(AgentState)
        self._build_graph()

    def _build_graph(self):
        self.workflow.add_node("route", self.route_node)
        self.workflow.add_node("research", self.research_node)
        self.workflow.add_node("respond", self.respond_node)

        self.workflow.set_entry_point("route")

        self.workflow.add_conditional_edges(
            "route",
            self.router.extract_action,
            {
                "research": "research",
                "respond": "respond",
                "idle": END
            }
        )

        self.workflow.add_edge("research", "respond")
        self.workflow.add_edge("respond", END)

        self.app = self.workflow.compile()

    def route_node(self, state: AgentState) -> Dict[str, Any]:
        messages = state.get("messages", [])
        if messages:
            last_msg = messages[-1].get("content", "")
            soul = self.router.route_query(last_msg)
            return {"current_soul": soul}
        return {"current_soul": "default"}

    def research_node(self, state: AgentState) -> Dict[str, Any]:
        # Placeholder for research logic
        return {"context": {"research_result": "Simulation completed."}}

    def respond_node(self, state: AgentState) -> Dict[str, Any]:
        # Placeholder for response logic
        return {"messages": state["messages"] + [{"role": "assistant", "content": "I am processing your request."}]}

    def run(self, initial_state: AgentState):
        return self.app.invoke(initial_state)
