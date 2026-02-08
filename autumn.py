from pathlib import Path
import shutil

CATEGORIES = {
    "PowerPoint": {".ppt", ".pptx"},
    "Excel": {".xls", ".xlsx"},
    "PDF": {".pdf"},
    "Executables": {".exe"},
    "Images": {".jpg", ".jpeg", ".png"},
    "Video": {".mp4"},
    "Audio": {".mp3"},
    "Code": {".py", ".js", ".java", ".cpp", ".c", ".html", ".css"},
    "Word": {".doc", ".docx"},
}

def get_category(extension: str) -> str:
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def organize_folder(folder_path):
    folder = Path(folder_path)

    for item in folder.iterdir():
        # SAFETY: only touch files in the top level
        if item.is_file():
            ext = item.suffix.lower()
            category = get_category(ext)

            category_folder = folder / category
            category_folder.mkdir(exist_ok=True)

            destination = category_folder / item.name

            print(f"Moving: {item.name} → {category}/")
            shutil.move(str(item), str(destination))

if __name__ == "__main__":
    path = input("Enter folder path: ")
    organize_folder(path)