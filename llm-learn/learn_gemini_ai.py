from dotenv import load_dotenv
from google import genai

# Loads GEMINI_API_KEY from your .env file
load_dotenv()

# Connects to Gemini automatically
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="what is the capital of france?"
    )

print(response.text)
