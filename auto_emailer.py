import pyautogui
import keyboard
import time
import os
import requests
import base64
import io

# --- Configuration ---
HOTKEY = 'f9'
CONFIG_FILE = 'api_key.txt'

def get_api_key():
    # Check environment variable first
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key:
        return api_key.strip('"\'')
        
    # Check config file
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            api_key = f.read().strip()
            if api_key:
                return api_key

    # Prompt user if neither is found
    print("\n[!] No API key found.")
    print("To use this auto-emailer, you need a Google Gemini API key.")
    print("If you don't have one, get a FREE key here: https://aistudio.google.com/app/apikey")
    api_key = input("\nPlease paste your API Key here and press Enter: ").strip('"\' ')
    
    if api_key:
        with open(CONFIG_FILE, 'w') as f:
            f.write(api_key)
        print(f"\n[+] API key saved to {CONFIG_FILE}!")
        return api_key
    
    return None

def generate_email_from_screen():
    print(f"\nHotkey '{HOTKEY}' pressed! Capturing screen...")
    
    api_key = get_api_key()
    if not api_key:
        print("ERROR: No API key available.")
        return
        
    # Take screenshot
    screenshot = pyautogui.screenshot()
    print("Screen captured. Analyzing with Gemini via REST API...")
    
    try:
        prompt = (
            "You are an AI assistant helping me write emails. "
            "Look at this screenshot of my screen. Find the email draft, prompt, or message I need to respond to. "
            "Write a complete email response based on the context you see. "
            "REQUIREMENT: The email MUST be more than 50 words long. Keep it professional. "
            "Output ONLY the text of the email you generate, without any markdown formatting or extra commentary, so I can type it directly into the text box."
        )
        
        # Convert PIL Image to base64
        buffered = io.BytesIO()
        screenshot.convert("RGB").save(buffered, format="JPEG")
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
        
        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"
        
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt},
                        {
                            "inlineData": {
                                "mimeType": "image/jpeg",
                                "data": img_str
                            }
                        }
                    ]
                }
            ]
        }
        
        headers = {
            'Content-Type': 'application/json',
            'x-goog-api-key': api_key,
        }
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        
        if response.status_code != 200:
            print(f"API Error {response.status_code}: {response.text}")
            if response.status_code == 401:
                print("\n[!] This usually means your API key is invalid or typed incorrectly.")
                print("    Try deleting 'api_key.txt' in this folder and restarting the script to enter a new one.")
            return
            
        data = response.json()
        email_text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
        
        if not email_text:
            print("Failed to generate email text.")
            return

        print(f"\n--- Generated Email (Length: {len(email_text.split())} words) ---\n")
        print(email_text)
        print("\n----------------------------------------------------------\n")
        print("Typing the email...")
        
        # Type it instantly using the keyboard module
        keyboard.write(email_text)
        print("Finished typing. Ready for the next one!")

    except Exception as e:
        print(f"Error during AI generation or typing: {e}")

def main():
    print("=======================================")
    print("      Screen-Aware Auto-Emailer        ")
    print("=======================================")
    
    # Initialize / Prompt for API key right away
    api_key = get_api_key()
    if not api_key:
        print("Cannot start without an API key. Exiting in 5 seconds...")
        time.sleep(5)
        return

    print("\nInstructions:")
    print("  1. Click into your email compose box or reply box.")
    print("  2. Make sure the context/prompt is visible on your screen.")
    print(f"  3. Press '{HOTKEY}' to generate and type the email.")
    print("  4. Press 'Esc' to exit this script.\n")
    print("Running... (Press 'Esc' to quit)")
    
    # Register hotkey
    keyboard.add_hotkey(HOTKEY, generate_email_from_screen)
    
    # Keep the script running until esc is pressed
    keyboard.wait('esc')
    print("Exiting Auto-Emailer.")

if __name__ == "__main__":
    main()
