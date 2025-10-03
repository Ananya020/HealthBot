// src/pages/Reports.jsx
import React, { useState } from "react";
import UploadForm from "../components/UploadForm";
import ResultsTable from "../components/ResultsTable";
import TTSPlayer from "../components/TTSPlayer";

const Reports = () => {
  const [analysis, setAnalysis] = useState(null);

  return (
    <div>
      <h1>Medical Reports</h1>
      <UploadForm setAnalysis={setAnalysis} />
      {analysis && (
        <>
          <ResultsTable analysis={analysis} />
          <TTSPlayer text={analysis.summary || "Here is your report summary"} />
        </>
      )}
    </div>
  );
};

export default Reports;
