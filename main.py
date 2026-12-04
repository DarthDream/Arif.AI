from services.geminiService import GeminiService

class Application:
    def __init__(self):
        self.ai = GeminiService()

    def start(self):
        print("===== GEMINI AI ASSISTANT =====")

        while True:
            question = input("enter your question: ")

            if question.lower() == "exit":
                break

            if not question.strip():
                print("enter your question...")
                continue

            print("AI preparing response...")

            for chunk in self.ai.askAI(question):
                print(chunk, end="")


            print("\n\n")

app = Application()
app.start()