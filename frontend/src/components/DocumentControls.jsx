/**
 * Controls for document-related actions and RAG source upload.
 *
 * Purpose:
 * - Offers upload and refresh buttons in task pane.
 * - Keeps knowledge management controls separate from chat UI.
 */
import React from "react";

export default function DocumentControls({ onUpload, onRefresh }) {
  /** Upload selected file through callback. */
  const handleFile = async (event) => {
    const file = event.target.files?.[0];
    if (!file) return;
    await onUpload(file);
  };

  return (
    <section style={{ marginBottom: 12 }}>
      <label>
        Upload source:
        <input type="file" onChange={handleFile} style={{ marginLeft: 8 }} />
      </label>
      <button onClick={onRefresh} style={{ marginLeft: 8 }}>Refresh Sources</button>
    </section>
  );
}
