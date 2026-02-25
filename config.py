# === Hotkey configuration ===
# Hotkey for analyzing images, diagrams etc. onscreen
HOTKEY_ANALYZE  = "ctrl+shift+a"

# Hotkey for describing the open windows on the screen, their layouts and content
HOTKEY_WINDOWS  = "ctrl+shift+z"

# Hotkey for exiting the program
HOTKEY_EXIT = "ctrl+shift+x"

# === Capture configuration ===
MAX_IMAGE_SIZE = (384, 384)
JPEG_QUALITY = 70

# === Logging configuration ===

# === Ollama configuration ===
CONTENT_ANALYSIS_PROMPT = "Describe the main content of the screen, including images, diagrams etc. in detail. Be as descriptive as possible and include all relevant information. If there are images, describe them in detail, including colors, shapes, text etc. If there are diagrams, describe them in detail, including the relationships between different elements. If there is text, describe it in detail, including the content and formatting. If there are windows, describe their content and layout in detail."

WINDOW_ANALYSIS_PROMPT = "Describe the open windows on the screen, their layouts and content in detail. Include relevant information for people with visual impairments, such as where buttons are located, what they look like, and what they do. Be as descriptive as possible and include all relevant information."

