import os
import shutil

folder = input("Enter the folder path to organize: ")


file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".txt", ".pdf", ".docx", ".xlsx"],
    "Videos": [".mp4", ".mov", ".avi"],
    "Music": [".mp3", ".wav"],
}


os.makedirs(os.path.join(folder, "Others"), exist_ok=True)


for filename in os.listdir(folder):
    filepath = os.path.join(folder, filename)

   
    if os.path.isdir(filepath):
        continue

    moved = False
    for category, extensions in file_types.items():
        if filename.lower().endswith(tuple(extensions)):
            os.makedirs(os.path.join(folder, category), exist_ok=True)
            shutil.move(filepath, os.path.join(folder, category, filename))
            moved = True
            break

    if not moved:
        shutil.move(filepath, os.path.join(folder, "Others", filename))

print("Files organized successfully!")
