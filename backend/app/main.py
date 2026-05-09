from fastapi import FastAPI
from .routers import debts

app = FastAPI(title="Debt Tracker API")

app.include_router(debts.router)

@app.get("/")
def root():
    return {"message": "Debt Tracker API is running"}