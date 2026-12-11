import json

from services.gemini_service import generate_broll_plan

with open("transcripts/transcript.json", "r") as f:
    transcript = json.load(f)

segments = transcript["segments"]

result = generate_broll_plan(segments)

result = result.replace("```json", "")
result = result.replace("```", "")

with open("broll_plans/broll_plan.json", "w") as f:
    f.write(result.strip())

print("B-roll plan saved successfully")