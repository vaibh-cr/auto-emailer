import os
import requests

key = os.environ.get("GEMINI_API_KEY")
if not key:
    raise SystemExit("Set the GEMINI_API_KEY environment variable before running this script.")

def test_rest():
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent?key={key}"
    payload = {
        "contents": [{"parts": [{"text": "Say hi"}]}]
    }
    headers = {'Content-Type': 'application/json'}
    
    print("Testing via query param...")
    resp = requests.post(url, json=payload, headers=headers)
    print("Status:", resp.status_code)
    print("Response:", resp.text[:200])

    url2 = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"
    headers2 = {
        'Content-Type': 'application/json',
        'x-goog-api-key': key
    }
    print("\nTesting via x-goog-api-key header...")
    resp2 = requests.post(url2, json=payload, headers=headers2)
    print("Status:", resp2.status_code)
    print("Response:", resp2.text[:200])

    headers3 = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {key}'
    }
    print("\nTesting via Bearer header...")
    resp3 = requests.post(url2, json=payload, headers=headers3)
    print("Status:", resp3.status_code)
    print("Response:", resp3.text[:200])

test_rest()
