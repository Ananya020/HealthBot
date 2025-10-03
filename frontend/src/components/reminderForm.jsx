// src/components/ReminderForm.jsx
import React, { useState } from "react";
import api from "../services/api";

const ReminderForm = () => {
  const [text, setText] = useState("");
  const [remindAt, setRemindAt] = useState("");
  const [message, setMessage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const resp = await api.post("/reminders/", {
        text,
        remind_at: remindAt,
      });
      setMessage(`Reminder scheduled for ${resp.data.remind_at}`);
      setText("");
      setRemindAt("");
    } catch (err) {
      setMessage("Error scheduling reminder");
      console.error(err);
    }
  };

  return (
    <div>
      <h2>Schedule a Reminder</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Reminder text"
          value={text}
          onChange={(e) => setText(e.target.value)}
          required
        />
        <input
          type="datetime-local"
          value={remindAt}
          onChange={(e) => setRemindAt(e.target.value)}
          required
        />
        <button type="submit">Schedule</button>
      </form>
      {message && <p>{message}</p>}
    </div>
  );
};

export default ReminderForm;
