import os
import shutil

# 1. Path to Downloads folder (Windows)
DOWNLOADS_PATH = os.path.join(os.path.expanduser("~"), "Downloads")

# 2. File type mapping
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar", ".7z"]
}

def create_folder(folder_name):
    folder_path = os.path.join(DOWNLOADS_PATH, folder_name)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
    return folder_path

def organize_downloads():
    for file_name in os.listdir(DOWNLOADS_PATH):
        file_path = os.path.join(DOWNLOADS_PATH, file_name)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        file_ext = os.path.splitext(file_name)[1].lower()

        for folder, extensions in FILE_TYPES.items():
            if file_ext in extensions:
                target_folder = create_folder(folder)
                shutil.move(file_path, os.path.join(target_folder, file_name))
                break

if __name__ == "__main__":
    organize_downloads()
    print("Downloads folder organized successfully.")