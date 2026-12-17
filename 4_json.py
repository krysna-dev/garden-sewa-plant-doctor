from typing import Literal
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from PIL import Image
from pydantic import BaseModel, Field

load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=60_000))

GardenSewaService = Literal[
    "Garden Maintenance",
    "Yearly Garden Maintenance",
    "Lawn Care",
    "Flower Maintenance",
    "Seasonal Services",
    "Landscape Design",
    "Hardscaping",
    "Irrigation Services",
    "Landscape Lighting",
    "Turfing Service",
    "Rooftop Gardening",
    "Artificial Gardening",
    "Soil Improvement",
    "Soil & Fertilizers",
    "Pest & Disease Control",
    "Planting & Transplanting",
    "Plant Propagation",
    "Tree Sales",
    "Tree Pruning & Removal",
    "Consultation Services",
    "Temporary Gardening",
]

class PlantDiagnosis(BaseModel):
    is_plant_clear: bool = Field(
        description="True if this clearly shows a plant, leaf, soil, or pest. False if blurry or not a plant."
    )
    issue: str = Field(
        description="Short plain-English name of the likely plant problem, or 'Unclear' if unsure."
    )
    confidence: Literal["high", "medium", "low"] = Field(
        description="How sure you are from the photo."
    )
    basic_tips: list[str] = Field(
        description="2 to 3 safe, simple home care tips suitable for Nepal."
    )
    caution_note: str = Field(
        description="A short warning telling the user to ask a Garden Sewa gardener if unsure."
    )
    recommended_service: GardenSewaService = Field(
        description="The single best matching service from the allowed 21 services."
    )

my_photo = Image.open("test_images/test3.jpg")
my_photo.thumbnail((1024, 1024))

prompt = """
You are helping Garden Sewa, a gardening service in Kathmandu, Nepal.
Look at this photo carefully:
- Diagnose what might be wrong in simple words.
- Give 2 to 3 safe, basic care tips (do not suggest strong chemicals).
- If the photo is blurry, dark, or NOT a plant, set is_plant_clear to false, confidence to 'low', and recommended_service to 'Consultation Services'.
- Pick the single best matching service from Garden Sewa's 21 services.
"""


models_to_try = [
    "gemini-3.5-flash-lite",
    "gemini-4-hydrogen",
    "gemini-3.8-flash",
]

response = None  

for model_name in models_to_try:
    try:
        print(f"Trying {model_name}...")
        response = client.models.generate_content(
            model=model_name,
            contents=[prompt, my_photo],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=PlantDiagnosis,
            ),
        )
        break
    except errors.APIError as e:
        print(f"{model_name} failed ({e.code}), trying next...")


if response is None:
    print("\nAll models are busy right now. Wait a minute and try again.")
else:    
    result = response.parsed
    print("\n--- Easy-to-use Python fields ---")
    print("Clear plant photo?:", result.is_plant_clear)
    print("Issue:", result.issue)
    print("Confidence:", result.confidence)
    print("Service:", result.recommended_service)
    print("Tips:", result.basic_tips)
    print("Caution:", result.caution_note)