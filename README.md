# FileOrganizer-script

A lightweight Python script that automatically sorts cluttered folders (like `Downloads`) into organized subfolders by file extension—using only Python's standard library.

## Features

- **Automatic sorting** into categories (`Images`, `Documents`, `Videos`, `Audio`, `Archives`, `Code`, `Installers`, and `Other`).
- **Dry-run mode** (`DRY_RUN = True`) so you can preview every move before modifying any files.
- **No overwrites** — duplicate filenames are automatically renamed with a counter (e.g., `file_1.pdf`).
- **Move logging & undo** — every run is saved to `organize_log.json`, allowing you to reverse the most recent batch with `--undo`.
- **Zero external dependencies** — runs with built-in Python modules (`json`, `shutil`, `sys`, `datetime`, `pathlib`).

## Requirements

- Python 3.8 or higher

## Usage

1. Clone this repository:
   ```bash
   git clone [https://github.com/Juniortp08/FileOrganizer-script.git](https://github.com/Juniortp08/FileOrganizer-script.git)
   cd FileOrganizer-script

2. Open organizer.py and set TARGET_DIR to the folder you want to organize (defaults to your Downloads folder).

3. Preview moves (dry run):
   Keep DRY_RUN = True and run:
    ```bash
    python organizer.py

4. Move files:
   Change DRY_RUN = False in organizer.py and run:
    ```bash
    python organizer.py

5. Undo the last run:
    ```bash
    python organizer.py --undo