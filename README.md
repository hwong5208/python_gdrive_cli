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
