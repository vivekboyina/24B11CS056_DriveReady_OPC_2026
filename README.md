# 🚀 Agentic AI Workshop – My Learning Journey

## 📌 About

This repository documents my day-by-day learning journey through the **Agentic AI Workshop** conducted by the **Department of Technical Training (DOTT), Aditya University**.

Throughout this workshop, I explore Large Language Models (LLMs), prompt engineering, LangChain, AI agents, tool calling, Retrieval-Augmented Generation (RAG), vector databases, conversation memory, workflow orchestration, multi-agent systems, and human-in-the-loop approval through hands-on tasks, experiments, and practical implementations.

The goal is to understand how AI-powered applications evolve from simple chatbots into intelligent multi-agent systems capable of using tools, retrieving information, maintaining context, collaborating with specialized agents, and executing structured business workflows.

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
- Design agent handoffs and human-in-the-loop approval.
- Develop multi-agent systems with specialized roles.
- Implement supervisor-based agent orchestration.
- Define structured state contracts using TypedDict.
- Implement persistent knowledge retrieval using ChromaDB.
- Prevent infinite agent loops using routing rules and recursion limits.
- Monitor agent activities through structured logging.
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
| [Day 7](./Day%20-%207/) | Knowledge Book Store, Sales-to-Operations Handoffs, Pydantic Order Validation, Human-in-the-Loop Approval, Interrupt and Resume, Checkpointing | ✅ Completed |
| [Day 8](./Day%20-%208/) | Multi-Agent Systems, Supervisor Architecture, Sales, Marketing and Operations Agents, Persistent ChromaDB, Role Cards, State Contracts, Recursion Limits & Logging | ✅ Implemented |

---

## 📚 Day 7 Project – Owner Approval for Book Orders

I extended my Day 6 **Knowledge Book Store** chatbot so customers can ask questions, place an order, or update their most recently confirmed order in the same chat.

### Key Features

- **Sales & Support:** Answers price and opening-hour questions, collects customer information, and prepares validated orders.
- **Owner Approval:** Pauses the graph using `interrupt`, allowing the owner to review and approve or reject an order.
- **Operations:** Receives validated orders after approval and saves or updates the corresponding CSV records.
- **Checkpointing:** Maintains workflow state using `InMemorySaver`.
- **Order Validation:** Uses Pydantic to validate structured customer information.
- **Order Updates:** Supports approved changes to previously confirmed orders.

For example, six rule books cost **₹250** under the store's buy-five-get-one-free offer.

If the owner approves that order but later rejects a change to twelve books, the saved order stays at **six books for ₹250**.

📂 [Explore Day 7 Project](./Day%20-%207/)

---

## 🤖 Day 8 Project – Knowledge Book Store Multi-Agent AI Team

Day 8 introduces a supervisor-based multi-agent architecture for the **Knowledge Book Store**.

Instead of relying on a single AI agent to handle every business operation, the application divides responsibilities among specialized agents coordinated through LangGraph.

The system is designed to handle customer enquiries, product pricing, FAQ retrieval, order collection, marketing content generation, owner approval, and approved order processing.

### 👥 Specialized Agents

| Agent | Responsibilities |
|---|---|
| Supervisor | Selects the appropriate agent, manages routing, monitors completed tasks, and terminates workflows |
| Sales & Support | Answers customer questions, retrieves prices and FAQs, and collects order details |
| Marketing | Generates promotional content and social media post drafts |
| Operations | Saves approved orders and generates invoices |
| Owner Approval | Pauses the workflow for human approval before order processing |

### ✨ Key Features

- Multi-agent architecture using LangGraph.
- Groq-powered language model integration.
- Code-first supervisor routing.
- Specialized AI agents with clearly defined responsibilities.
- Structured order extraction using Pydantic.
- Shared workflow state using TypedDict.
- Persistent ChromaDB knowledge storage.
- Semantic FAQ retrieval.
- Product pricing and discount calculations.
- Human-in-the-loop order approval.
- Automated invoice generation.
- CSV-based order storage.
- Owner-specific marketing requests.
- Workflow logging using Python logging.
- Recursion limits and loop prevention.
- Automated workflow test cases.
- Secure configuration using environment variables.

### 🧠 Multi-Agent Workflow

```mermaid
flowchart TD
    A[User Message] --> B[Supervisor]

    B -->|Customer Request| C[Sales and Support]
    B -->|Owner Request| D[Marketing]
    B -->|Complete Order| E[Owner Approval]
    B -->|Finished| J[END]

    C --> B
    D --> B

    E -->|Approved| F[Operations]
    E -->|Rejected| G[Decline Order]

    F --> H[Save Order and Generate Invoice]
    H --> B
    G --> B
```

