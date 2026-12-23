import asyncio
from time import sleep
from fastapi import FastAPI

app = FastAPI()

@app.get("/sleep/sys")
def sys_sleep():
    sleep(1)
    return {"status": "ok"}

@app.get("/sleep/async-aio")
async def async_sleep():
    await asyncio.sleep(1)
    return {"status": "ok"}
