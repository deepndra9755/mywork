import asyncio
import time
import httpx
from pydantic import BaseModel,Field,ValidationError
import time

Base_URL="http://127.0.0.1:8006"
KEY="demo-key"

class Application(BaseModel):
    name:str=Field(min_length=1)
    amount:int=Field(gt=0)
    
async def get_rates():
    header={"Authorization":"Bearer demo-key"}
    async with httpx.AsyncClient(base_url=Base_URL,headers=header) as client:
        # header={"Content-Type":"application/json",}
        await asyncio.sleep(3)
        print("api_caller function started")
        response=await client.get("/rates",params={"from":"USD","to":"INR"})
        print("response ",response.json())

    
       
if __name__ =="__main__":
   
    asyncio.run(check({"name":"deeependra","amount":20}))