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
            response = self.client.models.generate_content_stream(
                model=self.model,
                contents=question
            )

            for chunk in response:
                if chunk.text:
                    yield chunk.text

        except Exception as e:
            print(e)