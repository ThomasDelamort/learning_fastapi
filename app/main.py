from fastapi import FastAPI
from data.data import customers
from pydantic import BaseModel

class Customer(BaseModel):
    firstName: str
    lastName: str
    status: str

app = FastAPI()

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/api/customers", response_model=list[Customer])
def get_customers():
    return customers