import React, { useState } from "react";
import api from "../services/api";

const ReminderForm = () => {
  const [text, setText] = useState("");
  const [remindAt, setRemindAt] = useState("");
  const [message, setMessage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post("/reminders", { text, remind_at: remindAt });
      setMessage("Reminder scheduled successfully!");
      setText("");
      setRemindAt("");
    } catch (err) {
      console.error(err);
      setMessage("Error scheduling reminder.");
    }
  };

  return (
    <div className="w-full max-w-md bg-white rounded-2xl shadow-lg p-6">
      <form onSubmit={handleSubmit} className="flex flex-col space-y-4">
        <input
          type="text"
          placeholder="Reminder text"
          value={text}
          onChange={(e) => setText(e.target.value)}
          className="border border-gray-300 rounded-xl px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-400"
          required
        />
        <input
          type="datetime-local"
          value={remindAt}
          onChange={(e) => setRemindAt(e.target.value)}
          className="border border-gray-300 rounded-xl px-4 py-2 focus:outline-none focus:ring-2 focus:ring-purple-400"
          required
        />
        <button
          type="submit"
          className="bg-purple-600 text-white py-2 rounded-xl hover:bg-purple-700 transition"
        >
          Schedule
        </button>
      </form>
      {message && (
        <p className="mt-4 text-center text-gray-700 font-medium">{message}</p>
      )}
    </div>
  );
};

export default ReminderForm;
