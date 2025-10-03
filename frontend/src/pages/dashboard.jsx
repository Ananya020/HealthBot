// src/pages/Dashboard.jsx
import React from "react";
import { useNavigate } from "react-router-dom";

const Dashboard = () => {
  const navigate = useNavigate();

  const cards = [
    { title: "Reports", description: "Upload and analyze medical reports", link: "/reports", color: "from-blue-400 to-blue-600" },
    { title: "Chatbot", description: "Ask health-related questions", link: "/chatbot", color: "from-green-400 to-green-600" },
    { title: "Reminders", description: "Set reminders for medications & checkups", link: "/reminders", color: "from-purple-400 to-purple-600" },
    { title: "Appointments", description: "Schedule medical appointments", link: "/appointments", color: "from-pink-400 to-pink-600" },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-100 via-white to-gray-50 p-6">
      <h1 className="text-4xl font-bold mb-2 text-gray-800">Dashboard</h1>
      <p className="text-gray-600 mb-8 text-lg">Welcome to your AI Medical Assistant</p>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {cards.map((card) => (
          <div
            key={card.title}
            className={`cursor-pointer rounded-2xl p-6 shadow-lg transform hover:scale-105 transition duration-300 bg-gradient-to-br ${card.color} text-white`}
            onClick={() => navigate(card.link)}
          >
            <h2 className="text-2xl font-semibold mb-2">{card.title}</h2>
            <p className="text-sm">{card.description}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Dashboard;

