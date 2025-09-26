import React, { useState } from "react";
import { sendTextMessage } from "../utils/api";

export default function ChatWindow({ mode }) {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const handleSend = async () => {
    if (!input.trim()) return;
    const userMsg = { role: "user", text: input };
    setMessages((prev) => [...prev, userMsg]);

    try {
      const res = await sendTextMessage(input, mode);
      const botMsg = { role: "bot", text: res.response };
      setMessages((prev) => [...prev, botMsg]);
    } catch (e) {
      console.error(e);
    }
    setInput("");
  };

  return (
    <div className="chat-window">
      <div className="messages">
        {messages.map((m, i) => (
          <div
            key={i}
            className={m.role === "user" ? "msg user" : "msg bot"}
          >
            {m.text}
          </div>
        ))}
      </div>
      <div className="input-bar">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Type your message..."
        />
        <button onClick={handleSend}>Send</button>
      </div>
    </div>
  );
}
