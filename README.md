# Screen-Aware Auto-Emailer

A lightweight Python desktop automation utility that reads the email or message currently visible on your screen, generates a context-aware reply using the Google Gemini REST API, and types it directly into your active compose box.

## How It Works

1. Press **`F9`** while the email context is visible and your cursor is inside the reply box.
2. The script captures a screenshot with `pyautogui`, encodes it as JPEG/Base64, and sends it to `gemini-flash-latest:generateContent` via the REST API (`x-goog-api-key` header).
3. The prompt requests a professional, plain-text response (over 50 words, no markdown formatting).
4. The generated reply is typed directly at the current cursor position using `keyboard.write()`.
5. Press **`Esc`** to exit the listener.

## Setup

### Requirements
- Python 3.9+
- Windows (batch launchers are provided; the Python script itself uses `pyautogui` and `keyboard`)
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

### Installation

```bash
git clone https://github.com/vaibh-cr/auto-emailer.git
cd auto-emailer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### API Key Configuration

The script checks for a Gemini API key in this order:

1. `GEMINI_API_KEY` environment variable *(recommended)*:
   ```powershell
   $env:GEMINI_API_KEY = "your-api-key"
   ```
2. A local `api_key.txt` file in the project folder *(gitignored)*.
3. An interactive prompt on startup (saves the key to `api_key.txt`).

## Usage

Run directly:

```bash
python auto_emailer.py
```

Or use the included Windows launcher scripts:
- `run_auto_emailer.bat` — activates `venv` and starts the script.
- `shareable_setup.bat` — installs dependencies and starts the script.

## Repository Structure

| File | Description |
| --- | --- |
| `auto_emailer.py` | Main hotkey listener, screenshot encoder, Gemini REST client, and auto-typer |
| `requirements.txt` | Runtime Python dependencies |
| `run_auto_emailer.bat` | Activates local `venv` and runs the utility |
| `shareable_setup.bat` | Installs requirements and runs the utility |
| `test_auth.py` | Optional script to test REST authentication headers (`GEMINI_API_KEY`) |
| `test_models.py` | Optional script to test text/image models via `google-genai` (install separately) |

## Notes

- **Privacy:** Pressing `F9` sends a full-screen screenshot to the Gemini API. Avoid triggering it while sensitive information (passwords, banking tabs, etc.) is visible on screen.
- **Global exit key:** `Esc` is registered globally and will stop the script even if another window is focused.
- **Secrets:** `api_key.txt` and `.env` are excluded via `.gitignore`. Never commit API keys.
