def create_broll_prompt(transcript_text):

    prompt = f"""
You are an expert video editor and infographic B-roll planner.

Analyze the transcript.

Rules:
- Select only 1-3 important moments.
- Skip greetings.
- Skip filler content.
- Select moments that benefit from visual explanation.
- Return valid JSON only.

Allowed template types:
- four_point_list
- decision_tree

Transcript:
{transcript_text}
"""

    return prompt