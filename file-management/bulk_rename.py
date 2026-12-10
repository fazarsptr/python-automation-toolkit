
from pathlib import Path


def bulk_rename(folder_path, prefix="file"):
    folder = Path(folder_path)

    if not folder.is_dir():
        print("Folder not found.")
        return

    files = sorted(f for f in folder.iterdir() if f.is_file())

    for index, file in enumerate(files, start=1):
        new_name = f"{prefix}_{index:03d}{file.suffix}"
        new_path = folder / new_name

        if new_path.exists():
            print(f"Skipped: {new_name} already exists")
            continue

        file.rename(new_path)
        print(f"{file.name} -> {new_name}")

    print("Renaming completed.")


if __name__ == "__main__":
    folder_path = input("Enter folder path: ")
    prefix = input("Enter file prefix: ") or "file"

    bulk_rename(folder_path, prefix)
