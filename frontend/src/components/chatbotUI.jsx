import React, { useState, useRef, useEffect } from "react";
import api from "../services/api";

const ChatbotUI = () => {
  const [msg, setMsg] = useState("");
  const [chat, setChat] = useState([]);
  const [ragAnswer, setRagAnswer] = useState("");
  const chatEndRef = useRef(null);

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [chat, ragAnswer]);

  const sendMessage = async () => {
    if (!msg) return;
    try {
      const resp = await api.post("/chatbot", { message: msg });
      setChat([...chat, { user: msg, bot: resp.data.response }]);
      setMsg("");
    } catch (err) {
      console.error(err);
      alert("Error sending message");
    }
  };

  const askRag = async () => {
    if (!msg) return;
    try {
      const resp = await api.post("/rag", { query: msg });
      setRagAnswer(resp.data.answer);
      setMsg("");
    } catch (err) {
      console.error(err);
      alert("Error fetching RAG answer");
    }
  };

  return (
    <div className="w-full max-w-lg bg-white rounded-2xl shadow-lg p-4 flex flex-col">
      <div className="flex-1 overflow-y-auto h-96 p-2 mb-4 border rounded-lg bg-gray-50">
        {chat.map((c, i) => (
          <div key={i} className="mb-3">
            <div className="text-right">
              <span className="inline-block bg-blue-500 text-white px-3 py-1 rounded-xl">
                You: {c.user}
              </span>
            </div>
            <div className="text-left mt-1">
              <span className="inline-block bg-gray-200 text-gray-800 px-3 py-1 rounded-xl">
                Bot: {c.bot}
              </span>
            </div>
          </div>
        ))}
        {ragAnswer && (
          <div className="mt-3">
            <span className="inline-block bg-green-100 text-green-800 px-3 py-1 rounded-xl">
              RAG: {ragAnswer}
            </span>
          </div>
        )}
        <div ref={chatEndRef} />
      </div>

      <div className="flex space-x-2">
        <input
          className="flex-1 border border-gray-300 rounded-xl px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400 focus:border-transparent"
          type="text"
          placeholder="Type your message..."
          value={msg}
          onChange={(e) => setMsg(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
        />
        <button
          className="bg-blue-500 text-white px-4 py-2 rounded-xl hover:bg-blue-600 transition"
          onClick={sendMessage}
        >
          Send
        </button>
        <button
          className="bg-green-500 text-white px-4 py-2 rounded-xl hover:bg-green-600 transition"
          onClick={askRag}
        >
          RAG
        </button>
      </div>
    </div>
  );
};

export default ChatbotUI;
