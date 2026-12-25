from pathlib import Path
import shutil

def get_category(file_path):
    file_suffix = file_path.suffix.lower()

    if file_suffix in {".jpg", ".jpeg", ".png", ".gif", ".webp"}:
        return "Images"
    elif file_suffix in {".pdf", ".docx", ".txt", ".html", ".md"}:
        return "Documents"
    elif file_suffix in {".xlsx", ".xls", ".csv"}:
        return "Spreadsheets"
    elif file_suffix in {".mp4", ".mkv", ".mov"}:
        return "Videos"
    elif file_suffix in {".mp3", ".wav"}:
        return "Audios"
    elif file_suffix in {".zip", ".rar"}:
        return "Archives"
    else:
        return "Others"

directory_path = Path(input("Enter directory path: "))

if directory_path.is_dir():
    for file_path in directory_path.iterdir():
        if file_path.is_file():
            file_category = get_category(file_path)
            category_path = directory_path / file_category
            category_path.mkdir(exist_ok=True)
            destination_path = category_path / (file_path.name)
            counter = 1
            while destination_path.exists():
                destination_path = category_path / f"{file_path.stem}_{counter}{file_path.suffix}"
                counter += 1
            shutil.move(file_path, destination_path)
    print("Files organized.")
else:
    print("Not a directory (or doesn't exist).")
