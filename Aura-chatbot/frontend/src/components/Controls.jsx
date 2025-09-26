import React from "react";

export default function Controls({ mode, setMode }) {
  return (
    <div className="controls">
      <label>
        <input
          type="radio"
          name="mode"
          value="text"
          checked={mode === "text"}
          onChange={() => setMode("text")}
        />
        Text
      </label>
      <label>
        <input
          type="radio"
          name="mode"
          value="mic"
          checked={mode === "mic"}
          onChange={() => setMode("mic")}
        />
        Mic (tone + text)
      </label>
      <label>
        <input
          type="radio"
          name="mode"
          value="multimodal"
          checked={mode === "multimodal"}
          onChange={() => setMode("multimodal")}
        />
        Multimodal (text + face + tone)
      </label>
    </div>
  );
}
