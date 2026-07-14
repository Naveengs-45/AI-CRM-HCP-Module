import { useState } from "react";
import api from "../api/api";

function InteractionForm({ formData, setFormData }) {
//   const [formData, setFormData] = useState({
//   hcp_name: "",
//   interaction_type: "Meeting",
//   interaction_date: "",
//   interaction_time: "",
//   attendees: "",
//   topics_discussed: "",
//   materials_shared: "",
//   samples_distributed: "",
//   sentiment: "",
//   outcomes: "",
//   follow_up_actions: "",
// });

  const handleChange = (e) => {
    const { name, value } = e.target;

    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };


const handleSubmit = async () => {
  try {
    const response = await api.post("/log-interaction", formData);

    console.log(response.data);

    alert("Interaction saved successfully!");

setFormData({
  hcp_name: "",
  interaction_type: "Meeting",
  interaction_date: "",
  interaction_time: "",
  attendees: "",
  topics_discussed: "",
  materials_shared: "",
  samples_distributed: "",
  sentiment: "",
  outcomes: "",
  follow_up_actions: "",
});

  } catch (error) {
    console.error(error);
    alert("Failed to save interaction.");
  }
};



  return (
    <div className="card">
      <h2>Log HCP Interaction</h2>

      <div className="form-grid">
        <div className="form-group">
          <label>HCP Name</label>
          <input
            type="text"
            name="hcp_name"
            value={formData.hcp_name}
            onChange={handleChange}
            placeholder="Search or select HCP..."
          />
        </div>

        <div className="form-group">
          <label>Interaction Type</label>
          <select
            name="interaction_type"
            value={formData.interaction_type}
            onChange={handleChange}
          >
            <option>Meeting</option>
            <option>Call</option>
            <option>Email</option>
            <option>Conference</option>
          </select>
        </div>

        <div className="form-group">
          <label>Date</label>
          <input
            type="date"
            name="interaction_date"
            value={formData.interaction_date}
            onChange={handleChange}
            />
        </div>

        <div className="form-group">
          <label>Time</label>
          <input
            type="time"
            name="interaction_time"
            value={formData.interaction_time}
            onChange={handleChange}
          />
        </div>
      </div>

      <div className="form-group">
        <label>Attendees</label>
        <input
          type="text"
          name="attendees"
          value={formData.attendees}
          onChange={handleChange}
          placeholder="Enter attendee names"
        />
      </div>

      <div className="form-group">
        <label>Topics Discussed</label>
        <textarea
          rows="3"
          name="topics_discussed"
          value={formData.topics_discussed}
          onChange={handleChange}
          placeholder="Enter discussion topics"
        ></textarea>
      </div>

      <div className="form-group">
        <label>Materials Shared</label>
        <input
          type="text"
          name="materials_shared"
          value={formData.materials_shared}
          onChange={handleChange}
          placeholder="Brochure, Product Guide..."
        />
      </div>

      <div className="form-group">
        <label>Samples Distributed</label>
        <input
          type="text"
          name="samples_distributed"
          value={formData.samples_distributed}
          onChange={handleChange}
          placeholder="Sample details..."
        />
      </div>

      <div className="form-group">
        <label>Observed HCP Sentiment</label>

        <div className="radio-group">
          <label>
            <input
              type="radio"
              name="sentiment"
              value="Positive"
              checked={formData.sentiment === "Positive"}
              onChange={handleChange}
            />
            Positive
          </label>

          <label>
            <input
              type="radio"
              name="sentiment"
              value="Neutral"
              checked={formData.sentiment === "Neutral"}
              onChange={handleChange}
            />
            Neutral
          </label>

          <label>
            <input
              type="radio"
              name="sentiment"
              value="Negative"
              checked={formData.sentiment === "Negative"}
              onChange={handleChange}
            />
            Negative
          </label>
        </div>
      </div>

      <div className="form-group">
        <label>Outcomes</label>
        <textarea
          rows="3"
          name="outcomes"
          value={formData.outcomes}
          onChange={handleChange}
          placeholder="Key outcomes"
        ></textarea>
      </div>

      <div className="form-group">
        <label>Follow-up Actions</label>
        <textarea
          rows="3"
          name="follow_up_actions"
          value={formData.follow_up_actions}
          onChange={handleChange}
          placeholder="Next actions"
        ></textarea>
      </div>

      <button className="save-btn" onClick={handleSubmit}>
      Save Interaction
          </button>
    </div>
  );
}

export default InteractionForm;