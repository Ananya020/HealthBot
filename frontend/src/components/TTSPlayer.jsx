import React, { useState } from "react";
import api from "../services/api";

const TTSPlayer = ({ text }) => {
  const [loading, setLoading] = useState(false);

  const playAudio = async () => {
    try {
      setLoading(true);
      const resp = await api.post("/tts", { text, lang: "en" });
      const audio = new Audio(resp.data.audio_path);
      audio.play();
    } catch (err) {
      console.error(err);
      alert("Error playing audio");
    } finally {
      setLoading(false);
    }
  };

  return (
    <button
      onClick={playAudio}
      className="bg-green-600 text-white py-2 px-6 rounded-xl hover:bg-green-700 transition mt-2"
      disabled={loading}
    >
      {loading ? "Loading..." : "Play Summary"}
    </button>
  );
};

export default TTSPlayer;
