# AI Plant Doctor

A Python and Streamlit web app that checks plant, leaf, or pest photos using AI vision and returns structured care tips along with a matching service category.

## Features

- Browser-based photo upload for leaves, plants, and pests
- Automatic mobile photo rotation fix (EXIF) and image resizing before processing
- Structured JSON output (`issue`, `confidence`, `basic_tips`, `caution_note`, `recommended_service`)
- Built-in guardrail that flags blurry or non-plant photos instead of guessing
- Automatic fallback across free-tier Gemini models when a server is busy

## Tech Stack

- Python 3.12+
- Google Gemini API (`google-genai`)
- Streamlit
- Pydantic
- Pillow (`PIL`)
- `python-dotenv`

## Project Files

```text
├── app.py              # Streamlit web interface
├── doctor.py           # Image prep, Gemini vision call, schema & model fallback
├── test.py             # Terminal script for quick single-image checks
├── requirements.txt    # Project dependencies
└── .gitignore          # Excludes .env, venv/, and local cache files
```

## Configuration

- Expects `GEMINI_API_KEY` set in a local `.env` file (excluded from Git via `.gitignore`).

> **Note:** Provides a preliminary check only and does not replace advice from a trained gardener.
