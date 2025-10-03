import React from "react";
import ReminderForm from "../components/ReminderForm";

const Reminders = () => {
  return (
    <div className="min-h-screen bg-gray-100 p-6 flex flex-col items-center">
      <h1 className="text-3xl font-bold mb-4 text-gray-800">Reminders</h1>
      <p className="text-gray-600 mb-6 text-center max-w-md">
        Schedule reminders for medications, checkups, or any important tasks.
      </p>
      <ReminderForm />
    </div>
  );
};

export default Reminders;
