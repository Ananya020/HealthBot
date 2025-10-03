import React from "react";

const ResultsTable = ({ analysis }) => {
  if (!analysis) return null;

  const { lab_values, interpretations, recommendations } = analysis;

  return (
    <div className="overflow-x-auto w-full rounded-2xl shadow-lg bg-white p-4">
      <table className="min-w-full border-collapse">
        <thead>
          <tr className="bg-gray-200 text-left">
            <th className="px-4 py-2">Lab</th>
            <th className="px-4 py-2">Value</th>
            <th className="px-4 py-2">Interpretation</th>
            <th className="px-4 py-2">Advice</th>
          </tr>
        </thead>
        <tbody>
          {Object.keys(lab_values).map((lab) => (
            <tr key={lab} className="border-t hover:bg-gray-50">
              <td className="px-4 py-2">{lab}</td>
              <td className="px-4 py-2">{lab_values[lab]}</td>
              <td className="px-4 py-2">{interpretations[lab]}</td>
              <td className="px-4 py-2">{recommendations[lab]}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default ResultsTable;
