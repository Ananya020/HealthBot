import React, { useState } from "react";
import api from "../services/api";

const UploadForm = ({ setAnalysis }) => {
  const [file, setFile] = useState(null);

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) return alert("Select a file");
    const formData = new FormData();
    formData.append("file", file);

    const resp = await api.post("/reports/analyze", formData);
    setAnalysis(resp.data);
  };

  return (
    <form onSubmit={handleUpload}>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button type="submit">Upload & Analyze</button>
    </form>
  );
};

export default UploadForm;
