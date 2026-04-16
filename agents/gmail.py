import os.path
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

class GmailConnector:
    def __init__(self):
        self.creds = self._authenticate()
        self.service = build('gmail', 'v1', credentials=self.creds)

    def _authenticate(self):
        creds = None
        # The file token.json stores the user's access and refresh tokens.
        if os.path.exists('token.json'):
            creds = Credentials.from_authorized_user_file('token.json', SCOPES)
        
        # If there are no (valid) credentials available, let the user log in.
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
                creds = flow.run_local_server(port=0)
            # Save the credentials for the next run
            with open('token.json', 'w') as token:
                token.write(creds.to_json())
        return creds

    def fetch_latest_newsletters(self, query="from:dan@tldrnewsletter.com", max_results=1):
        """Fetches the text content of the latest emails based on a query."""
        results = self.service.users().messages().list(userId='me', q=query, maxResults=max_results).execute()
        messages = results.get('messages', [])
        
        extracted_data = []
        for msg in messages:
            txt = self.service.users().messages().get(userId='me', id=msg['id']).execute()
            
            # Extracting snippet and body
            try:
                payload = txt['payload']
                parts = payload.get('parts', [])
                body = ""
                
                # Basic parsing logic for the email body
                if not parts: # Single part email
                    data = payload['body']['data']
                else:
                    data = parts[0]['body']['data']
                
                body = base64.urlsafe_b64decode(data).decode('utf-8')
                extracted_data.append({
                    "id": msg['id'],
                    "snippet": txt['snippet'],
                    "content": body
                })
            except Exception as e:
                print(f"Error parsing message {msg['id']}: {e}")
                
        return extracted_data