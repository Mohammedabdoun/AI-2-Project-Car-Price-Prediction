from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import pandas as pd
import joblib

app = FastAPI(
    title="ZOLNKI CarPrice API",
    description="Backend API for Used Car Price Prediction",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("car_price_model.pkl")
df = pd.read_csv("cars_cleaned.csv")


class CarFeatures(BaseModel):
    year: int = Field(..., ge=1900, le=2030)
    manufacturer: str
    condition: str
    fuel: str
    odometer: float = Field(..., ge=0)
    transmission: str
    drive: str
    type: str


@app.get("/health")
def health_check():
    return {"status": "ok", "model_loaded": True, "rows_in_dataset": len(df)}


@app.get("/options")
def get_options():
    return {
        "min_year": int(df["year"].min()),
        "max_year": int(df["year"].max()),
        "min_mileage": int(df["odometer"].min()),
        "max_mileage": int(df["odometer"].max()),
        "manufacturers": sorted(df["manufacturer"].dropna().unique().tolist()),
        "conditions": sorted(df["condition"].dropna().unique().tolist()),
        "fuels": sorted(df["fuel"].dropna().unique().tolist()),
        "transmissions": sorted(df["transmission"].dropna().unique().tolist()),
        "drives": sorted(df["drive"].dropna().unique().tolist()),
        "types": sorted(df["type"].dropna().unique().tolist()),
    }


@app.post("/predict")
def predict_price(car: CarFeatures):
    try:
        input_df = pd.DataFrame([car.model_dump()])
        predicted_price = float(model.predict(input_df)[0])
        predicted_price = max(0.0, predicted_price)
        return {
            "predicted_price": round(predicted_price, 2),
            "currency": "USD",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")
