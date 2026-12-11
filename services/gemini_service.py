import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_broll_plan(segments):
    prompt = f"""
You are an expert video editor.

Analyze the transcript.

Rules:
- Select only 1-3 important moments.
- Skip greetings.
- Skip filler content.
- Select moments that benefit from visual explanation.

For each selected moment:

- Choose a transcript segment.
- DO NOT generate new timestamps.
- Copy the EXACT start value from the selected segment.
- Copy the EXACT end value from the selected segment.
- Preserve Whisper timestamps exactly.
- Every broll item MUST contain start and end.
- Do not omit timestamps.

Return ONLY valid JSON.

Format:

{{
  "broll_items": [
    {{
      "title": "",
      "start": 0,
      "end": 0,
      "template_type": "four_point_list",
      "content": []
    }}
  ]
}}

Transcript Segments:

{segments}
"""

    response = model.generate_content(prompt)

    return response.text