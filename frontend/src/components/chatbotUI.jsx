import React, { useState } from "react";
import api from "../services/api";

const ChatbotUI = () => {
  const [msg, setMsg] = useState("");
  const [chat, setChat] = useState([]);

  const sendMessage = async () => {
    const resp = await api.post("/chatbot/", { message: msg });
    setChat([...chat, { user: msg, bot: resp.data.reply }]);
    setMsg("");
  };

  return (
    <div>
      <div className="chat-window">
        {chat.map((c, i) => (
          <div key={i}>
            <b>You:</b> {c.user} <br />
            <b>Bot:</b> {c.bot}
          </div>
        ))}
      </div>
      <input value={msg} onChange={(e) => setMsg(e.target.value)} />
      <button onClick={sendMessage}>Send</button>
    </div>
  );
};

export default ChatbotUI;
