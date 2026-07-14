import { useState } from "react";
import api from "../api/api";

function InteractionTable() {
  const [interactions, setInteractions] = useState([]);
  const [showTable, setShowTable] = useState(false);

  const fetchInteractions = async () => {
    try {
      const response = await api.get("/interactions");
      setInteractions(response.data);
      setShowTable(true);
    } catch (error) {
      console.error("Error fetching interactions:", error);
    }
  };

  const handleDelete = async (id) => {
    const confirmDelete = window.confirm(
      "Are you sure you want to delete this interaction?"
    );

    if (!confirmDelete) return;

    try {
      await api.delete(`/interaction/${id}`);

      alert("Interaction deleted successfully!");

      fetchInteractions();
    } catch (error) {
      console.error(error);
      alert("Failed to delete interaction.");
    }
  };

  return (
    <div className="card table-card">
      <h2>Previous Interactions</h2>

      {!showTable && (
        <button
          className="save-btn"
          onClick={fetchInteractions}
        >
          View All Interactions
        </button>
      )}

      {showTable && (
        <>
          <button
            className="save-btn"
            onClick={() => setShowTable(false)}
            style={{ marginBottom: "15px" }}
          >
            Hide Interactions
          </button>

          <table className="interaction-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>HCP</th>
                <th>Type</th>
                <th>Date</th>
                <th>Time</th>
                <th>Sentiment</th>
                <th>Actions</th>
              </tr>
            </thead>

            <tbody>
              {interactions.map((item) => (
                <tr key={item.id}>
                  <td>{item.id}</td>
                  <td>{item.hcp_name}</td>
                  <td>{item.interaction_type}</td>
                  <td>{item.interaction_date}</td>
                  <td>{item.interaction_time}</td>
                  <td>{item.sentiment}</td>

                  <td>
                    <button className="edit-btn">
                      Edit
                    </button>

                    <button
                      className="delete-btn"
                      onClick={() => handleDelete(item.id)}
                    >
                      Delete
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </>
      )}
    </div>
  );
}

export default InteractionTable;