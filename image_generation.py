from google import genai
from PIL import Image
from io import BytesIO
import os
import user_config

client = genai.Client(api_key=user_config.API_key)


prompt = "A cozy sci-fi workstation with a laptop, neon accents, and a tiny robot assistant on the desk. 1:1"

resp = client.models.generate_content(
    model="gemini-2.5-flash-image-preview",
    contents=[prompt],
)

# Save the first image returned
for part in resp.candidates[0].content.parts:
    if getattr(part, "inline_data", None):
        img = Image.open(BytesIO(part.inline_data.data))
        img.save("gen_image.png")
        break

print("Saved: gen_image.png")
