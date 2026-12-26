import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

TARGET_DIR = Path.home() / "Downloads"

DRY_RUN = False

LOG_FILE = TARGET_DIR/"organize_log.json"

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic", ".raw"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv", ".pptx", ".md", ".rtf"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".sql", ".sh",".java"},
    "Installers": {".exe", ".msi", ".dmg", ".pkg",".deb"},
}

EXTENSION_MAP ={
    ext: category for category, extensions in CATEGORIES.items() for ext in extensions
}


def get_category(extension:str)->str:
    ext = extension.lower()
    return EXTENSION_MAP.get(ext, "Other")

def get_unique_destination(dest_path: Path) -> Path:
    """Avoid overwriting existing files by appending a counter."""
    if not dest_path.exists():
        return dest_path

    stem = dest_path.stem
    suffix = dest_path.suffix
    parent = dest_path.parent
    counter = 1

    while True:
        candidate = parent / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1

def load_log()-> list:
    if not LOG_FILE.exists():
        return[]
    try:
        with LOG_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return[]

def save_log(log_entries: list) -> None:
    with LOG_FILE.open("w", encoding="utf-8") as f:
        json.dump(log_entries, f, indent=2)


def organize_folder(target: Path, dry_run: bool = True) -> None:
    if not target.exists() or not target.is_dir():
        print(f"Folder not found: {target}")
        return

    moves = []

    for item in target.iterdir():
        if (not item.is_file() or item.name.startswith(".") or item.name == Path(__file__).name 
        or item.name == LOG_FILE.name):
            continue

        category = get_category(item.suffix)
        dest_folder = target / category
        dest_path = get_unique_destination(dest_folder / item.name)

        if dry_run:
            print(f"[DRY RUN] {item.name} -> {category}/{dest_path.name}")
        else:
            dest_folder.mkdir(exist_ok=True)
            shutil.move(str(item), str(dest_path))
            print(f"Moved: {item.name} -> {category}/{dest_path.name}")
            moves.append({"from": str(item), "to": str(dest_path)})

    if not dry_run and moves:
        history = load_log()
        history.append({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "moves": moves,
        })
        save_log(history)
        print(f"\nLogged {len(moves)} moves(s) to {LOG_FILE.name}.")
    elif dry_run:
        print("\nDry run complete. Set DRY_RUN = False to move files and save a log.")
    else:
        print("\nNo files to move.")

def undo_last_run() -> None:
    history = load_log()
    if not history:
        print("No move history found to undo.")
        return

    last_run = history.pop()
    restored = 0

    for entry in reversed(last_run["moves"]):
        src = Path(entry["to"])
        dst = Path(entry["from"])

        if src.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            print(f"Restored: {src.name} -> {dst.parent.name}/{dst.name}")
            restored += 1
        else:
            print(f"Skipped (missing): {src}")

    save_log(history)
    print(f"\nUndo complete. Restored {restored} file(s) from {last_run['timestamp']}")

if __name__ == "__main__":
    if "--undo" in sys.argv:
        undo_last_run()
    else:
        organize_folder(TARGET_DIR, dry_run=DRY_RUN)    


