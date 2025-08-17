import { useState } from "react";

export default function ChurnForm() {
  const [form, setForm] = useState({
    Gender: "Male",
    SeniorCitizen: 0,
    Partner: "Yes",
    Dependents: "No",
    Tenure: 1,
    PhoneService: "Yes",
    MultipleLines: "No",
    InternetService: "DSL",
    OnlineSecurity: "No",
    OnlineBackup: "No",
    DeviceProtection: "No",
    TechSupport: "No",
    StreamingTV: "No",
    StreamingMovies: "No",
    Contract: "Month-to-month",
    PaperlessBilling: "Yes",
    PaymentMethod: "Electronic check",
    MonthlyCharges: 50,
    TotalCharges: 50,
  });

  const [result, setResult] = useState("");

  const handleChange = (e) => {
    const { name, value } = e.target;
    setForm({ ...form, [name]: value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });
      const data = await res.json();
      setResult(
        data.churn ? "⚠️ Customer Will Churn" : "✅ Customer Will Stay"
      );
    } catch {
      setResult("❌ Backend not reachable");
    }
  };

  const inputClass =
    "border border-gray-300 rounded-lg p-2 w-full focus:outline-none focus:ring-2 focus:ring-blue-400 transition";

  return (
    <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50 p-4">


      <form
        onSubmit={handleSubmit}
        className="w-full max-w-4xl bg-white p-6 rounded-xl shadow-md"
      >
        <table className="table-auto w-full border border-gray-300 border-collapse rounded-lg">
          <thead>
            <tr className="bg-blue-100 border-b border-gray-300">
              <th className="px-4 py-2 border border-gray-300">Field</th>
              <th className="px-4 py-2 border border-gray-300">Value</th>
            </tr>
          </thead>
          <tbody>
            {Object.entries(form).map(([key, value]) => {
              const isSelect =
                typeof value === "string" &&
                !["TotalCharges", "MonthlyCharges", "Tenure", "SeniorCitizen"].includes(
                  key
                );

              const label = key.replace(/([A-Z])/g, " $1").trim();

              return (
                <tr
                  key={key}
                  className="hover:bg-gray-50 border-b border-gray-300"
                >
                  <td className="px-4 py-2 font-semibold border border-gray-300">
                    {label}
                  </td>
                  <td className="px-4 py-2 border border-gray-300">
                    {isSelect ? (
                      <select
                        name={key}
                        value={value}
                        onChange={handleChange}
                        className={inputClass}
                      >
                        {key === "Gender" && (
                          <>
                            <option>Male</option>
                            <option>Female</option>
                          </>
                        )}
                        {key === "Partner" ||
                        key === "Dependents" ||
                        key === "PhoneService" ||
                        key === "OnlineSecurity" ||
                        key === "OnlineBackup" ||
                        key === "DeviceProtection" ||
                        key === "TechSupport" ||
                        key === "StreamingTV" ||
                        key === "StreamingMovies" ||
                        key === "PaperlessBilling" ? (
                          <>
                            <option>Yes</option>
                            <option>No</option>
                          </>
                        ) : null}
                        {key === "MultipleLines" && (
                          <>
                            <option>No</option>
                            <option>Yes</option>
                            <option>No phone service</option>
                          </>
                        )}
                        {key === "InternetService" && (
                          <>
                            <option>DSL</option>
                            <option>Fiber optic</option>
                            <option>No</option>
                          </>
                        )}
                        {key === "Contract" && (
                          <>
                            <option>Month-to-month</option>
                            <option>One year</option>
                            <option>Two year</option>
                          </>
                        )}
                        {key === "PaymentMethod" && (
                          <>
                            <option>Electronic check</option>
                            <option>Mailed check</option>
                            <option>Bank transfer (automatic)</option>
                            <option>Credit card (automatic)</option>
                          </>
                        )}
                      </select>
                    ) : (
                      <input
                        name={key}
                        type="number"
                        value={value}
                        onChange={handleChange}
                        placeholder={label}
                        min={0}
                        className={inputClass}
                      />
                    )}
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>

        <div className="flex justify-center mt-6">
          <button type="submit" className="predict-btn">
            Predict
          </button>
        </div>

        {result && (
  <div
    className={`result ${
      result.includes("⚠️") ? "churn" : "stay"
    }`}
  >
    {result}
  </div>
)}
      </form>
    </div>
  );
}
