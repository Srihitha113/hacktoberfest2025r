import os
import shutil

folders = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Docs": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3", ".wav"]
}

path = input("Enter directory to clean: ")

for file in os.listdir(path):
    name, ext = os.path.splitext(file)
    for folder, exts in folders.items():
        if ext.lower() in exts:
            folder_path = os.path.join(path, folder)
            os.makedirs(folder_path, exist_ok=True)
            shutil.move(os.path.join(path, file), os.path.join(folder_path, file))
            print(f"Moved {file} to {folder}")
print("✨ Cleanup complete!")
