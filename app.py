from fastapi import FastAPI, UploadFile, File, HTTPException
from google import genai
from google.genai import types
import os

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

app = FastAPI(
    title="AI Meeting Analyzer API",
    description="Analyze meeting screenshots using Gemini 2.5 Flash",
    version="1.0"
)


@app.get("/")
def home():
    return {"message": "AI Meeting Analyzer API Running"}


@app.post("/analyze")
async def analyze_meeting(image: UploadFile = File(...)):
    try:

        image_bytes = await image.read()

        prompt = """
You are an AI Meeting Analyzer.

Analyze the uploaded meeting screenshot and provide:

1. Meeting Summary
2. Participants
3. Key Discussion Points
4. Action Items
5. Overall Meeting Status

Respond in simple English.
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                prompt,
                types.Part.from_bytes(
                    data=image_bytes,
                    mime_type=image.content_type
                )
            ]
        )

        return {
            "analysis": response.text
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )