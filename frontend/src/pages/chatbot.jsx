import React from "react";
import ChatbotUI from "../components/chatbotUI";

const Chatbot = () => {
  return (
    <div className="min-h-screen bg-gray-100 p-6 flex flex-col items-center">
      <h1 className="text-3xl font-bold mb-4 text-gray-800">Virtual Nurse Chatbot</h1>
      <p className="text-gray-600 mb-6 text-center max-w-md">
        Ask your health-related questions or get personalized advice.
      </p>
      <ChatbotUI />
    </div>
  );
};

export default Chatbot;
