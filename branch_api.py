# Catch-up file: Session 13, end of step 1.
# Behind? From the adv-genai folder:  copy catchup\s13\step1.py mywork\branch_api.py
"""Sessions 8 and 13: our branch is a service, and one endpoint asks an LLM."""

import os

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from openai import AsyncOpenAI
from pydantic import BaseModel, Field,ValidationError
from typing import Literal

HEAD_OFFICE = "http://127.0.0.1:8006"
KEY = "demo-key"
RATES = {"USD": 84.5, "EUR": 91.2, "GBP": 107.3}

app = FastAPI(title="Setu Bank Branch API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/rates/{currency}")
def get_rate(currency: str):
    if currency not in RATES:
        raise HTTPException(status_code=404, detail=f"no rate for {currency}")
    return {"currency": currency, "rate": RATES[currency]}


class Application(BaseModel):
    name: str = Field(min_length=1)
    amount: int = Field(gt=0)


applications = []


@app.post("/applications", status_code=201)
def create_application(application: Application):
    applications.append(application)
    return {"id": f"BR-{len(applications)}", "name": application.name, "amount": application.amount}


@app.get("/quote")
async def quote(amount: int, currency: str = "USD"):
    headers = {"Authorization": f"Bearer {KEY}"}
    try:
        async with httpx.AsyncClient(base_url=HEAD_OFFICE, headers=headers) as client:
            response = await client.get("/rates", params={"from": currency, "to": "INR"})
    except httpx.ConnectError:
        raise HTTPException(status_code=502, detail="the head office is not answering")
    if response.status_code == 404:
        raise HTTPException(status_code=404, detail=f"the head office has no rate for {currency}")
    response.raise_for_status()
    rate = response.json()["rate"]
    return {"amount": amount, "currency": currency, "rate": rate, "rupees": round(amount * rate)}

load_dotenv(override=True)
client=  AsyncOpenAI(api_key=os.getenv("API_KEY"),base_url=os.getenv("BASE_URL"))
content="""you are bank assist for setu bank, give response in json format only
containing category and urgent where
category must be from these card, account, digital and urgent must be from these it can be low, medium, high"""

class Complaint(BaseModel):
    message:str=Field(min_length=10)
    
class Classify(BaseModel):
      urgent:Literal["low","medium","high"] 
      category:Literal["card","account","digital"] 

@app.post("/classify")
async def classify(complaint:Complaint):    
   message=[{"role":"system","content":content},{"role":"user","content":complaint.message}]
   response=await client.chat.completions.create(model=os.getenv("MODEL"),messages=message,response_format={"type":"json_object"})
   raw=response.choices[0].message.content
   try:
       return Classify.model_validate_json(raw)
   except ValidationError as ve:
       raise HTTPException(status_code=500,detail="LLM response is uncoverd boundries")
   