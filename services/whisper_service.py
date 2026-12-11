import whisper
import json

model = whisper.load_model("base")

def transcribe_video(video_path):

    result = model.transcribe(video_path)

    print("Transcript generated")

    with open("./transcripts/transcript.json", "w") as f:
        json.dump(result, f, indent=4)

    print("Transcript saved successfully")

    return result