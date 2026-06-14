# [PROJECT_NAME] - AI-CENTRIC PRODUCT REQUIREMENTS DOCUMENT (TEMPLATE)

> **SYSTEM INSTRUCTION TO PLANNING AI:** Fill out this template comprehensively using the established chat history. Do NOT alter the sections marked as **[LOCKED CONSTRAINTS]**. For all other sections, provide maximum context, reasoning, and explicit instructions intended for a Coding AI.

---

## 1. PROJECT VISION & CORE MANDATES
### 1.1 The "Holy Grail" Objective
*(Planning AI: Describe the overarching goal of creating a system that acts as an autonomous AI Assistant and AI Employer. Detail what sets this apart from traditional AI wrappers.)*

### 1.2 The Absolute Honesty Mandate
*(Planning AI: Explain how the Critic Sub-agent technically enforces zero hallucination and zero sugarcoating across all outputs.)*

### 1.3 The Intelligence Preservation Constraint
*(Planning AI: Explain how Socratic prompting, think-first gates, and the `over_reliance_flags` schema are implemented across all modules to prevent user cognitive dependency.)*

---

## 2. LOCKED ARCHITECTURAL DECISIONS [LOCKED CONSTRAINTS]
> **SYSTEM INSTRUCTION TO CODING AI:** The following technology stack decisions are absolute and final. Do not attempt to optimize, alter, or replace these technologies.

### 2.1 Orchestration and Agent Framework
- **Framework:** LangGraph (StateGraph, MemorySaver, interrupt()).
- **Structure:** All agents are LangGraph nodes or subgraphs within the same runtime.

### 2.2 Memory Architecture (Three-Tier System)
- **L1 Active Memory:** Letta-style named memory blocks inside the LangGraph state dictionary. No external Letta service.
- **L2 Search & Graph Index:** `rank_bm25` (keyword search) + `networkx` (knowledge graph with custom temporal edge logic). Custom extraction layer built natively. **NO VECTOR DATABASES.**
- **L3 Permanent Storage:** Obsidian vault format (Markdown + YAML frontmatter + wiki-links). Git auto-commits on sleep cycle.
- **Maintenance:** Sleep cycle applies CogniFold-inspired consolidation (merge, time-decay, archive). Mundane tasks compressed; irrelevant data deleted. Research/Skills are never deleted.

### 2.3 Local Inference & Routing
- **Local Engine:** `llama.cpp` (CPU default), `vLLM` (optional GPU upgrade).
- **Cloud Gateway:** `LiteLLM` (unified gateway).
- **Routing:** RouteLLM-style complexity classifier. Only active if both local and cloud models are configured.
- **Model Selection:** Dynamic at build-time from HuggingFace leaderboards (3-8B parameters). No hardcoded model names.

### 2.4 Sandboxing and Execution
- **Environment:** Docker Python SDK (isolated execution). **NO E2B (cloud execution).**
- **Flow:** Sandbox execution -> pytest verification (up to 3 loop repairs) -> LangGraph `interrupt()` (HITL approval) -> Host execution.

### 2.5 Actuation (Vision & Control)
- **Vision Model:** Qwen3-VL for screenshot coordinate extraction.
- **Mouse/Keyboard:** `pyautogui` + `human_mouse` (bezier curves to bypass bot detection).
- **Web Fallback:** `browser-use` (DOM based).
- **App Integrations:** Visual computer control only. No unofficial API bridges (e.g., WhatsApp).

### 2.6 Voice & Audio
- **STT:** Whisper (local), fine-tuned on Hinglish.
- **Everyday TTS:** Kokoro-82M.
- **High-Emotion TTS:** Coqui XTTS.
- **Voice Cloning:** Local processing/storage only.
- **Wake Word:** Always-on listener looking for `[PROJECT_NAME]`.

### 2.7 Additional Locked Tech Stack
- **Remote Channel:** Telegram Bot API.
- **Routing/Persona:** `semantic-router` (Hinglish-trained), `Guardrails AI`.
- **Tool Protocol:** Official MCP Python SDK + FastMCP.
- **Backend:** FastAPI daemon.
- **UI:** `pystray` system tray (optional PyTauri desktop).
- **Observability:** Self-hosted Langfuse, OpenTelemetry.

---

## 3. EXPLICITLY REJECTED ALTERNATIVES [LOCKED CONSTRAINTS]
> **SYSTEM INSTRUCTION TO CODING AI:** Do NOT implement the following under any circumstances.
- **Vector Databases:** Consume too much GPU memory; slows down as vault grows.
- **E2B Sandboxing:** Breaks offline-first mandate.
- **Letta as a Full Service:** Adds unnecessary server overhead. Use L1 memory block pattern only.
- **Forks of Mem0/Graphiti:** Stripping their backends creates unmaintainable forks.
- **WhatsApp/Social MCP Bridges:** High TOS ban risk. Use visual control.
- **Hard API Spending Limits:** System displays costs but imposes no hard stops.

---

## 4. HIERARCHICAL MULTI-AGENT ARCHITECTURE
*(Planning AI: Detail the exact responsibilities of the following layers based on our chat history. Explain how data passes between them.)*

### 4.1 Layer 1: Primary Orchestrator (Foreground)
*(Define the LangGraph main loop, state management, and routing.)*

### 4.2 Layer 2: Specialized Domain Agents
*(Define roles for Security, Finance, Content, CO-mode Planning, Research, Project Manager, Discovery, and Digital Worker.)*

