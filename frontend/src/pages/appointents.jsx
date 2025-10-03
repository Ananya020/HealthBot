import React from "react";
import AppointmentForm from "../components/AppointmentForm";

const Appointments = () => {
  return (
    <div className="min-h-screen bg-gray-100 p-6 flex flex-col items-center">
      <h1 className="text-3xl font-bold mb-4 text-gray-800">Appointments</h1>
      <p className="text-gray-600 mb-6 text-center max-w-md">
        Schedule your medical appointments easily and get reminders.
      </p>
      <AppointmentForm />
    </div>
  );
};

export default Appointments;
