import React, { useState } from "react";
import api from "../services/api";

const ReminderForm = () => {
  const [text, setText] = useState("");
  const [remindAt, setRemindAt] = useState("");
  const [message, setMessage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const resp = await api.post("/reminders", {
        text,
        remind_at: remindAt,
      });
      setMessage(`Reminder scheduled successfully.`);
      setText("");
      setRemindAt("");
    } catch (err) {
      setMessage("Error scheduling reminder");
      console.error(err);
    }
  };

  return (
    <div className="max-w-md mx-auto bg-white p-6 rounded-lg shadow-md">
      <h2 className="text-xl font-semibold mb-4">Schedule a Reminder</h2>
      <form onSubmit={handleSubmit} className="space-y-4">
        <input
          className="w-full border rounded px-3 py-2"
          type="text"
          placeholder="Reminder text"
          value={text}
          onChange={(e) => setText(e.target.value)}
          required
        />
        <input
          className="w-full border rounded px-3 py-2"
          type="datetime-local"
          value={remindAt}
          onChange={(e) => setRemindAt(e.target.value)}
          required
        />
        <button className="w-full bg-blue-600 text-white rounded py-2" type="submit">
          Schedule
        </button>
      </form>
      {message && <p className="mt-2 text-sm text-gray-600">{message}</p>}
    </div>
  );
};

export default ReminderForm;