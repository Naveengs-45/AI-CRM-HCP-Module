import { useState } from "react";
import api from "../api/api";

function AIAssistant({ setFormData }) {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSend = async () => {
    if (!message.trim()) {
      alert("Please enter a message.");
      return;
    }

    setLoading(true);
    setResponse("");

    try {
      const res = await api.post("/agent", {
        message: message,
      });

      // Auto-fill the interaction form
      setFormData((prev) => ({
        ...prev,
        ...res.data,
      }));

      // Friendly message instead of raw JSON
      setResponse(
        `✅ AI extracted the interaction successfully!

Doctor: ${res.data.hcp_name}
Type: ${res.data.interaction_type}
Date: ${res.data.interaction_date}
Topics: ${res.data.topics_discussed}
Sentiment: ${res.data.sentiment}

Please review the form and click "Save Interaction".`
      );

      setMessage("");
    } catch (error) {
      console.log("========== ERROR ==========");
      console.log(error);

      if (error.response) {
        console.log("Status:", error.response.status);
        console.log("Data:", error.response.data);
        alert(JSON.stringify(error.response.data, null, 2));
      } else if (error.request) {
        console.log("Request:", error.request);
        alert("No response received from backend.");
      } else {
        console.log("Message:", error.message);
        alert(error.message);
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="card">
      <h2>AI Assistant</h2>

      <textarea
        rows="8"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder={`Example:
Today I met Dr. Ravi.
Discussed Product X.
Shared brochure.
He was positive.`}
      />

      <button
        className="save-btn"
        onClick={handleSend}
        disabled={loading}
      >
        {loading ? "Thinking..." : "Ask AI"}
      </button>

      <div className="ai-response">
        <h3>AI Assistant</h3>
        <pre>{response}</pre>
      </div>
    </div>
  );
}

export default AIAssistant;