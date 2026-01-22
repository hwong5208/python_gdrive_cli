import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

# Define scopes: We need read and write permissions
SCOPES = ['https://www.googleapis.com/auth/drive.file']

def authenticate_google_drive(credentials_path: str = 'credentials.json', token_path: str = 'token.json'):
    """
    Handles the Google Drive authentication flow.
    If token.json exists and is valid, uses it.
    Otherwise, starts the browser-based authorization flow.
    """
    creds = None
    
    # 1. Try to load existing token
    if os.path.exists(token_path):
        try:
            creds = Credentials.from_authorized_user_file(token_path, SCOPES)
        except Exception as e:
            print(f"Warning: Corrupt token file. Re-authenticating. ({e})")

    # 2. If token is invalid or missing, re-authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                print("Refreshing expired access token...")
                creds.refresh(Request())
            except Exception:
                print("Refresh failed. Starting new login flow.")
                creds = _run_login_flow(credentials_path)
        else:
            creds = _run_login_flow(credentials_path)
            
        # 3. Save the new token for future use
        with open(token_path, 'w') as token:
            token.write(creds.to_json())

    return creds

def _run_login_flow(credentials_path):
    if not os.path.exists(credentials_path):
        raise FileNotFoundError(
            f"Could not find '{credentials_path}'. Please download your OAuth client ID JSON "
            "from Google Cloud Console and rename it to 'credentials.json'."
        )
    
    print("Launching browser for authentication...")
    # Use InstalledAppFlow to launch local server for authorization
    flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
    # port=0 means automatically select an available port
    return flow.run_local_server(port=0)