# File Organizer Pro (GUI Edition)

A Python desktop application that organizes files into category folders using a Tkinter graphical interface.

## Features

- Automatic file categorization by extension
- Preview and dry-run modes
- Progress bar and activity log
- Background worker thread for file organization
- Existing destination files are skipped rather than overwritten

## Supported categories

| Category | Extensions |
|---|---|
| Pictures | .jpg, .jpeg, .png, .gif |
| Music | .mp3, .wav |
| Documents | .pdf, .docx, .txt, .pptx |
| Videos | .mp4, .mkv |
| Archives | .zip, .rar |
| Others | All other extensions |

## Requirements

- Python 3 with Tkinter support
- A graphical desktop environment

No third-party Python packages are required. On Debian, Ubuntu or Kali Linux, install Tkinter if it is missing:

```bash
sudo apt install python3-tk
```

## Getting started

```bash
git clone https://github.com/m-arsalaan/File-Organizer-Pro.git
cd File-Organizer-Pro
python3 src/organizer.py
```

On Windows, use `python src/organizer.py` if `python3` is unavailable.

## Usage

1. Browse to the folder you want to organize.
2. Select **Preview Organization** to review proposed destinations.
3. Enable **Dry Run** to simulate organization without moving files or creating category folders.
4. Disable Dry Run and select **Start Organizing** to move files.

Only files directly inside the selected folder are processed; subfolders are not recursively scanned. Existing destination files are not overwritten. Back up important files before organizing.

## Logging

The application creates a timestamped `organizer_*.log` file in its working directory. Activity and progress are also displayed in the GUI.

## Project structure

```text
File-Organizer-Pro/
├── src/
│   └── organizer.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Author

Muhammad Arslan
