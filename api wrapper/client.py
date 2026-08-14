from retry import post_with_retry
import config

class LLMClient:

    async def generate(self, prompt: str):
        payload = {
            "model": "gpt-oss:20b",
            "prompt": prompt,
            "max_tokens": 512
        }

        response = await post_with_retry(config.LLM_ENDPOINT, payload)

        return response["response"]