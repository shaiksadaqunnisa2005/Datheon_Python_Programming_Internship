import os
import shutil

# File categories and their extensions
FILE_CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".java", ".cpp", ".c", ".html", ".css", ".js"],
}


def get_category(file_name):
    """Return the category of a file based on its extension."""
    extension = os.path.splitext(file_name)[1].lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def get_unique_path(destination):
    """Avoid overwriting files with the same name."""
    if not os.path.exists(destination):
        return destination

    folder = os.path.dirname(destination)
    name, extension = os.path.splitext(os.path.basename(destination))
    counter = 1

    while True:
        new_name = f"{name}_{counter}{extension}"
        new_path = os.path.join(folder, new_name)

        if not os.path.exists(new_path):
            return new_path

        counter += 1


def organize_files(folder_path):
    """Organize files into category folders."""
    if not os.path.isdir(folder_path):
        print("Error: The specified folder does not exist.")
        return

    moved_count = 0

    try:
        with os.scandir(folder_path) as entries:
            for entry in entries:

                if not entry.is_file():
                    continue

                file_name = entry.name
                category = get_category(file_name)

                category_folder = os.path.join(folder_path, category)

                try:
                    os.makedirs(category_folder, exist_ok=True)

                    source = entry.path
                    destination = os.path.join(category_folder, file_name)

                    destination = get_unique_path(destination)

                    shutil.move(source, destination)

                    print(f"Moved: {file_name} -> {category}/")
                    moved_count += 1

                except PermissionError:
                    print(f"Permission denied: {file_name}")

                except OSError as error:
                    print(f"Could not move {file_name}: {error}")

        print("\nFile organization completed!")
        print(f"Total files moved: {moved_count}")

    except PermissionError:
        print("Error: Permission denied while accessing the folder.")

    except OSError as error:
        print(f"Error accessing folder: {error}")


def main():
    print("=" * 45)
    print(" AUTOMATED FILE ORGANIZER")
    print("=" * 45)

    folder_path = input("Enter the folder path to organize: ").strip()

    # Remove surrounding quotes if a path is pasted from File Explorer
    folder_path = folder_path.strip('"').strip("'")

    organize_files(folder_path)


if __name__ == "__main__":
    main()