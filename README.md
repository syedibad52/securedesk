# SecureDesk

SecureDesk is an interactive security learning app. It shows how common security mistakes happen in AI-generated code and how to fix them in a real web workflow.

## What this project does

When you open the app and click **Run security check**, it runs a safe, isolated account test in a single request:

1. **Validates your input** on the server (checks username format and password length).
2. **Hashes the password** using PBKDF2-SHA256 with a random 16-byte salt (never stores plain text).
3. **Saves and queries a temporary database** in memory (`sqlite3(':memory:')`) using parameterized SQL so SQL injection cannot happen.
4. **Verifies the login** with constant-time comparison (`hmac.compare_digest`), then discards the temporary database immediately.

Nothing is saved to disk, and no real user accounts or sessions are created.

The page also includes:
- **Vulnerability audit**: before-and-after code examples for hardcoded secrets, missing input validation, plaintext passwords, and SQL injection.
- **Case study**: a short summary of the March 2023 ChatGPT privacy incident and what developers should check when using third-party libraries.

## How to run it locally

You only need Python 3.10+ (no extra packages required):

```bash
cd securedesk
python local_server.py
```

Then open **http://127.0.0.1:8000** in your browser. Press `Ctrl+C` in the terminal to stop the server.

### Run with Flask (optional)

```bash
cd securedesk
python -m venv .venv
# On Windows PowerShell: .venv\Scripts\Activate.ps1
# On macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Deploy to Vercel

1. Push this repository to GitHub.
2. Go to [vercel.com/new](https://vercel.com/new) and import your GitHub repository.
3. Keep the root directory as `.` (default) and click **Deploy**. Vercel detects `vercel.json`, `api/index.py`, and `requirements.txt` automatically.

## Run the tests

```bash
cd securedesk
python -m unittest discover -s tests -v
```

## Project files

- `static/` — web interface (`index.html`, `style.css`, `tokens.css`, `base.css`, `app.js`).
- `security.py` — input validation, PBKDF2-SHA256 password hashing, and in-memory parameterized SQLite checks.
- `local_server.py` — built-in Python server for running locally without installing packages.
- `app.py` — Flask server entry point (for hosting on platforms like Vercel).
- `tests/` — automated unit tests for validation, hashing, and SQL safety.
- `examples/insecure_reference.py.txt` — intentionally insecure example code for learning only (do not run or deploy).
- `REPORT.md` — written report and checklist.

## Important note

This is an educational demo, not a production login system. Never enter real passwords or personal information.
