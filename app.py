from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import numpy as np

from fastapi.middleware.cors import CORSMiddleware

# ------------------ App init ------------------
app = FastAPI()

# ------------------ CORS ------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------ Load model & scaler ------------------
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

# ------------------ Request Schema ------------------
class AdInput(BaseModel):
    tv: float
    radio: float
    newspaper: float

# ------------------ Routes ------------------
@app.get("/")
def root():
    return {"message": "Ad Prediction API is running"}

@app.post("/predict")
def predict_sales(data: AdInput):
    # Convert input to array
    input_data = np.array([[data.tv, data.radio, data.newspaper]])

    # Scale input
    scaled_data = scaler.transform(input_data)

    # Prediction
    prediction = model.predict(scaled_data)

    return {
        "predicted_sales": round(float(prediction[0]), 2)
    }
