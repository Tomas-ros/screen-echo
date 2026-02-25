# === Content analysis ===

def content_analysis(img):
    '''
    Analyzes the screen, including images, diagrams etc. and describes them in text.
    '''
    import ollama
    from config import CONTENT_ANALYSIS_PROMPT

    response = ollama.chat(
    model="moondream",
    messages=[
        {
            "role": "user",
            "content": CONTENT_ANALYSIS_PROMPT,
            "images": [img],
        }
    ],
    )
    return response["message"]["content"]

# === Windows analysis ===

def windows_analysis(img):
    '''
    Describes the open windows on the screen, their layouts and content.
    '''
    import ollama
    from config import WINDOW_ANALYSIS_PROMPT

    response = ollama.chat(
    model="moondream",
    messages=[
        {
            "role": "user",
            "content": WINDOW_ANALYSIS_PROMPT,
            "images": [img],
        }
    ],
    )
    return response["message"]["content"]

