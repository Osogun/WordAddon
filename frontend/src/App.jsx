/**
 * Root app module for the Word Add-in task pane.
 *
 * Purpose:
 * - Composes document controls, chat UI, and source management in one place.
 * - Keeps data flow simple and easy to extend for a solo developer.
 */
import React, { useState } from "react";
import ChatWindow from "./components/ChatWindow";
import DocumentControls from "./components/DocumentControls";
import { uploadSource, listSources, deleteSource } from "./services/api";

export default function App() {
  const [sources, setSources] = useState([]);

  /** Load currently available RAG sources from backend. */
  const refreshSources = async () => {
    const data = await listSources();
    setSources(data.items || []);
  };

  /** Upload a file into the RAG pipeline. */
  const handleUpload = async (file) => {
    await uploadSource(file);
    await refreshSources();
  };

  /** Remove a source by id. */
  const handleDeleteSource = async (sourceId) => {
    await deleteSource(sourceId);
    await refreshSources();
  };

  return (
    <div style={{ padding: 12, fontFamily: "Segoe UI, sans-serif" }}>
      <h2>AI Writing Assistant</h2>
      <DocumentControls onUpload={handleUpload} onRefresh={refreshSources} />
      <ChatWindow />

      <section style={{ marginTop: 16 }}>
        <h3>Knowledge Sources</h3>
        {sources.length === 0 ? (
          <p>No uploaded sources yet.</p>
        ) : (
          <ul>
            {sources.map((s) => (
              <li key={s.id}>
                {s.filename}
                <button onClick={() => handleDeleteSource(s.id)} style={{ marginLeft: 8 }}>
                  Delete
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
