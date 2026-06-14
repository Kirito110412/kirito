# AGENT INTERACTION MAP (TEMPLATE)

> **SYSTEM INSTRUCTION TO PLANNING AI:** Complete the following text descriptions and Mermaid.js diagrams to map exactly how the hierarchical agents interact. Ensure the architecture clearly separates the Foreground Orchestrator from the Concurrent Background Runtimes.

## 1. HIERARCHICAL OVERVIEW
*(Planning AI: Describe the 4-layer architecture here. Explain how an atomic task bubbles up from Layer 4 back to Layer 1.)*

## 2. THE MULTI-AGENT STATE GRAPH
> **SYSTEM INSTRUCTION TO CODING AI:** The following Mermaid diagram represents the primary LangGraph state machine.

```mermaid
graph TD
    %% Planning AI: Fill in the exact LangGraph node connections based on the locked naming conventions.
    %% Example structure:
    User[User Input / Trigger] --> node_extract_intent
    node_extract_intent --> node_retrieve_memory
    node_retrieve_memory --> node_route_task

    %% Foreground routing
    node_route_task -->|Conversation| agent_conversation_entry
    node_route_task -->|Security Task| agent_security_entry
    node_route_task -->|Deep Research| agent_research_entry

    %% Background / Async (Must not block main graph)
    node_route_task -.->|Async Update| agent_proactive_monitor

    %% Sub-agent spawning example
    agent_research_entry --> subagent_generator
    subagent_generator --> subagent_critic
    subagent_critic -->|Rejected| subagent_generator
    subagent_critic -->|Approved| subagent_synthesis

    subagent_synthesis --> node_update_memory
    node_update_memory --> node_synthesize_output
    node_synthesize_output --> User
```

## 3. CONCURRENCY & BACKGROUND PROCESSES
*(Planning AI: Describe how `co_mode_agent.py`, `proactive_monitor.py`, and `sleep_agent.py` run independently. How do they interact with the main L1/L2 memory without causing race conditions?)*

## 4. HUMAN-IN-THE-LOOP (HITL) GATES
*(Planning AI: Detail exactly where the LangGraph `interrupt()` function is called. E.g., before destructive terminal commands, before sandbox code is moved to the host, or when a major purchase is proposed by the Finance Agent.)*