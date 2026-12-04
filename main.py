from UI.gradioApp import GradioApp

class Application:
    def __init__(self):
        self.gradio_app = GradioApp()

    def run(self):
        self.gradio_app.launch()

app = Application()
app.run()