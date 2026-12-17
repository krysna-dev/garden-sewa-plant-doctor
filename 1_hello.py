from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=60_000))  # 60 seconds max

models_to_try = [
    "gemini-3.5-flash-lite",
    "gemini-4-hydrogen",
    "gemini-3.8-flash",
]

for model_name in models_to_try:
    try:
        print(f"Asking {model_name}...")
        response = client.models.generate_content(
            model=model_name,
            contents="Give me 2 quick tips for growing tomatoes on a rooftop in Kathmandu.",
        )
        print("\nReply received!\n")
        print(response.text)
        break
    except errors.APIError as e:
        print(f"{model_name} failed ({e.code}), trying next...")