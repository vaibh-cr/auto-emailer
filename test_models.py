import os
from google import genai
import pyautogui

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise SystemExit("Set the GEMINI_API_KEY environment variable before running this script.")

client = genai.Client(api_key=api_key)

def test_model(model_name):
    print(f"Testing {model_name}...")
    try:
        response = client.models.generate_content(
            model=model_name,
            contents="Say hi"
        )
        print(f"  [+] Text test passed!")
    except Exception as e:
        print(f"  [-] Text test failed: {e}")
        return

    try:
        img = pyautogui.screenshot()
        response = client.models.generate_content(
            model=model_name,
            contents=["What is in this image?", img]
        )
        print(f"  [+] Image test passed!")
        return True
    except Exception as e:
        print(f"  [-] Image test failed: {e}")
        return False

models_to_test = [
    'gemini-flash-latest',
    'gemini-1.5-flash-latest'
]

for m in models_to_test:
    if test_model(m):
        print(f"==> WINNER: {m}")
        break
