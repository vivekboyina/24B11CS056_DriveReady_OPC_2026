<<<<<<< HEAD
# Knowledge Book Store · Day 7

## Run in VS Code on Windows

Open the extracted `code` folder. Run these commands in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Set `GROQ_API_KEY` in `.env`, then run:

```powershell
.\.venv\Scripts\python app.py
```

Use Python 3.11 or newer. On macOS/Linux use `python3 -m venv .venv`, `.venv/bin/python` and `cp .env.example .env`. Chat uses Groq’s `openai/gpt-oss-120b`. Offline tests use scripted model responses.

## Try the workshop

1. Ask “How much for 6 rule books, and are you open on Sunday?” The read-only support tools calculate Rs 250 and return Sunday hours.
2. Say “I'm Vivek. Order 6 rule books.” When asked for the missing date, say “Friday.”
3. The owner reviews the order in the terminal. Enter `yes` to save it to `data/orders.csv`.
4. Say “Change that order to 12 rule books.” The review shows the revised total of Rs 500. Enter `no` and the saved order stays at six. Repeat and approve to update the same row.
5. Enter `new` for a separate customer or `quit` to exit.

Sales & Support interprets messages, answers FAQs and prepares a validated Pydantic order. The graph pauses with `interrupt` before handing that order to Operations. The local owner prompt resumes the same thread with `Command`. Operations writes only on approval. This is a shared-terminal workshop: the owner must control the approval prompt.

Each chat can update its most recently confirmed order. InMemorySaver keeps drafts, history and pending approvals for the running process. Restarting clears that chat state. CSV records survive restart, including sample rows from the starter. Data writes use a lock, a revision check and an atomic replacement.

## Tests

```powershell
.\.venv\Scripts\python -m unittest discover -s tests -v
```

The tests exercise the compiled graph and a temporary CSV. To include the Groq-backed questions in `tests/test.csv`, set `$env:RUN_LIVE_FAQ = "1"` first and run the same command with a configured Groq key.
=======
# 🚀 Agentic AI Workshop – My Learning Journey

## 📌 About

This repository documents my day-by-day learning journey through the **Agentic AI Workshop** conducted by the **Department of Technical Training (DOTT), Aditya University**.

Throughout this workshop, I explore Large Language Models (LLMs), prompt engineering, LangChain, AI agents, tool calling, Retrieval-Augmented Generation (RAG), vector databases, memory, and workflow orchestration through hands-on tasks, experiments, and practical implementations.

The goal is to understand how AI-powered applications evolve from simple chatbots into intelligent agents capable of using tools, retrieving information, maintaining context, and executing structured workflows.

---

## 🎯 Learning Objectives

- Understand Large Language Models and their capabilities.
- Learn prompt engineering and AI safety.
- Build conversational AI applications using LangChain.
- Implement tool calling and function calling.
- Develop AI agents for real-world use cases.
- Integrate APIs and external services.
- Explore RAG and vector databases.
- Implement conversation memory and session management.
- Build agent workflows using LangGraph.
- Test, evaluate, and improve AI-powered applications.

---

## 📅 Daily Learning Progress

| Day | Topics & Activities | Status |
|---|---|---|
| Day 1 | LLM Integration, LangChain, Groq API, AI Bakery Assistant, Prompt Injection & AI Safety | ✅ Completed |
| Day 2 | Groq API Integration, Prompt Engineering, Prompt Guard, Conversation Memory, Function Decorators, Function Calling & Error Handling | ✅ Completed |
| Day 3 | Chatbot Development, Prompt Engineering, Conversation Memory, LangChain Chains, LCEL, Automated Testing, Error Handling & Introduction to Agents | ✅ Completed |
| Day 4 | Tool Calling, AI Agents, Pydantic Validation, Google Sheets Integration, Order Management, Agent Workflows & Business Automation | ✅ Completed |
| Day 5 | RAG, ChromaDB, Vector Databases, Semantic Search, FAQ Retrieval, Session-Based Memory, Multi-User Context & Custom Business Agents | ✅ Completed |
| Day 6 | Intent Classification, LangGraph StateGraph, Nodes, Conditional Routing, Specialized Agents, RAG & Workflow Orchestration | ✅ Completed |

---

## 🛠️ Technologies & Tools

| Technology | Usage |
|---|---|
| Python | Programming and implementation |
| Groq API | LLM inference |
| LangChain | LLM application development and tool integration |
| LangGraph | Agent workflow orchestration and state management |
| ChromaDB | Vector database and semantic retrieval |
| Pydantic | Data validation and structured outputs |
| Google Sheets API | Data storage and order logging |
| Google Colab | Development and experimentation |
| CSV | Test cases and evaluation |

---

## 📂 Repository Structure

```text
Agentic-AI-Workshop/
│
├── README.md
│
├── Day - 1/
│   ├── README.md
│   └── task.ipynb
│
├── Day - 2/
│   ├── README.md
│   └── task.ipynb
│
├── Day - 3/
│   ├── README.md
│   └── task.py
│
├── Day - 4/
│   ├── README.md
│   └── task.py
│
├── Day - 5/
│   ├── README.md
│   └── task.py
│
└── Day - 6/
    ├── README.md
    └── task.py
```

---

## 📖 Learning Approach

Each day focuses on practical implementation and experimentation:

- Learning new AI and agentic concepts.
- Implementing tasks using Python and relevant frameworks.
- Experimenting with prompts, tools, and workflows.
- Testing AI behavior with different inputs.
- Documenting concepts, tasks, and learning outcomes.
- Building upon previous days to develop increasingly capable AI applications.

---

## 🚀 Workshop Goal

To develop a strong foundation in Agentic AI by building hands-on applications and understanding how LLMs, tools, memory, knowledge retrieval, and workflow orchestration work together to create intelligent AI systems.

---

## 🏫 Workshop Details

- **Workshop:** Agentic AI Workshop
- **Organized by:** Department of Technical Training (DOTT)
- **Institution:** Aditya University
- **Focus:** Hands-on learning, AI agents, LLM applications, and automation

---

⭐ This repository serves as a record of my continuous learning and hands-on exploration of Agentic AI.
>>>>>>> 0347d14baa13ea2983ecc8e7ba5269b911f7ca5b
