from pathlib import Path

BASE_DIR = Path(__file__).parent
NOTES_DIR = BASE_DIR / "Notes"

try:
    file_name = input("Enter the file name: ").lower()
    with open(NOTES_DIR / (file_name + ".txt"), "r", encoding="utf-8") as file:
        print(file.read())
        
except FileNotFoundError:
    print("file not found")