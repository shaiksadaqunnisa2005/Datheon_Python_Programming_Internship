# Task 3: Automated File Organizer & Cleanup Utility

## About
A Python utility that automatically organizes files into folders based on their file extensions. It helps keep directories clean and organized.

## Features
- Automatically identifies file types using extensions.
- Creates category folders when needed.
- Organizes Documents, Images, Videos, Archives, and Code files.
- Moves files using Python's shutil module.
- Handles duplicate filenames without overwriting existing files.
- Handles permission errors and other file operation errors.
- Skips directories and processes files only.

## Technologies Used
- Python 3
- os module
- shutil module

## File Categories

| Category | Example Extensions |
|---|---|
| Documents | .pdf, .docx, .txt |
| Images | .jpg, .png, .gif |
| Videos | .mp4, .mkv, .avi |
| Archives | .zip, .rar, .7z |
| Code | .py, .java, .html |
| Others | Other file extensions |

## How to Run
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

```bash
python file_organizer.py
```

4. Enter the folder path you want to organize when prompted.

**Important:** Test the program on a sample folder first. It moves files from the selected directory.

## Sample Test
Five dummy files were successfully organized into their respective folders:
- notes.txt → Documents
- photo.jpg → Images
- clip.mp4 → Videos
- backup.zip → Archives
- program.py → Code

## Python Concepts Used
- Functions
- Dictionaries and lists
- File handling
- os.scandir()
- shutil.move()
- Exception handling
- Path manipulation

## Learning Outcomes
Learned how to automate file organization, work with directories, move files safely, and handle file system errors using Python.
