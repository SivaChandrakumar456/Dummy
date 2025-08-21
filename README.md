### Chat Bot Application (Flask)

This is a minimal chat bot web application built with Flask. It provides a simple web UI and a backend API that can use OpenAI (if `OPENAI_API_KEY` is set) or a built-in rule-based fallback.

### Features
- Web chat UI with message history
- `/api/chat` endpoint
- Optional OpenAI integration via `OPENAI_API_KEY`
- Rule-based fallback when no key is provided

### Requirements
- Python 3.9+

### Setup
1. Clone or open this workspace.
2. (Optional) Create and activate a virtual environment:
   - Linux/macOS:
     ```bash
     python3 -m venv .venv && source .venv/bin/activate
     ```
   - Windows (PowerShell):
     ```bash
     python -m venv .venv; .venv\\Scripts\\Activate.ps1
     ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Environment Variables
- `OPENAI_API_KEY`: Optional. If provided, the bot will use OpenAI Chat Completions.

You can copy `.env.example` to `.env` and set your key there:
```bash
cp .env.example .env
```

### Run
```bash
python app.py
```
Then open `http://localhost:5000` in your browser.

### API
- `POST /api/chat`
  - Request JSON: `{ "message": string, "history": Array<{role: 'user'|'assistant'|'system', content: string}> }`
  - Response JSON: `{ "reply": string }`

### Notes
- History is handled client-side and sent to the server per request. The server is stateless.
- If OpenAI is not configured, a simple rule-based responder is used.

# Dummy