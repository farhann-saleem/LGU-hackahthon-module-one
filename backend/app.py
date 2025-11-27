from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import pandas as pd
import joblib

# --------- Load trained model ----------

MODEL_PATH = "model/crop_yield_model.joblib"

try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    raise RuntimeError(f"Could not load model from {MODEL_PATH}: {e}")

# --------- FastAPI app setup ----------

app = FastAPI(
    title="Crop Yield Prediction API",
    description="Predict crop yield (tons per hectare) using a trained ML model.",
    version="1.0.0"
)

# Allow frontend (React/Vue/etc.) to call this API from browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # for production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------- Request / Response schemas ----------

class YieldRequest(BaseModel):
    rainfall_mm: float = Field(..., ge=0, description="Total rainfall in mm")
    temperature_celsius: float = Field(..., description="Average temperature in °C")
    fertilizer_used: int = Field(..., ge=0, le=1, description="0 = no, 1 = yes")
    irrigation_used: int = Field(..., ge=0, le=1, description="0 = no, 1 = yes")
    days_to_harvest: int = Field(..., ge=1, description="Number of days until harvest")
    region: str = Field(..., description="north / south / east / west")
    soil_type: str = Field(..., description="sandy / clay / loam / silt / peaty / chalky")
    crop: str = Field(..., description="cotton / rice / barley / soybean / wheat / maize")
    weather_condition: str = Field(..., description="cloudy / rainy / sunny")


class YieldResponse(BaseModel):
    predicted_yield: float
    unit: str = "tons_per_hectare"


# --------- Routes ----------

@app.get("/health", tags=["system"])
def health_check():
    """Simple health check endpoint."""
    return {"status": "ok", "model_loaded": True}


@app.post("/predict", response_model=YieldResponse, tags=["prediction"])
def predict_yield(payload: YieldRequest):
    """
    Predict crop yield (tons per hectare) from input features.
    """
    try:
        data = payload.model_dump()

        # Map API fields (snake_case) to model training column names
        row = {
            "Rainfall_mm": data["rainfall_mm"],
            "Temperature_Celsius": data["temperature_celsius"],
            "Fertilizer_Used": data["fertilizer_used"],
            "Irrigation_Used": data["irrigation_used"],
            "Days_to_Harvest": data["days_to_harvest"],
            "Region": data["region"].lower().strip(),
            "Soil_Type": data["soil_type"].lower().strip(),
            "Crop": data["crop"].lower().strip(),
            "Weather_Condition": data["weather_condition"].lower().strip(),
        }

        df = pd.DataFrame([row])

        pred = model.predict(df)[0]
        return YieldResponse(predicted_yield=float(round(pred, 3)))

    except Exception as e:
        # Log e in real app
        raise HTTPException(status_code=500, detail=f"Prediction failed: {e}")


# --------- Run with: uvicorn main:app --reload ----------

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
