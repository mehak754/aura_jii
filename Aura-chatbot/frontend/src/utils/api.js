import axios from "axios";

const API_BASE = import.meta.env.VITE_BACKEND_URL || "http://localhost:8000";

export async function sendTextMessage(text, mode = "text") {
  const formData = new FormData();
  formData.append("mode", mode);
  formData.append("text", text);

  const res = await axios.post(`${API_BASE}/respond`, formData);
  return res.data;
}

