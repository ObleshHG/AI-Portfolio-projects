# Oblesh's AI portfolio starter implementations

Two AI-assisted local prototypes in one FastAPI server. The browser UI contains a Document Q&A panel and a Customer Support panel. The code was generated with ChatGPT and locally tested; review it, run the tests, and customize it yourself before describing your personal contribution.

## Run on your computer

1. Install Python 3.11 or newer.
2. Open a terminal in this folder.
3. Run `python -m venv .venv`, activate it (`.venv\\Scripts\\activate` on Windows or `source .venv/bin/activate` on macOS/Linux).
4. Run `pip install -r requirements.txt`.
5. Run `python -m unittest -v` (five tests).
6. Run `python -m uvicorn app:app --reload`.
7. Open http://127.0.0.1:8000.

## Document Q&A
Upload a text-based PDF (not a scanned image), then ask a question. The server extracts PDF text, chunks it and ranks passages using token-frequency cosine similarity. It returns source excerpts and page numbers. This local retrieval baseline is not an embedding model or a generative LLM. Uploaded documents are stored only in server memory until restart.

## Customer Support
Ask about shipping, returns, refunds or account help. The assistant retrieves matching sample FAQ passages and stores conversation history in a local SQLite database. The FAQ and email are fictional demonstrations, not actual customer policies. This prototype is for local use only; it does not implement authentication or production data isolation.

## Optional LLM
The app includes an optional OpenAI-compatible chat-completion adapter. Set LLM_API_KEY in your environment, and optionally LLM_API_URL and LLM_MODEL. Never commit credentials. The adapter has not been live-tested; API requests may send relevant passages to the configured external provider. Use non-sensitive demo documents and review the provider's data rules. Without a key, the application uses a local extractive retrieval baseline. The projects have not been cloud-deployed.

## Stack and verification
Python, FastAPI, pypdf, SQLite, HTML, CSS, JavaScript. Five automated tests passed for the local baseline.
Next steps: improve retrieval, live-test the LLM adapter, build an interface with React and TypeScript, migrate to PostgreSQL, and add authentication before deployment.
