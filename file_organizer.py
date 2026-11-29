import shutil
from pathlib import Path

def organize_files(folder_path):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path!")
        return

    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
        "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
        "Videos": [".mp4", ".mkv", ".mov", ".avi"],
        "Audio": [".mp3", ".wav", ".aac"],
        "Code": [".py", ".java", ".cpp", ".html", ".css", ".js"],
        "Archives": [".zip", ".rar", ".7z"]
    }

    print("\nFiles to organize:")

    files = [
        item for item in folder.iterdir()
        if item.is_file()
    ]

    if not files:
        print("No files found in this folder.")
        return

    for file in files:
        print("-", file.name)

    choice = input("\nDo you want to organize these files? (yes/no): ")

    if choice.lower() != "yes":
        print("Operation cancelled.")
        return

    for file in files:
        category = "Others"

        for folder_name, extensions in file_types.items():
            if file.suffix.lower() in extensions:
                category = folder_name
                break

        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)

        destination = destination_folder / file.name

        counter = 1
        while destination.exists():
            destination = destination_folder / (
                f"{file.stem}_{counter}{file.suffix}"
            )
            counter += 1

        shutil.move(str(file), str(destination))
        print(f"Moved: {file.name} -> {category}")

    print("\nFile organization completed successfully!")


if __name__ == "__main__":
    path = input("Enter folder path to organize: ")
    organize_files(path)
