# Google Drive Upload CLI

A standalone Python CLI application to upload local files to an arbitrary path on Google Drive. It handles Google Drive authentication, verifies path existence, creates missing folders, and supports resumable uploads.

## Architecture

This application acts as a bridge between your local file system and the Google Drive API, handling the complexity of OAuth 2.0 and path resolution.

### Application Logic

1.  **Authentication**: Securely loads user credentials and maintains a persistent session via `token.json`.
2.  **Path Resolution**: Intelligently parses the destination path (`A/B/C`). It checks each folder level, reusing existing folders and creating new ones only when necessary (deduplication).
3.  **Resumable Upload**: Uses the robust `MediaFileUpload` protocol to handle large files and unstable connections.

### Architecture Diagram

```mermaid
graph TD
    User([User]) -->|1. Run Command| CLI[google_drive_upload.py]
    
    subgraph "Local Environment"
        CLI -->|2. Check Auth| Auth[auth.py]
        Auth -->|Read| Creds[credentials.json]
        Auth -->|Read/Write| Token[token.json]
        CLI -->|3. Read File| LocalFile[Source File]
    end

    subgraph "Google Cloud"
        CLI -->|4. API Calls| DriveAPI[Google Drive API]
        DriveAPI -->|5. Deduplicate| Folder[Remote Folder]
        DriveAPI -->|6. Upload| File[Remote File]
    end
```

## Directory Structure

```
.
├── google_drive_upload.py   # Main Entry Point
├── auth.py                  # Authentication Handling
├── drive_utils.py           # Drive API Logic (Folder creation, Uploads)
├── credentials.json         # OAuth Client ID (User provided)
├── token.json               # Active Session (Auto-generated)
├── Vagrantfile              # Headless testing environment
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## Prerequisites

-   Python 3.7+
-   A Google Cloud Project with the **Google Drive API** enabled.
-   An **OAuth 2.0 Client ID** (JSON file) downloaded from the Google Cloud Console.

## Setup & installation

### 1. Project Setup
Clone or extract the project archive, then install dependencies:

```bash
# Optional: Create virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# .\venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

### 2. Setting up Credentials
Before using the tool, you must set up a project in Google Cloud to get your `credentials.json`.

1.  **Create a Project**: Go to [Google Cloud Console](https://console.cloud.google.com/) and create a new project.
2.  **Enable API**: Search for **"Google Drive API"** in the Library and enable it.
3.  **Configure OAuth**:
    *   Go to **OAuth consent screen**, select **External**, and add your email as a **Test User**.
4.  **Create Keys**:
    *   Go to **Credentials > Create Credentials > OAuth client ID**.
    *   Select **Application type: Desktop app**.
    *   Download the JSON, rename it to `credentials.json`, and place it in the project root.

## Usage

### Basic Upload
First, create a dummy file:
```bash
echo "Hello World" > test.txt
```

Upload `test.txt` to the root of Google Drive:
```bash
python3 google_drive_upload.py --source-file test.txt
```

### Upload to Specific Path
Upload `test.txt` to a specific folder. The CLI will automatically create folders `Headless` and `Test` if they don't exist.
```bash
python3 google_drive_upload.py --source-file test.txt --destination-path "Headless/Test"
```

## Headless / Server Environment

**CRITICAL**: You cannot launch a browser on a headless server (like Ubuntu Server).

1.  **Run Locally First**: Run the script once on your local machine (Windows/Mac) with `credentials.json`.
2.  **Generate Token**: This will open a browser and generate `token.json` after login.
3.  **Deploy**: Copy `token.json` along with the code to your specific server. The script will use this token to run without a browser.

## Validation & Testing

### Vagrant (Pristine Environment)
This repository includes a `Vagrantfile` to test the application in a pristine Ubuntu 22.04 environment.

1.  **Start VM**:
    ```bash
    vagrant up
    ```
    *Note: This will provision the VM and install Python dependencies.*

2.  **SSH into VM**:
    ```bash
    vagrant ssh
    ```

3.  **Test Upload**:
    ```bash
    # Ensure token.json is present in /vagrant (synced folder)
    cd /vagrant
    
    # Create the test file
    echo "Hello Headless World" > test.txt
    
    python3 google_drive_upload.py --source-file test.txt --destination-path "Headless/Test"
    ```
