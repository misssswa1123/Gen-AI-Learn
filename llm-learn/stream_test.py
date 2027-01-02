from dotenv import load_dotenv
from google import genai


load_dotenv()

client = genai.Client()

stream = client.interactions.create(
    model="gemini-3.8-flash",
    input="what is the capital of ML in 10 paragraphs?",
    stream=True,
)
for event in stream:
    if event.event_type=="step.delta" and event.delta.type=="text":
        print(event.delta.text, end="", flush=True)

print()
