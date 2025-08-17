AI Customer Churn Predictor

A full-stack AI-powered web application that predicts whether a customer is likely to churn based on their service usage data. The frontend is built with React + TailwindCSS, and the backend is powered by FastAPI.

🚀 Features

Dynamic web form for entering customer details.

Predict churn in real-time using an AI/ML backend.

Professional UI/UX with modern form styling, tables, and result display.

Result feedback with colored boxes:

Orange for “Customer Will Churn”

Light green for “Customer Will Stay”

Cross-Origin Support for seamless frontend-backend communication.

🛠️ Tech Stack

Frontend:

React 18

TailwindCSS (with postcss & autoprefixer)

Vite

Backend:

Python 3.x

FastAPI

Uvicorn

Others:

Fetch API for frontend-backend communication

Local development server (CORS enabled)


📂 Project Structure
ai-customer-churn-predictor/
│
├─ backend/
│  ├─ main.py               # FastAPI app and prediction logic
│
├─ frontend/
│  ├─ src/
│  │  ├─ App.jsx            # Main app component
│  │  ├─ ChurnForm.jsx      # Form and table UI
│  │  ├─ main.jsx           # ReactDOM rendering
│  │  └─ index.css          # TailwindCSS styling
│  ├─ package.json
│  ├─ tailwind.config.js
│  └─ postcss.config.js
│
├─ README.md
└─ requirements.txt         # Backend dependencies


⚡ Installation & Setup
1️⃣ Backend
cd backend
python -m venv venv
# Activate the virtual environment
# Windows: venv\Scripts\activate
# Linux/macOS: source venv/bin/activate

pip install fastapi uvicorn


To run the backend:

uvicorn main:app --reload


The backend will run at: http://127.0.0.1:8000

2️⃣ Frontend
cd frontend
npm install


Start the frontend development server:

npm run dev


The frontend will run at: http://localhost:5173

📋 Usage

Open the frontend in your browser.

Fill in the customer details.

Click the Predict button.

View the result in a colored rounded box:

Orange → Customer Will Churn

Light Green → Customer Will Stay

🔧 Customization

You can modify prediction logic in backend/main.py.

UI styling can be updated in frontend/src/index.css.

Add more customer attributes in ChurnForm.jsx and in the backend model.

🌐 Deployment

This project can be deployed using platforms like Vercel (frontend) and Render/Heroku (backend).

Make sure to update the fetch URL in ChurnForm.jsx to the deployed backend URL.

📄 License

This project is open-source under the MIT License.