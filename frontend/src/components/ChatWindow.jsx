/**
 * Chat window component.
 *
 * Purpose:
 * - Maintains conversation state.
 * - Sends user messages + current Word doc context to backend chat endpoint.
 */
import React, { useState } from "react";
import MessageList from "./MessageList";
import InputBox from "./InputBox";
import { sendChatMessage } from "../services/api";
import { getDocumentTextOrSelection } from "../services/officeService";

export default function ChatWindow() {
  const [messages, setMessages] = useState([
    { role: "assistant", content: "Hi! I can help you write, edit, summarize, and rewrite." }
  ]);

  /** Handle sending a user message to backend AI agent. */
  const handleSend = async (content) => {
    const userMsg = { role: "user", content };
    setMessages((prev) => [...prev, userMsg]);

    const documentContext = await getDocumentTextOrSelection();
    const response = await sendChatMessage({
      message: content,
      document_context: documentContext,
      use_rag: true,
      top_k: 4
    });

    setMessages((prev) => [...prev, { role: "assistant", content: response.answer }]);
  };

  return (
    <section>
      <h3>Chat</h3>
      <MessageList messages={messages} />
      <InputBox onSend={handleSend} />
    </section>
  );
}
