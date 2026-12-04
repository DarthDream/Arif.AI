
css = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.gradio-container {
    background: #0b0d17 !important;
    font-family: 'Inter', sans-serif !important;
    max-width: 1100px !important;
    margin: auto !important;
}

/* Header */
.header {
    text-align: center;
    padding: 25px;
    background: linear-gradient(135deg, #17152e, #101729);
    border: 1px solid #29274a;
    border-radius: 18px;
    margin-bottom: 20px;
}

.header h1 {
    color: #a78bfa !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}

/* Markdown */
.markdown {
    color: #cbd5e1 !important;
}

/* Chatbot */
.chatbot {
    border: 1px solid #292c46 !important;
    border-radius: 18px !important;
    background: #111426 !important;
}

/* Message input */
textarea {
    background: #171a2d !important;
    color: #ffffff !important;
    border: 1px solid #34385a !important;
    border-radius: 14px !important;
    padding: 14px !important;
}

textarea:focus {
    border-color: #8b5cf6 !important;
    box-shadow: 0 0 10px #8b5cf633 !important;
}

/* Buttons */
button {
    border-radius: 12px !important;
    font-weight: 600 !important;
    transition: 0.2s ease !important;
}

/* Send Button */
button.primary {
    background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
    color: white !important;
    border: none !important;
}

button.primary:hover {
    filter: brightness(1.2);
    transform: translateY(-2px);
}

/* Clear Button */
button.secondary {
    background: #20243b !important;
    color: #c4b5fd !important;
    border: 1px solid #383c5c !important;
}

button.secondary:hover {
    background: #303454 !important;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-thumb {
    background: #555080;
    border-radius: 10px;
}

::-webkit-scrollbar-track {
    background: #101222;
}
"""