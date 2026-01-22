# Google Drive Upload CLI

A standalone Python CLI application to upload local files to an arbitrary path on Google Drive. It handles Google Drive authentication, verifies path existence, creates missing folders, and supports resumable uploads.

## Features
- **Path Resolution**: Automatically creates sub-directories on Google Drive if they don't exist.
- **Deduplication**: Reuses existing folders to avoid duplicates.
- **Resumable Uploads**: Uses `MediaFileUpload` with `resumable=True` for better stability on large files.
- **Secure**: Uses OAuth 2.0 via `credentials.json` (Client ID) and `token.json` (Access/Refresh Token).

## Prerequisites
- Python 3.7+
- A Google Cloud Project with the **Google Drive API** enabled.
- An **OAuth 2.0 Client ID** (JSON file) downloaded from the Google Cloud Console.

## Installation

1. Clone or extract the project archive.
2. (Optional but Recommended) Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   # .\venv\Scripts\activate  # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration & Authentication

The application requires two files for authentication:
1. `credentials.json`: Your Google OAuth 2.0 Client ID file.
2. `token.json`: Generated after the first successful login.

### Method 1: Local Machine (Browser Available)
If you are running this on a machine with a web browser:
1. Place your `credentials.json` in the project root.
2. Run the script once (or just the auth module). A browser window will open.
3. Grant permissions. `token.json` will be automatically generated.

### Method 2: Headless Server (Ubuntu Server / No Browser)
**CRITICAL FOR PRISTINE VM ENVIRONMENTS**: The Google OAuth flow requires a browser redirect. Since the Ubuntu Server is headless, you cannot authenticate directly on it.

**Steps to run on Ubuntu Server:**
1. **On your local machine** (Mac/Windows/Linux Desktop):
   - Install the requirements.
   - Place `credentials.json` in the folder.
   - Run the script once to generate `token.json`.
2. **Transfer files to the Server**:
   - Copy `google_drive_upload.py`, `auth.py`, `drive_utils.py`, `requirements.txt`.
   - Copy the **generated `token.json`**.
   - Copy `credentials.json` (optional, but good for reference).
3. **Run on Server**:
   - The script will detect `token.json` and skip the browser launch.

## Usage

### Basic Upload
Upload `my_document.pdf` to the root of Google Drive:
```bash
python3 google_drive_upload.py --source-file my_document.pdf
```

### Upload to Specific Path
Upload `backup.zip` to a folder named `ServerBackups/2023/January`:
```bash
python3 google_drive_upload.py --source-file backup.zip --destination-path "ServerBackups/2023/January"
```

## Troubleshooting

- **"Could not find credentials.json"**: Ensure you downloaded the OAuth Client ID JSON from Google Cloud Console and renamed it to `credentials.json`.
- **Authentication fails on server**: Ensure you generated `token.json` locally and uploaded it to the server.
- **Token expired**: The application validates the token. If it's expired and has a refresh token, it will auto-refresh. If that fails, delete `token.json` and re-authenticate locally.




---------------------------------------------------------

vagrant@ubuntu-jammy:/vagrant$ python3 google_drive_upload.py --source-file test.txt --destination-path "Headless/Test"
/usr/local/lib/python3.10/dist-packages/google/api_core/_python_version_support.py:275: FutureWarning: You are using a Python version (3.10.12) which Google will stop supporting in new r
releases of google.api_core once it reaches its end of life (2026-10-04). Please upgrade to the latest Python version, or at least Python 3.11, to continue receiving updates for google.papi_core past that date.
  warnings.warn(message, FutureWarning)
Authentication required. Using console-based flow for headless environments.

================================================================================
1. Visit this URL in your browser to authorize the application:

https://accounts.google.com/o/oauth2/auth?response_type=code&client_id=451806558791-l95ic6cc8pg0k99ndvvcf0vninh793ho.apps.googleusercontent.com&redirect_uri=urn%3Aietf%3Awg%3Aoauth%3A2.00%3Aoob&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fdrive.file&state=VbESiIG2A4GrgFwCb6jxHbN7yB3zPb&prompt=consent&access_type=offline

2. After authorizing, copy the verification code provided by Google.
3. Paste the code below.
================================================================================

Enter the authorization code: 4/1ASc3gC0lcZxipr4pqYg0oVXb604BqjWSh1P8SAfDh6mMm1Y-G7ZL9yE1lhM
Resolving remote path: 'Headless/Test'...
Created folder: Headless (ID: 1JuYh2xaRkfXmrth2T2jIuVMSPNM8y2S9)
Created folder: Test (ID: 1LijX4aXupnpg6kUCIgFThUzBahbpQxno)
Uploading 'test.txt' to folder ID '1LijX4aXupnpg6kUCIgFThUzBahbpQxno'...
Success! File ID: 1UOzL98l-3P9ZM8zsmiWt3XhtykxuZwXR
vagrant@ubuntu-jammy:/vagrant$ 