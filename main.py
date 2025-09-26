import boto3
import math
from botocore.exceptions import NoCredentialsError, ClientError
from pypdf import PdfReader

session = boto3.Session(
    region_name="eu-central-1",
)

polly = session.client("polly")

reader = PdfReader('./document.pdf')
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

def synthesize_to_mp3(text, filename):
    CHUNK_SIZE = 2500
    chunks = [text[i:i+CHUNK_SIZE] for i in range(0, len(text), CHUNK_SIZE)]

    with open(filename, "wb") as out:
        for i, chunk in enumerate(chunks):
            resp = polly.synthesize_speech(
                Text=chunk,
                OutputFormat="mp3",
                VoiceId="Joanna"
            )
            out.write(resp["AudioStream"].read())

synthesize_to_mp3(text, "output.mp3")
print("Saved to output.mp3")