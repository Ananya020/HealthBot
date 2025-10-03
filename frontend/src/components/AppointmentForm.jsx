import React, { useState } from "react";
import api from "../services/api";

const AppointmentForm = () => {
  const [title, setTitle] = useState("");
  const [scheduledAt, setScheduledAt] = useState("");
  const [message, setMessage] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const scheduledDateTime = new Date(`${scheduledAt}`).toISOString();
      await api.post("/appointments", { 
        title, 
        scheduled_at: scheduledDateTime 
      });
      setMessage("Appointment scheduled successfully!");
      setTitle(""); 
      setScheduledAt("");
    } catch (err) {
      console.error(err);
      setMessage("Failed to schedule appointment.");
    }
  };

  return (
    <div className="w-full max-w-md bg-white rounded-2xl shadow-lg p-6">
      <form onSubmit={handleSubmit} className="flex flex-col space-y-4">
        <input
          type="text"
          placeholder="Appointment Title"
          className="border border-gray-300 rounded-xl px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
        />
        <input
          type="datetime-local"
          className="border border-gray-300 rounded-xl px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400"
          value={scheduledAt}
          onChange={(e) => setScheduledAt(e.target.value)}
          required
        />
        <button
          type="submit"
          className="bg-blue-600 text-white py-2 rounded-xl hover:bg-blue-700 transition"
        >
          Schedule
        </button>
      </form>
      {message && <p className="mt-4 text-center text-gray-700">{message}</p>}
    </div>
  );
};

export default AppointmentForm;
