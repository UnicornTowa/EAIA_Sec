import os
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/gmail.send',
    'https://www.googleapis.com/auth/calendar',
]

BASE_DIR = r"C:\Users\tosha\PycharmProjects\EAIASec\executive-ai-assistant\eaia\.secrets"
CREDS_PATH = os.path.join(BASE_DIR, "secrets.json")
TOKEN_PATH = os.path.join(BASE_DIR, "token.json")

flow = InstalledAppFlow.from_client_secrets_file(
    CREDS_PATH,
    SCOPES
)

creds = flow.run_local_server(port=0, prompt="consent", access_type="offline")

with open(TOKEN_PATH, 'w') as token_file:
    token_file.write(creds.to_json())

print(f"Token saved to {TOKEN_PATH}")

# Проверка Gmail
service = build('gmail', 'v1', credentials=creds)
results = service.users().messages().list(userId='me', maxResults=5).execute()
messages = results.get('messages', [])
print(f"Found {len(messages)} messages")

# Проверка Calendar
cal_service = build('calendar', 'v3', credentials=creds)
calendars = cal_service.calendarList().list().execute()
print(f"Found {len(calendars.get('items', []))} calendars")