### 4.3 Layer 3 & 4: Sub-agents and Atomic Tasks
*(Define how domain agents spawn adversarial sub-agents like Critic, Generator, and Synthesis, and how they handle atomic tasks.)*

### 4.4 Concurrent Background Runtimes
*(Define the Sleep Cycle, Proactive Monitor, and CO-mode background agents. Explicitly state how they run without blocking the Layer 1 Orchestrator.)*

---

## 5. REQUIRED FOLDER STRUCTURE [LOCKED CONSTRAINTS]
> **SYSTEM INSTRUCTION TO CODING AI:** The codebase must EXACTLY match this structure. Do not rename folders or move files. You may add files if strictly necessary, but you may not alter this base structure.

```text
[PROJECT_NAME]/
├── core/
│   ├── orchestrator/ (main_graph.py, state_schema.py, router.py)
│   ├── memory/ (l1_active.py, l2_index.py, l3_vault.py, extractor.py, sleep_cycle.py, knowledge_base.py)
│   ├── inference/ (local_model.py, cloud_router.py, complexity_classifier.py, model_config.py)
│   └── persona/ (emotional_detector.py, mode_selector.py, voice_modulator.py)
├── agents/
│   ├── foreground/ (conversation_agent.py, task_agent.py)
│   ├── background/ (co_mode_agent.py, proactive_monitor.py, sleep_agent.py, project_manager_agent.py)
│   ├── domain/ (security_agent.py, finance_agent.py, content_agent.py, research_agent.py, tutoring_agent.py, digital_worker_agent.py, discovery_agent.py)
│   └── sub_agents/ (critic_agent.py, generator_agent.py, synthesis_agent.py)
├── actuation/
│   ├── vision/ (screen_capture.py, qwen_vl.py, element_locator.py)
│   ├── control/ (mouse_controller.py, keyboard_controller.py, browser_controller.py)
│   ├── recognition/ (face_recognizer.py, voice_recognizer.py)
│   └── apps/ (minecraft_bridge.py, app_controller.py)
├── skills/
│   ├── forge/ (generator.py, sandbox.py, verifier.py, repair_loop.py, hitl_gate.py)
│   ├── library/ (skill_registry.py, health_tracker.py)
│   └── mcp/ (client.py, server_factory.py, discovery.py)
├── communication/
│   ├── telegram_bot.py, voip_caller.py, meeting_attendee.py, realtime_coach.py
│   └── voice/ (stt.py, tts_standard.py, tts_emotional.py, voice_clone.py, wake_word.py)
├── interfaces/
│   ├── api/ (main.py, routes/, middleware/)
│   └── tray/ (tray_app.py)
├── security/ (guardrails.py, sandboxer.py, malware_sandbox.py, tool_orchestrator.py)
├── intelligence/ (causal_modeler.py, serendipity_engine.py, calibration_tracker.py, cognitive_state_detector.py, rhythm_learner.py, dream_synthesizer.py, social_graph.py)
├── growth/ (quest_tracker.py, lie_detector.py, co_mode_evaluator.py, intelligence_preserver.py, deliberate_practice.py)
├── compute/ (local_checker.py, free_cloud_orchestrator.py)
├── observability/ (langfuse_client.py, otel_spans.py, dashboard_filter.py)
├── config/ (SOUL.md, USER.md, EMPATHY.md, RATIONAL.md, settings.yaml, project_name.txt)
├── vault/ (projects/, research/, skills/, people/, knowledge/, finance/, security/, archive/)
├── tests/ (unit/, integration/, skill_verification/)
├── bootstrap/ (install.sh, first_run.py, requirements.txt)
└── docker/ (skill_sandbox.Dockerfile, malware_sandbox.Dockerfile, docker-compose.yml)
```

### 5.1 Enforced LangGraph Node Naming Conventions
- `node_extract_intent`, `node_retrieve_memory`, `node_route_task`, `node_execute_[action]`, `node_verify_[thing]`, `node_synthesize_output`, `node_hitl_gate`, `node_update_memory`
- `agent_[domain]_entry`, `subagent_critic`, `subagent_generator`, `subagent_synthesis`

---

## 6. SYSTEM SCHEMAS AND ENDPOINTS [LOCKED CONSTRAINTS]

### 6.1 FastAPI Endpoints
*(Must be implemented exactly as provided: POST /task, GET /memory/active, POST /agents/spawn, GET /usage, etc.)*

### 6.2 Docker Sandbox Specifications
- **Skill Sandbox:** `python:3.11-slim`, NO Network, `tmpfs` only, 512MB RAM, 1 Core, 30s timeout, UID 1000.
- **Malware Sandbox:** `remnux/remnux-distro`, NO Network, Read-only host mount for samples, 1GB RAM, non-root user.

### 6.3 Skill Health Schema
*(Must implement exact YAML schema containing `invocation_count`, `confidence_score`, `mcp_server_path`, etc.)*

### 6.4 USER.md Schema
*(Must implement exact YAML schema containing `mastery_levels`, `cognitive_peaks`, `main_quests`, `lie_detection_log`, `over_reliance_flags`, etc.)*

---

## 7. FEATURE SPECIFICATIONS & USER WORKFLOWS
*(Planning AI: Using the chat history, detail the step-by-step logic and expected workflows for the major system capabilities. E.g. How does a user initiate a multi-year project? How does the AI navigate the OS? How does the Sleep cycle execute CogniFold? Write this purely as logical flows and state transitions for the Coding AI).*
