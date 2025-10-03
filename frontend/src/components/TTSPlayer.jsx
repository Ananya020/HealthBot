import React from "react";
import api from "../services/api";

const TTSPlayer = ({ text }) => {
  const playAudio = async () => {
    const resp = await api.post("/tts/", { text, lang: "en" });
    const audio = new Audio(resp.data.audio_path);
    audio.play();
  };

  return <button onClick={playAudio}>Play Summary</button>;
};

export default TTSPlayer;
