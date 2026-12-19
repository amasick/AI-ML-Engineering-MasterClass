import os

from dotenv import load_dotenv
from google import genai


try:
    load_dotenv()
except Exception as e:
    print(f"Error loading .env file: {e}")


from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input="Explain how AI works in a few words"
)
print(interaction.output_text)