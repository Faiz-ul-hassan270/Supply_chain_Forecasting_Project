from fastapi import FastAPI
from backend.routers import forecast, inventory, risk, shap_explain

app = FastAPI(title="Supply Chain Intelligence API", version="1.0")

app.include_router(forecast.router)
app.include_router(inventory.router)
app.include_router(risk.router)
app.include_router(shap_explain.router)

@app.get("/")
def root():
    return {"message": "Supply Chain Intelligence API is running"}