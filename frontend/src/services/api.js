/**
 * Backend API client module.
 *
 * Purpose:
 * - Centralizes HTTP calls from task pane to FastAPI service.
 * - Prevents endpoint scattering across components.
 */
const BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

/** Send a chat request to backend AI agent. */
export async function sendChatMessage(payload) {
  const res = await fetch(`${BASE_URL}/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  return res.json();
}

/** Upload a file to RAG ingestion endpoint. */
export async function uploadSource(file) {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch(`${BASE_URL}/rag/upload`, {
    method: "POST",
    body: formData
  });
  return res.json();
}

/** Fetch the list of stored document sources. */
export async function listSources() {
  const res = await fetch(`${BASE_URL}/documents`);
  return res.json();
}

/** Delete an indexed source by ID. */
export async function deleteSource(sourceId) {
  const res = await fetch(`${BASE_URL}/documents/${sourceId}`, {
    method: "DELETE"
  });
  return res.json();
}
