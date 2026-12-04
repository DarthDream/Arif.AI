from builtins import Exception, print

from google import genai
from config.settings import Settings

class GeminiService:
    def __init__(self):
        Settings.validate()

        self.client = genai.Client(
            api_key = Settings.API_KEY
        )

        self.model = Settings.MODEL

    def askAI(self, question):
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=question
            )

              
            return response.text

        except Exception as e:
            print(e)