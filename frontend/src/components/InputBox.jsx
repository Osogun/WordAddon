/**
 * Input component for chat prompts.
 *
 * Purpose:
 * - Captures user prompt text.
 * - Triggers parent callback on send.
 */
import React, { useState } from "react";

export default function InputBox({ onSend }) {
  const [value, setValue] = useState("");

  /** Submit current prompt text and reset input. */
  const submit = async () => {
    if (!value.trim()) return;
    await onSend(value);
    setValue("");
  };

  return (
    <div>
      <textarea
        value={value}
        onChange={(e) => setValue(e.target.value)}
        placeholder="Ask the assistant..."
        rows={3}
        style={{ width: "100%" }}
      />
      <button onClick={submit} style={{ marginTop: 8 }}>Send</button>
    </div>
  );
}