### 🔐 Human-in-the-Loop Approval

The workflow pauses whenever a complete customer order is ready for processing.

The owner reviews:

- Customer name
- Product name
- Quantity
- Pickup date
- Total price

If the owner approves the order, the Operations Agent saves the order and generates an invoice.

If the owner rejects the order, the workflow terminates without modifying the order records.

### 🛍️ Product Pricing

| Product | Price |
|---|---|
| Rule Book | ₹50 |
| White Book | ₹50 |
| Pencil | ₹5 |

**Special Offer:** Buy five rule books and get one free.

Example:

- Quantity: 6 rule books
- Original price: ₹300
- Discount: ₹50
- Final price: ₹250

### 💬 Example Interactions

#### Customer Support

**Customer:**

> Are you open on Sunday?

**Expected response:**

The store is open from 10 AM to 5 PM on Sunday.

#### Customer Order

**Customer:**

> I'm Ravi, order 6 rule books for 24 Dec.

**Owner Approval:**

> Approve this order? Ravi – 6 rule books – ₹250

**Owner:**

> yes

**Expected result:**

- Order confirmed.
- Order saved to CSV.
- Invoice generated.
- Workflow completed.

#### Marketing Request

**Owner:**

> Owner: write a Diwali post for our rule books.

The Marketing Agent generates a promotional post for the owner to review.

### 🧪 Testing & Evaluation

| Test Case | Expected Behavior |
|---|---|
| Customer FAQ | Sales Agent answers without requesting approval |
| Complete order | Workflow pauses for owner approval |
| Approved order | Operations Agent saves the order and generates an invoice |
| Rejected order | Order records remain unchanged |
| Marketing request | Marketing Agent generates a promotional draft |
| Workflow logging | Supervisor decisions and agent activities are recorded |
| Recursion experiment | Recursion limit prevents an intentionally repeated workflow |

Automated tests are included to evaluate routing, approval, rejection, order processing, and workflow behavior.

Live API testing and final local sign-off require the configured Groq API key and installed dependencies.

### ⚠️ Recursion Limit Experiment

Day 8 also explores what can happen when a multi-agent system does not have reliable supervisor routing rules.

The `experiment.py` file demonstrates an intentionally repeated agent workflow with a reduced recursion limit.

This experiment helps illustrate:

- Infinite agent loops.
- Repeated agent execution.
- Unnecessary computational costs.
- GraphRecursionError handling.
- The importance of deterministic routing.
- The importance of explicit workflow termination conditions.

The normal application retains its supervisor routing safeguards.

📂 [Explore Day 8 Project](./Day%20-%208/)

---

## 🛠️ Technologies & Tools

| Technology | Usage |
|---|---|
| Python | Programming and application development |
| Groq API | Fast LLM inference |
| LangChain | LLM application development and tool integration |
| LangGraph | Multi-agent orchestration, conditional routing, handoffs, checkpointing, and interrupt/resume |
| ChromaDB | Persistent vector database and semantic knowledge retrieval |
| Pydantic | Structured outputs, order extraction, and data validation |
| TypedDict | Shared workflow state contracts |
| Google Sheets API | Data storage and order logging |
| Google Colab | Development and experimentation |
| VS Code | Local development and terminal-based testing |
| CSV | Test cases and approved order storage |
| Python unittest | Automated application and workflow testing |
| Python Logging | Agent activity and supervisor decision tracking |
| Python-dotenv | Environment variable management |
| Git | Version control |
| GitHub | Repository management and project documentation |
| Mermaid | Workflow architecture visualization |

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
├── Day - 6/
│   ├── README.md
│   └── task.py
│
├── Day - 7/
│   ├── README.md
│   ├── app.py
│   ├── graph.py
│   ├── tools.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── .gitignore
│   └── tests/
│       ├── test.csv
│       └── test_workflow.py
│
└── Day - 8/
    ├── README.md
    ├── app.py
    ├── agents.py
    ├── team.py
    ├── tools.py
    ├── experiment.py
    ├── requirements.txt
    ├── .env.example
    ├── .gitignore
    └── tests/
        ├── test.csv
        └── test_workflow.py
