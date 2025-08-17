import React from "react";
import ChurnForm from "./ChurnForm";

function App() {
  return (
    <div className="min-h-screen flex flex-col items-center justify-start bg-gray-100 py-10">
      {/* Title 3D Card */}
      <div className="title-card mb-12">
        Customer Churn Predictor
      </div>

      {/* Form Card */}
      <div className="card w-full max-w-lg">
        <ChurnForm />
      </div>
    </div>
  );
}

export default App;
