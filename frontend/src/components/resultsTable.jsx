import React from "react";

const ResultsTable = ({ analysis }) => {
  if (!analysis) return null;

  const { lab_values, interpretations, recommendations } = analysis;

  return (
    <table className="table-auto border">
      <thead>
        <tr>
          <th>Lab</th>
          <th>Value</th>
          <th>Interpretation</th>
          <th>Advice</th>
        </tr>
      </thead>
      <tbody>
        {Object.keys(lab_values).map((lab) => (
          <tr key={lab}>
            <td>{lab}</td>
            <td>{lab_values[lab]}</td>
            <td>{interpretations[lab]}</td>
            <td>{recommendations[lab]}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
};

export default ResultsTable;
