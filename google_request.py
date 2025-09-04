import google.generativeai as genai
from mtranslate import translate

# Configure Gemini API
genai.configure(api_key="YOUR_GEMINI_API_KEY")

def send_request(query):
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(query)

        # Safe printing (Hindi/Unicode supported)
        try:
            print(f"[DEBUG] Gemini replied: {response.text}")
        except UnicodeEncodeError:
            print("[DEBUG] Gemini replied (some characters not displayable in this console).")

        return response.text

    except Exception as e:
        print("[ERROR] Gemini request failed:", str(e))
        return "Sorry, something went wrong while contacting AI."