```

### Day 8 File Responsibilities

| File | Purpose |
|---|---|
| `app.py` | Application entry point and interactive terminal interface |
| `agents.py` | Sales, Marketing, Operations, and owner approval functions |
| `team.py` | Supervisor, shared state, graph construction, and conditional routing |
| `tools.py` | Product pricing, store hours, FAQ retrieval, ChromaDB, and order storage |
| `experiment.py` | Intentional recursion-limit failure experiment |
| `requirements.txt` | Python project dependencies |
| `.env.example` | Environment variable configuration template |
| `.gitignore` | Excludes sensitive and generated files |
| `tests/` | Automated workflow tests and sample test cases |
| `README.md` | Project-specific documentation |

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.11 or 3.12 recommended
- Groq API key
- Git
- VS Code
- Basic knowledge of Python

### 1. Clone the Repository

Copy the repository HTTPS URL from GitHub.

```bash
git clone YOUR_REPOSITORY_URL
cd Agentic-AI-Workshop
```

### 2. Navigate to Day 8

```bash
cd "Day - 8"
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows using Git Bash:

```bash
source .venv/Scripts/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file inside the project directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

### 6. Run the Application

```bash
python app.py
```

Enter customer questions or order requests in the terminal.

To generate marketing content, start your message with `Owner:`.

To exit, type `quit`.

### 7. Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

### 8. Run the Recursion Experiment

```bash
python experiment.py
```

### 9. View Workflow Logs

Open the generated `team.log` file to inspect supervisor decisions, approval results, and agent activities.

For detailed setup instructions, refer to the [Day 8 README](./Day%20-%208/README.md).

---

## 🔒 Security & Responsible AI

This repository explores responsible AI development through:

- Prompt injection awareness.
- Structured output validation.
- Controlled tool execution.
- Human approval before sensitive business operations.
- Separation of agent responsibilities.
- Deterministic supervisor routing.
- Workflow recursion limits.
- Environment-based API key management.
- Protection of private customer data.
- Error handling and application logging.

Sensitive and generated files such as `.env`, `team.log`, virtual environments, customer order records, and local ChromaDB data are excluded from version control.

The `Owner:` prefix is a workshop routing convention and not a production authentication mechanism.

Some bookstore FAQ entries and opening hours are sample configurations for educational purposes and should be verified before real-world deployment.

---

## 📖 Learning Approach

Each day focuses on practical implementation and experimentation:

- Learning new AI and agentic concepts.
- Implementing tasks using Python and relevant frameworks.
- Experimenting with prompts, tools, and workflows.
- Testing AI behavior with different inputs.
- Understanding errors and improving application reliability.
- Designing specialized agents with defined responsibilities.
- Documenting concepts, tasks, and learning outcomes.
- Building upon previous days to develop increasingly capable AI applications.

---

## 📈 Learning Evolution

```mermaid
flowchart TD
    A[Day 1 - LLM Fundamentals]
    B[Day 2 - Prompt Engineering and Memory]
    C[Day 3 - Chatbots and LangChain]
    D[Day 4 - Tool Calling and AI Agents]
    E[Day 5 - RAG and Vector Databases]
    F[Day 6 - LangGraph Workflows]
    G[Day 7 - Agent Handoffs and Human Approval]
    H[Day 8 - Supervisor-Based Multi-Agent Systems]

    A --> B --> C --> D --> E --> F --> G --> H
```

---

## 🚀 Workshop Goal

To develop a strong foundation in Agentic AI by building hands-on applications and understanding how Large Language Models, tools, memory, knowledge retrieval, specialized agents, human approval, and workflow orchestration work together to create intelligent and reliable AI systems.

---

## 🔮 Future Learning Goals

- Advanced multi-agent collaboration.
- Persistent workflow checkpointing.
- Long-term conversational memory.
- Advanced RAG architectures.
- Agent evaluation and observability.
- Model Context Protocol (MCP).
- API-based AI application development.
- Production-level authentication and authorization.
- Database integration.
- Deployment of real-world agentic AI applications.

---

## 🏫 Workshop Details

- **Workshop:** Agentic AI Workshop
- **Organized by:** Department of Technical Training (DOTT)
- **Institution:** Aditya University
- **Focus:** Hands-on learning, AI agents, LLM applications, multi-agent systems, and automation

---

## 👨‍💻 Author

**Vivek Boyina**

B.Tech Student | Agentic AI Learner

Exploring Artificial Intelligence, Large Language Models, AI Agents, Multi-Agent Systems, and Intelligent Automation through practical projects.

---

⭐ This repository serves as a record of my continuous learning, experimentation, and hands-on exploration of Agentic AI.

**Learning by Building. Building by Experimenting.**
