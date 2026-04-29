print("First Assignment")

# Here is a python program that automates any tasks.

import os
import shutil

# Path to your Downloads folder
source_folder = "C:/Users/skyjettech/Downloads"

# Folders to organize into
folders = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Videos": [".mp4", ".mkv"],
    "Documents": [".pdf", ".docx", ".txt"]
}

for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)

    # Skip if it's a folder
    if os.path.isdir(file_path):
        continue

    # Get file extension
    _, extension = os.path.splitext(filename)

    # Check which folder it belongs to
    for folder_name, extensions in folders.items():
        if extension.lower() in extensions:
            
            destination_folder = os.path.join(source_folder, folder_name)

            # Create folder if it doesn't exist
            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)

            # Move file
            shutil.move(file_path, os.path.join(destination_folder, filename))

            print(f"Moved: {filename} -> {folder_name}")
            break

        """
        with What I have been able to do today I believe that python is going 
        to change my view about programming and how to solve real life problems using 
        programming language. 
        
        """

