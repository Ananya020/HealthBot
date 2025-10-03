// src/components/AppointmentForm.jsx
import React, { useState } from "react";
import api from "../services/api";

const AppointmentForm = () => {
  const [title, setTitle] = useState("");
  const [scheduledAt, setScheduledAt] = useState("");
  const [message, setMessage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const resp = await api.post("/appointments/", {
        title,
        scheduled_at: scheduledAt,
      });
      setMessage(`Appointment scheduled for ${resp.data.scheduled_at}`);
      setTitle("");
      setScheduledAt("");
    } catch (err) {
      setMessage("Error scheduling appointment");
      console.error(err);
    }
  };

  return (
    <div>
      <h2>Schedule an Appointment</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
        />
        <input
          type="datetime-local"
          value={scheduledAt}
          onChange={(e) => setScheduledAt(e.target.value)}
          required
        />
        <button type="submit">Schedule</button>
      </form>
      {message && <p>{message}</p>}
    </div>
  );
};

export default AppointmentForm;
