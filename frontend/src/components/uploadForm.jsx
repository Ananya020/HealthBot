import React, { useState } from "react";
import api from "../services/api";

const UploadForm = ({ setAnalysis }) => {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) return alert("Select a file");
    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);
      const resp = await api.post("/reports/analyze", formData);
      setAnalysis(resp.data);
    } catch (err) {
      console.error(err);
      alert("Error analyzing report");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form
      onSubmit={handleUpload}
      className="w-full max-w-md bg-white rounded-2xl shadow-lg p-6 flex flex-col space-y-4"
    >
      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
        className="border border-gray-300 rounded-xl px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400"
      />
      <button
        type="submit"
        className="bg-blue-600 text-white py-2 rounded-xl hover:bg-blue-700 transition disabled:opacity-50"
        disabled={loading}
      >
        {loading ? "Analyzing..." : "Upload & Analyze"}
      </button>
    </form>
  );
};

export default UploadForm;
