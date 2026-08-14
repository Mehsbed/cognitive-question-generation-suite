from tenacity import retry, stop_after_attempt, wait_exponential
import httpx
import config

@retry(stop=stop_after_attempt(config.MAX_RETRIES),
       wait=wait_exponential(multiplier=1, min=1, max=10))
async def post_with_retry(url, json):
    async with httpx.AsyncClient(timeout=config.TIMEOUT) as client:
        r = await client.post(url, json=json)
        r.raise_for_status()
        return r.json()