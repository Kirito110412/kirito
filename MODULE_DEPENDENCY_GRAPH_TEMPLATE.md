# MODULE DEPENDENCY GRAPH (TEMPLATE)

> **SYSTEM INSTRUCTION TO PLANNING AI:** Complete the following text descriptions and Mermaid.js diagrams to map the data flow and strict dependencies between the locked tech stack components.

## 1. DATA FLOW: USER INPUT TO EXECUTION
*(Planning AI: Describe the technical journey of a request. E.g., Audio -> Whisper STT -> semantic-router -> LangGraph L1 Memory Check -> Local LLaMA / vLLM execution -> Qwen3-VL Vision coordinate mapping -> pyautogui execution).*

## 2. MEMORY ARCHITECTURE PIPELINE
*(Planning AI: Describe the data flow between L1 (LangGraph state), L2 (rank_bm25/networkx), and L3 (Obsidian Vault). Explain how the Sleep Cycle triggers the Git push).*

## 3. TECHNICAL DEPENDENCY GRAPH
> **SYSTEM INSTRUCTION TO CODING AI:** The following Mermaid diagram represents the required system data flow.

```mermaid
graph LR
    %% Planning AI: Fill in the dependencies based on the locked stack.
    %% Example Structure:

    subgraph Communication Layer
        Telegram[Telegram Bot]
        Whisper[Whisper Local STT]
        FastAPI[FastAPI Daemon]
    end

    subgraph Inference & Routing Layer
        Router[semantic-router]
        LiteLLM[LiteLLM Gateway]
        LocalModel[llama.cpp / vLLM]
    end

    subgraph Orchestration Layer
        LangGraph[LangGraph StateGraph]
    end

    subgraph Memory Layer
        L1[L1 Active - Memory Blocks]
        L2[L2 BM25 + NetworkX]
        L3[L3 Obsidian Vault]
    end

    subgraph Execution & Actuation Layer
        Docker[Skill Sandbox Docker]
        HostPython[Host Python Execution]
        Qwen[Qwen3-VL Vision]
        PyAutoGUI[pyautogui / human_mouse]
    end

    %% Map the flows
    Telegram --> FastAPI
    Whisper --> FastAPI
    FastAPI --> Router
    Router --> LangGraph
    LangGraph --> LiteLLM
    LiteLLM --> LocalModel
    LangGraph <--> L1
    L1 <--> L2
    L2 <--> L3
    LangGraph --> Docker
    Docker -->|pytest pass + interrupt()| HostPython
    LangGraph --> Qwen
    Qwen --> PyAutoGUI
```

## 4. DOCKER SANDBOX ISOLATION
*(Planning AI: Reiterate the strict Docker constraints: tmpfs only, no network, no root, isolated from host memory.)*