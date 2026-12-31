# Garden Sewa – AI Plant Doctor

A beginner-friendly Applied AI tool built for **Garden Sewa** (`gardensewa.com`) during my AI internship at **SRIYOG Consulting Pvt. Ltd.** (Kathmandu, Nepal).

Homeowners and clients can upload a photo of a sick plant, leaf, or pest to get:
- A plain-English look at what might be wrong
- A confidence level (`high`, `medium`, or `low`)
- 2–3 safe home care tips (no harsh chemical recommendations)
- A caution note reminding users to confirm with a real gardener
- A match to one of **Garden Sewa's 21 real services**

> **Note:** This tool gives a quick first check only. A trained Garden Sewa gardener confirms final diagnosis and treatment.

---

## Key Features

- **Mobile Photo Ready:** Automatically fixes sideways phone rotation (EXIF orientation) and resizes large photos up to `1024px` before uploading so it works smoothly on normal Nepal internet.
- **Strict JSON Output:** Uses `pydantic` (`response_schema`) so Gemini always returns clean, structured fields instead of loose paragraphs.
- **Locked to Real Services:** Uses Python `Literal` to restrict recommendations strictly to Garden Sewa's 21 official services—the AI cannot invent fake services.
- **Honest on Bad Photos:** If an image is blurry, dark, or not a plant, the app sets `is_plant_clear` to `False`, marks confidence as `low`, and points to `Consultation Services` instead of guessing.
- **Free-Tier Fallback:** Tries `gemini-3.5-flash-lite` first (fast, minimal thinking) and falls back to `gemini-4-hydrogen` and `gemini-3.8-flash` if a free server is busy (`503`/`504`).

---

## Tech Stack

- **Language:** Python 3.12+
- **AI Vision & Structured Output:** Google Gemini API (`google-genai` SDK)
- **Image Processing:** Pillow (`PIL`)
- **Data Validation:** Pydantic
- **Web Interface:** Streamlit
- **Environment Management:** `python-dotenv`

---

## Project Structure

```text
garden-sewa-plant-doctor/
├── app.py              # Streamlit web interface
├── doctor.py           # Image prep, Gemini Vision call, JSON schema & model fallback
├── test.py             # Quick terminal test script for single images
├── test_images/        # Sample sick, healthy, rooftop, and non-plant test photos
├── requirements.txt    # Python dependencies
├── .gitignore          # Keeps .env and venv/ off GitHub
└── .env                # Local API key (not included in repo)
```

---

## How to Run Locally

### 1. Clone the repository
```bash
git clone <your-github-repo-url>
cd garden-sewa-plant-doctor
```

### 2. Create and activate a virtual environment
**Windows (PowerShell):**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

**Mac / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your free Google AI Studio API key
Create a file named `.env` in the project root folder and add:
```env
GEMINI_API_KEY="your_google_ai_studio_api_key_here"
```
*(You can get a free key at [aistudio.google.com](https://aistudio.google.com) without a credit card.)*

### 5. Run the Streamlit app
```bash
streamlit run app.py
```

Or test a single image quickly in the terminal:
```bash
python test.py
```

---

## Example JSON Output

```json
{
  "is_plant_clear": true,
  "issue": "Black Spot Fungus",
  "confidence": "high",
  "basic_tips": [
    "Remove and discard severely affected leaves to stop the spread.",
    "Water at the base of the plant early in the day to keep leaves dry.",
    "Ensure good airflow around the plant with light pruning."
  ],
  "caution_note": "If the issue persists or spreads, please consult a Garden Sewa gardener for expert care.",
  "recommended_service": "Pest & Disease Control"
}
```

---

## Garden Sewa Services Supported (All 21)

`Garden Maintenance` · `Yearly Garden Maintenance` · `Lawn Care` · `Flower Maintenance` · `Seasonal Services` · `Landscape Design` · `Hardscaping` · `Irrigation Services` · `Landscape Lighting` · `Turfing Service` · `Rooftop Gardening` · `Artificial Gardening` · `Soil Improvement` · `Soil & Fertilizers` · `Pest & Disease Control` · `Planting & Transplanting` · `Plant Propagation` · `Tree Sales` · `Tree Pruning & Removal` · `Consultation Services` · `Temporary Gardening`

---

## Limitations & Next Steps

- **Free-Tier Limits:** Google AI Studio free-tier accounts have per-minute and daily caps and may occasionally return `429`/`503` errors under heavy traffic. For higher traffic or backup coverage, free-tier fallbacks (such as Groq or OpenRouter) or Paid Flash-Lite can be added later.
- **Part of Garden Sewa AI Studio:** This is **Month 1** of a 4-month Applied AI internship roadmap (followed by Makeover Studio, Planner & Gardener Matcher, and Voice/FastAPI integration).

---

**Author:** Krishna Bala Shrestha — AI Intern, SRIYOG Consulting Pvt. Ltd. (Kathmandu, Nepal)
