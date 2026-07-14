import { useState } from "react";
import Navbar from "../components/Navbar";
import InteractionForm from "../components/InteractionForm";
import AIAssistant from "../components/AIAssistant";
import InteractionTable from "../components/InteractionTable";

function Dashboard() {

  const [formData, setFormData] = useState({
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

  return (
    <>
      <Navbar />

      <div className="dashboard-container">
        <div className="left-panel">
          <InteractionForm
  formData={formData}
  setFormData={setFormData}
/>

{/* <InteractionTable key={JSON.stringify(formData)} /> */}
        </div>

        <div className="right-panel">
          <AIAssistant
            setFormData={setFormData}
          />
        </div>
      </div>

      {/* <InteractionTable /> */}
      <InteractionTable key={JSON.stringify(formData)} />
    </>
  );
}

export default Dashboard;