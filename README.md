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
- Design agent handoffs and require human approval before saving or updating an order.
- Test, evaluate, and improve AI-powered applications.

---

## 📅 Daily Learning Progress

| Day | Topics & Activities | Status |
|---|---|---|
| [Day 1](./Day%20-%201/) | LLM Integration, LangChain, Groq API, AI Bakery Assistant, Prompt Injection & AI Safety | ✅ Completed |
| [Day 2](./Day%20-%202/) | Groq API Integration, Prompt Engineering, Prompt Guard, Conversation Memory, Function Decorators, Function Calling & Error Handling | ✅ Completed |
| [Day 3](./Day%20-%203/) | Chatbot Development, Prompt Engineering, Conversation Memory, LangChain Chains, LCEL, Automated Testing, Error Handling & Introduction to Agents | ✅ Completed |
| [Day 4](./Day%20-%204/) | Tool Calling, AI Agents, Pydantic Validation, Google Sheets Integration, Order Management, Agent Workflows & Business Automation | ✅ Completed |
| [Day 5](./Day%20-%205/) | RAG, ChromaDB, Vector Databases, Semantic Search, FAQ Retrieval, Session-Based Memory, Multi-User Context & Custom Business Agents | ✅ Completed |
| [Day 6](./Day%20-%206/) | Intent Classification, LangGraph StateGraph, Nodes, Conditional Routing, Specialized Agents, RAG & Workflow Orchestration | ✅ Completed |
| [Day 7](./Day%20-%207/) | Knowledge Book Store in VS Code, Sales-to-Operations Handoffs, Pydantic Order Validation, Owner Approval with `interrupt` and `Command`, Checkpointing with `InMemorySaver` | ✅ Completed |

### 📚 Day 7 Project – Owner Approval for Book Orders

I extended my Day 6 **Knowledge Book Store** chatbot so customers can ask questions, place an order, or update their most recently confirmed order in the same chat.

- **Sales & Support** answers price and opening-hour questions, collects the customer’s name, item, quantity, and date, and prepares a validated order.
- **Owner approval** pauses the graph with `interrupt`. The owner reviews the item, quantity, date, and total, then approves or rejects the request in the terminal.
- **Operations** receives the validated order after approval. It saves a new CSV row for a purchase or updates the existing row for an approved change.

For example, six rule books cost **₹250** under the store’s buy-five-get-one-free offer. If the owner approves that order but later rejects a change to twelve books, the saved order stays at **six books for ₹250**.

---

## 🛠️ Technologies & Tools

| Technology | Usage |
|---|---|
| Python | Programming and implementation |
| Groq API | LLM inference |
| LangChain | LLM application development and tool integration |
| LangGraph | Agent workflow orchestration, handoffs, checkpointing, and interrupt/resume |
| ChromaDB | Vector database and semantic retrieval |
| Pydantic | Data validation and structured outputs |
| Google Sheets API | Data storage and order logging |
| Google Colab | Development and experimentation |
| VS Code | Local development and terminal-based testing for Day 7 |
| CSV | Test cases, evaluation, and storage for approved bookstore orders |
| Python `unittest` | Testing approvals, rejections, order updates, and chat isolation |

---

## 📂 Repository Structure

```text
Agentic-AI-Workshop/
├── README.md
├── Day - 1/
│   ├── README.md
│   └── task.ipynb
├── Day - 2/
│   ├── README.md
│   └── task.ipynb
├── Day - 3/
│   ├── README.md
│   └── task.py
├── Day - 4/
│   ├── README.md
│   └── task.py
├── Day - 5/
│   ├── README.md
│   └── task.py
├── Day - 6/
│   ├── README.md
│   └── task.py
└── Day - 7/
    ├── README.md
    ├── app.py              # Customer chat and owner approval prompt
    ├── graph.py            # LangGraph workflow, handoffs, and checkpoints
    ├── tools.py            # Book prices, store hours, and CSV order storage
    ├── requirements.txt
    ├── .env.example
    ├── .gitignore
    └── tests/
        ├── test.csv        # Bookstore FAQ test cases
        └── test_workflow.py
```

Day 7 saves approved orders to `data/orders.csv` inside the project folder. The order file is excluded from Git. Setup instructions and test commands are in the [Day 7 README](Day%20-%207/README.md).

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
