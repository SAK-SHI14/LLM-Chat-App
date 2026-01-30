from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials
from datetime import datetime
import os

# ---- Config ----
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SPREADSHEET_ID = "1thlHRGVDfTdhZZNL8aFRAbhpbH_7KnY7VQSC71egOJU"  # your sheet ID
SHEET_RANGE = "Sheet1!A:D"  # timestamp, session_id, user_message, bot_reply

# ---- Load credentials ----
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CREDS_PATH = os.path.join(BASE_DIR, "credentials", "service_account.json")

credentials = Credentials.from_service_account_file(
    CREDS_PATH, scopes=SCOPES
)

service = build("sheets", "v4", credentials=credentials)
sheet = service.spreadsheets()

# ---- Logger function ----
def log_chat(session_id: str, user_message: str, bot_reply: str):
    values = [[
        datetime.utcnow().isoformat(),
        session_id,
        user_message,
        bot_reply
    ]]

    body = {"values": values}

    sheet.values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=SHEET_RANGE,
        valueInputOption="RAW",
        body=body
    ).execute()        