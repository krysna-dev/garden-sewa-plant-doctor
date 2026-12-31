from typing import Literal
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from PIL import ImageOps
from pydantic import BaseModel, Field

load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=90_000))

GardenSewaService = Literal[
    "Garden Maintenance", "Yearly Garden Maintenance", "Lawn Care",
    "Flower Maintenance", "Seasonal Services", "Landscape Design",
    "Hardscaping", "Irrigation Services", "Landscape Lighting",
    "Turfing Service", "Rooftop Gardening", "Artificial Gardening",
    "Soil Improvement", "Soil & Fertilizers", "Pest & Disease Control",
    "Planting & Transplanting", "Plant Propagation", "Tree Sales",
    "Tree Pruning & Removal", "Consultation Services", "Temporary Gardening",
]

class PlantDiagnosis(BaseModel):
    is_plant_clear: bool = Field(description="True if clearly a plant or pest. False if blurry or not a plant.")
    issue: str = Field(description="Short name of the plant problem, or 'Unclear' if unsure.")
    confidence: Literal["high", "medium", "low"] = Field(description="How sure you are.")
    basic_tips: list[str] = Field(description="2 to 3 simple, safe care tips.")
    caution_note: str = Field(description="Short reminder to ask a Garden Sewa gardener if unsure.")
    recommended_service: GardenSewaService = Field(description="Best service from the 21 services.")

prompt = """
You are helping Garden Sewa, a gardening service in Nepal.
Look at this photo:
- Say what might be wrong in simple words.
- Give 2 to 3 safe care tips.
- If blurry, dark, or NOT a plant, set is_plant_clear to false, confidence to 'low', and recommended_service to 'Consultation Services'.
- Pick the best matching service from Garden Sewa's 21 services.
"""

def check_plant(photo):
    photo = ImageOps.exif_transpose(photo)
    photo.thumbnail((1024, 1024))

    models_to_try = ["gemini-3.5-flash-lite", "gemini-4-hydrogen", "gemini-3.8-flash"]

    for model_name in models_to_try:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=[prompt, photo],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=PlantDiagnosis,
                ),
            )
            return response.parsed
        except errors.APIError:
            continue

    return None