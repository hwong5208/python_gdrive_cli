import argparse
import os
import sys

# Import our modules
from auth import authenticate_google_drive
from drive_utils import get_drive_service, resolve_remote_path, upload_file

def main():
    """
    Main entry point for the Google Drive Upload CLI.
    Parses arguments, handles authentication, resolves paths, and uploads the file.
    """
    parser = argparse.ArgumentParser(
        description="Upload a local file to an arbitrary path on Google Drive."
    )
    
    # Required argument: Source file
    parser.add_argument(
        '--source-file', 
        required=True, 
        help="Path to the local file to upload."
    )
    
    # Optional argument: Destination path
    parser.add_argument(
        '--destination-path', 
        required=False, 
        default="", 
        help="Destination directory path on Google Drive (e.g., 'Backups/2023'). Defaults to root."
    )

    args = parser.parse_args()

    # 1. Basic Validation
    if not os.path.isfile(args.source_file):
        print(f"Error: The file '{args.source_file}' does not exist.")
        sys.exit(1)

    try:
        # 2. Authentication
        # Note: Assumes credentials.json is in the current directory or specified path
        creds = authenticate_google_drive()
        service = get_drive_service(creds)

        # 3. Resolve Remote Path (Find or Create folders)
        print(f"Resolving remote path: '{args.destination_path}'...")
        target_folder_id = resolve_remote_path(service, args.destination_path)

        # 4. Upload File
        upload_file(service, args.source_file, target_folder_id)

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nCritical Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()