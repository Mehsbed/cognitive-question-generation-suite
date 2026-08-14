from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
import config
from rate_limiter import check_rate_limit
from client import LLMClient

app = FastAPI(title="LLM Wrapper API")
llm = LLMClient()

class Prompt(BaseModel):
    prompt: str


def verify_key(x_api_key: str = Header(None)):
    if x_api_key != config.API_KEY:
        raise HTTPException(401, "Invalid API Key")


@app.post("/generate")
async def generate(data: Prompt, _: str = Header(None, alias="x-api-key")):

    verify_key(_)

    if not check_rate_limit():
        raise HTTPException(429, "Rate limit exceeded")

    try:
        output = await llm.generate(data.prompt)
        return {"response": output}

    except Exception as e:
        raise HTTPException(500, str(e))
