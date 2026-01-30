from fastapi import FastAPI
from pydantic import BaseModel
import joblib

from app.consts import MODEL_PATH

app = FastAPI()

# Load the model at startup
@app.on_event("startup")
async def load_model():
    global model
    model = joblib.load(MODEL_PATH)

class PredictionRequest(BaseModel):
    features: list[list[int]]

@app.get("/")
def home():
    print("HELLLLOPOPPP")
    prediction = model.predict([[1]])
    return {"demo": float(prediction)}

@app.get("/predict")
def predictx(x: int):
    print(f"predict with x={x}")
    prediction = model.predict([[x]])
    # prediction = model.predict([[x]])
    print(f"prediction: {prediction}")
    print(f"type prediction: {type(prediction)}")
    return {"demo": prediction.tolist()}
    # return {"asdasdom": 3324}
    # return 10

@app.post("/predict")
async def predict(request: PredictionRequest):
    predictions = model.predict(request.features)
    return {"predictions": predictions.tolist()}
