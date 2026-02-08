from collections import defaultdict
from pathlib import Path
import shutil
import sys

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

stats=defaultdict(int)
def organize_folder(folder_path, dry_run=False):
    folder = Path(folder_path)

    for item in folder.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            category = get_category(ext)
            stats[category]+=1

            print(f"{'[DRY RUN] ' if dry_run else ''}Moving: {item.name} → {category}/")

            if not dry_run:
                category_folder = folder / category
                category_folder.mkdir(exist_ok=True)

                destination = category_folder / item.name
                shutil.move(str(item), str(destination))
    print('\nSummary: ')
    for category, count in stats.items():
        print(f'{category}: {count} items')

def main():
    dry_run="--dry-run" in sys.argv
    path = input('Enter folder path: ')
    organize_folder(path,dry_run=dry_run)
if __name__ == "__main__":
    main()