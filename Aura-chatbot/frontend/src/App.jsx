import React, { useState } from "react";
import ChatWindow from "./components/ChatWindow";
import Controls from "./components/Controls";
import "./App.css";

export default function App() {
  const [mode, setMode] = useState("text"); // text | mic | multimodal

  return (
    <div className="app">
      <h1>Aura — Multimodal Emotion Chatbot</h1>
      <Controls mode={mode} setMode={setMode} />
      <ChatWindow mode={mode} />
    </div>
  );
}
