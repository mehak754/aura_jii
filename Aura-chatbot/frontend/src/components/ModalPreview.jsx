import React from "react";

export default function ModalPreview({ mode }) {
  return (
    <div className="modal-preview">
      {mode === "multimodal" ? (
        <p>Webcam preview will show here for emotion detection.</p>
      ) : (
        <p>No webcam active</p>
      )}
    </div>
  );
}
