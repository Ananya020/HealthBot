import React, { useState } from "react";
import UploadForm from "../components/uploadForm";
import ResultsTable from "../components/resultsTable";
import TTSPlayer from "../components/TTSPlayer";

const Reports = () => {
  const [analysis, setAnalysis] = useState(null);

  return (
    <div className="min-h-screen bg-gray-100 p-6 flex flex-col items-center">
      <h1 className="text-3xl font-bold mb-4 text-gray-800">Medical Reports</h1>
      <p className="text-gray-600 mb-6 text-center max-w-md">
        Upload your lab reports to get AI-powered interpretations and advice.
      </p>

      <UploadForm setAnalysis={setAnalysis} />

      {analysis && (
        <div className="mt-6 w-full max-w-4xl flex flex-col items-center space-y-6">
          <ResultsTable analysis={analysis} />
          <TTSPlayer text={analysis.summary || "Here is your report summary"} />
        </div>
      )}
    </div>
  );
};

export default Reports;
