# Knowledge Book Store — Day 8

Agentic AI Workshop · Aditya University · Multi-agent orchestration with Groq, LangChain, LangGraph, ChromaDB and human approval.

## Run in VS Code (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Set `GROQ_API_KEY` in `.env`, then run ` .\.venv\Scripts\python app.py` (without the leading space). Python 3.11 or 3.12 recommended. ChromaDB downloads its default embedding model on first FAQ use. Keep the owner in control of the local terminal approval prompt; `Owner:` is a workshop routing convention, not authentication.

## Role cards

| Role | Job | Tools | Reads | Writes | Approval | Never |
|---|---|---|---|---|---|---|
| Sales & Support | Answer queries and extract new orders | get_price, is_open, search_faq | message, done | reply, order, done | Must request approval for complete orders | Save or confirm orders, invent details |
| Marketing | Draft promotional posts | LLM | message, done | post, reply, done | Owner reviews draft before publishing | Publish or invent offers |
| Operations | Save confirmed order and generate invoice | save_order | order, approved, done | invoice, reply, done | Explicit yes from owner | Save unapproved orders |

Supervisor uses code-first routing, each worker runs at most once on normal paths. The owner node interrupts before operations, and operations also checks approval. The state contract is documented inline in `team.py`.

```mermaid
graph TD
  Start --> Supervisor
  Supervisor --> Sales
  Supervisor --> Marketing
  Supervisor --> Approval
  Approval -->|yes| Operations
  Approval -->|no| Decline
  Sales --> Supervisor
  Marketing --> Supervisor
  Operations --> Supervisor
  Decline --> Supervisor
  Supervisor --> Finish
```

## Catalog and assumptions

Rule book Rs 50 (buy five, get one free; six books cost Rs 250); white book Rs 50; pencil Rs 5. Sunday 10 am–5 pm. These are recovered from the supplied older tests. Weekday hours 9 am–8 pm are sample values, not verified bookstore policy. The original Day 4–5 bookstore FAQ corpus was not included, so the 12 entries combine available test facts, workflow facts, and conservative owner-check placeholders. Confirm them before real use.

## Sign-off cases

| Input | Expected result |
|---|---|
| Do you deliver? | Sales answers; no approval |
| I'm Ravi, order 6 rule books for 24 Dec | Approval; yes creates one CSV row and Rs 250 invoice |
| Repeat same order; answer no | Decline; CSV unchanged |
| Owner: write a Diwali post for our rule books | Marketing draft only |
| Open team.log | Supervisor routes and approval/operations reasons visible |

Each CLI message starts a new in-memory thread. Unlike Day 7's old README, this Day 8 starter does not include the previous graph.py or multi-turn edit workflow; this implementation follows the supplied Day 8 single-request design. No order is written before explicit approval.

Run offline mocked workflow tests: `python -m unittest discover -s tests -v`. The tests mock Groq responses and use temporary CSV files; real Groq and Chroma retrieval require local testing with installed dependencies and a key.

## Break it on purpose

Run `python experiment.py`. The isolated experiment replaces routing with a simulated model repeatedly selecting sales, and sets the recursion limit to 6. Expected: GraphRecursionError and repeated supervisor/sales entries in team.log. It cannot save real orders. A real model without guards may loop or choose correctly; this deterministic failure demonstrates the risk rather than claiming a live model result. The production graph retains guards.

## GitHub

The `.gitignore` excludes `.env`, logs, generated ChromaDB, CSV order records and virtual environments. From your workshop repository, copy this folder to `Day - 8`, then run `git add "Day - 8"`, `git diff --cached --name-only`, `git commit -m "Complete Day 8 Knowledge Book Store multi-agent team"`, and `git push`. Check that no secrets or customer records are staged.
