/**
 * Message list renderer.
 *
 * Purpose:
 * - Displays chat messages with minimal styling.
 * - Easy to replace with richer message bubble components later.
 */
import React from "react";

export default function MessageList({ messages }) {
  return (
    <div style={{ border: "1px solid #ddd", padding: 8, minHeight: 180, marginBottom: 8 }}>
      {messages.map((m, index) => (
        <p key={index}>
          <strong>{m.role === "user" ? "You" : "Assistant"}:</strong> {m.content}
        </p>
      ))}
    </div>
  );
}
