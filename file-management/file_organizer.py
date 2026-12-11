
from pathlib import Path
import shutil


FILE_CATEGORIES = {
    "PDF": [".pdf"],
    "Excel": [".xlsx", ".xls", ".csv"],
    "Documents": [".docx", ".doc", ".txt"],
    "Images": [".jpg", ".jpeg", ".png"],
    "Videos": [".mp4", ".mkv"],
    "Archives": [".zip", ".rar"],
}


def organize_files(folder_path, dry_run=True):
    folder = Path(folder_path)

    if not folder.is_dir():
        print("Folder not found.")
        return

    for file in folder.iterdir():
        if not file.is_file() or file.is_symlink():
            continue

        category = "Others"

        for name, extensions in FILE_CATEGORIES.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        destination = folder / category
        target = destination / file.name

        if target.exists() or target.is_symlink():
            print(f"Skipped: {file.name}")
            continue

        print(f"{file.name} -> {category}/")

        if not dry_run:
            destination.mkdir(exist_ok=True)
            shutil.move(str(file), str(target))

    print("Preview completed." if dry_run
          else "Organization completed.")


if __name__ == "__main__":
    folder_path = input("Enter folder path: ")
    organize_files(folder_path)

    confirm = input("Move files? (y/n): ")

    if confirm.lower() == "y":
        organize_files(folder_path, dry_run=False)
