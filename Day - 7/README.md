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
