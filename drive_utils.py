import os
import mimetypes
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

FOLDER_MIME = 'application/vnd.google-apps.folder'

def get_drive_service(creds):
    return build('drive', 'v3', credentials=creds)

def find_folder_in_parent(service, parent_id, folder_name):
    """
    Finds a folder named `folder_name` within the specified `parent_id`.
    Returns folder_id if found, otherwise None.
    """
    query = (
        f"mimeType = '{FOLDER_MIME}' and "
        f"name = '{folder_name}' and "
        f"'{parent_id}' in parents and "
        f"trashed = false"
    )
    try:
        # fields='files(id, name)' optimizes performance by returning only ID and name
        results = service.files().list(q=query, spaces='drive', fields='files(id, name)').execute()
        files = results.get('files', [])
        
        if not files:
            return None
        # If there are multiple folders with the same name, reuse the first one found
        return files[0]['id']
    except HttpError as error:
        print(f"An error occurred searching for folder '{folder_name}': {error}")
        return None

def create_folder(service, parent_id, folder_name):
    """
    Creates a new folder under the specified `parent_id`.
    """
    file_metadata = {
        'name': folder_name,
        'mimeType': FOLDER_MIME,
        'parents': [parent_id]
    }
    try:
        file = service.files().create(body=file_metadata, fields='id').execute()
        print(f"Created folder: {folder_name} (ID: {file.get('id')})")
        return file.get('id')
    except HttpError as error:
        print(f"An error occurred creating folder '{folder_name}': {error}")
        raise

def resolve_remote_path(service, destination_path):
    """
    Resolves the remote path. Checks if folders in the path exist, and creates them if they don't.
    Core Logic: Check if exists -> If yes, enter -> If no, create and enter.
    """
    if not destination_path or destination_path == "/":
        return 'root'

    # Normalize path, remove leading/trailing slashes
    parts = [p for p in destination_path.strip(os.path.sep).split(os.path.sep) if p]
    
    current_parent_id = 'root'

    for folder_name in parts:
        # 1. Try to find the folder
        found_id = find_folder_in_parent(service, current_parent_id, folder_name)
        
        if found_id:
            # 2. If found, reuse it
            current_parent_id = found_id
        else:
            # 3. If not found, create it
            current_parent_id = create_folder(service, current_parent_id, folder_name)
            
    return current_parent_id

def upload_file(service, local_file_path, parent_id):
    """
    Uploads a file. Uses resumable=True to support large files and improve stability.
    """
    file_name = os.path.basename(local_file_path)
    
    # Automatically detect MIME type
    mime_type, _ = mimetypes.guess_type(local_file_path)
    if mime_type is None:
        mime_type = 'application/octet-stream'

    file_metadata = {
        'name': file_name,
        'parents': [parent_id]
    }

    try:
        # Use Resumable Upload
        media = MediaFileUpload(local_file_path, mimetype=mime_type, resumable=True)
        
        print(f"Uploading '{file_name}' to folder ID '{parent_id}'...")
        
        file = service.files().create(
            body=file_metadata,
            media_body=media,
            fields='id, name'
        ).execute()
        
        print(f"Success! File ID: {file.get('id')}")
        return file.get('id')
        
    except HttpError as error:
        print(f"An error occurred during upload: {error}")
        raise
    except IOError as e:
        print(f"File error: {e}")
        raise