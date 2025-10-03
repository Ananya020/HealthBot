// src/pages/Dashboard.jsx
import React from "react";

const Dashboard = () => {
  return (
    <div>
      <h1>Dashboard</h1>
      <p>Welcome to your AI Medical Assistant</p>
      <ul>
        <li><a href="/reports">Reports</a></li>
        <li><a href="/chatbot">Chatbot</a></li>
        <li><a href="/reminders">Reminders</a></li>
        <li><a href="/appointments">Appointments</a></li>
      </ul>
    </div>
  );
};

export default Dashboard;
