from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image

load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=60_000))

my_photo = Image.open("test_images/test2.jpg")
print("Before: ", my_photo.size)
my_photo.thumbnail((1024,1024))
print("After: ", my_photo.size)

prompt = """
You are helping Garden Sewa, a gardening service in Nepal.
Look at this plant photo:
1. What looks wrong (or does it look healthy)?
2. Give 2 simple, safe care tips a homeowner can try.
3. If the photo is blurry or hard to tell, say you are not sure instead of guessing.
"""

print("Sending photo to Gemini...")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=[prompt, my_photo],
)

print("\nReply received!\n")
print(response.text)