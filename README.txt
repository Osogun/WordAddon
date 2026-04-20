# AI Word Add-in Template

A modular starter template for a Microsoft Word Add-in with a React frontend and FastAPI backend.

## Structure
- `frontend/`: Office Add-in task pane UI (React + Office.js integration)
- `backend/`: FastAPI API with AI agent and RAG abstractions

## Quick start (template)
### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

## Example API calls
```bash
# Health
curl http://localhost:8000/health

# Chat
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Summarize the selected text",
    "document_context": "This is document text...",
    "use_rag": true,
    "top_k": 3
  }'

# Upload knowledge source
curl -X POST http://localhost:8000/rag/upload \
  -F "file=@./sample.txt"

# List sources
curl http://localhost:8000/documents
```

## TODOs for production
- Add auth and tenant isolation.
- Replace in-memory stores with persistent DB + vector DB.
- Add robust observability, retries, and queue-based ingestion.
