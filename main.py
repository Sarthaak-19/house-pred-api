import joblib
import pandas as pd 
from fastapi import FastAPI ,HTTPException 
from pydantic import BaseModel ,Field 

app=FastAPI()

model=joblib.load("house_model.joblib")
features=joblib.load("house.features.joblib")

# input schema 
class HouseFeatures(BaseModel):
    MedInc: float = Field(gt=0, description="Median income in the block group")
    HouseAge: float = Field(gt=0, description="Median house age")
    AveRooms: float = Field(gt=0, description="Average rooms per household")
    AveBedrms: float = Field(gt=0, description="Average bedrooms per household")
    Population: float = Field(gt=0, description="Block group population")
    AveOccup: float = Field(gt=0, description="Average household occupancy")
    Latitude: float = Field(ge=-90, le=90, description="Geographical latitude")
    Longitude: float = Field(ge=-180, le=180, description="Geographical longitude")

@app.get("/")
def home():
    return {
        "message":"calfornia house price prediction",
        "status":"running",
        "endpoint":"send post request to predict"
    }


@app.get("/health")
def health ():
    return {
        "status":"running",
        "model":"RandomForestRegressror",
        "features":features,
        "avg_error":"$39,000"

    }


   
@app.post("/predict")
def predict(house: HouseFeatures):

    try:
        input_data = pd.DataFrame([{
            "MedInc": house.MedInc,
            "HouseAge": house.HouseAge,
            "AveRooms": house.AveRooms,
            "AveBedrms": house.AveBedrms,
            "Population": house.Population,
            "AveOccup": house.AveOccup,
            "Latitude": house.Latitude,
            "Longitude": house.Longitude
        }])

        # Match training feature order
        input_data = input_data[features]

        # Predict house price
        predicted = float(model.predict(input_data)[0])

        # Convert to dollars
        price_usd = predicted * 100000

        return {
            "predicted_price": round(price_usd, 2),
            "predicted_price_short": f"${price_usd:,.2f}",
            "message": "Prediction successful"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
