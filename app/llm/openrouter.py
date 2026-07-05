import requests

from app.config import settings


class OpenRouter:

    def __init__(self):

        self.url = f"{settings.OPENROUTER_BASE_URL}/chat/completions"

        self.headers = {

            "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",

            "Content-Type": "application/json"

        }

    def chat(self, prompt):

        payload = {

            "model": settings.MODEL_NAME,

            "messages": [

                {

                    "role": "user",

                    "content": prompt

                }

            ]

        }

        response = requests.post(

            self.url,

            headers=self.headers,

            json=payload,

            timeout=120

        )

        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]


llm = OpenRouter()