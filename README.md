# File Organizer Pro (GUI Edition)

## Overview
File Organizer Pro is a Python-based GUI application that automatically organizes files into categorized folders based on their file types.

It includes a preview mode, logging system, and real-time progress tracking.

## Features

- 📁 Automatic file organization by type
- 👁️ Preview mode (Dry Run)
- 📊 Progress tracking bar
- 📝 Logging system
- 🖥️ Simple GUI using Tkinter
- ⚡ Multithreaded execution (no UI freezing)

## Supported Categories

- Pictures (.jpg, .png, etc.)
- Music (.mp3, .wav)
- Documents (.pdf, .docx, .txt)
- Videos (.mp4, .mkv)
- Archives (.zip, .rar)
- Others (fallback category)

## How It Works

1. Select a folder
2. Preview file movements (optional)
3. Start organizing
4. Files are sorted into folders automatically

## Requirements

- Python 3.x

No external dependencies required (Tkinter is built-in).

## Run the Application

```bash
python src/organizer.py


Preview Mode

Enable "Dry Run" to see what changes will happen without actually moving files.

Logging

A log file is generated automatically for each session.

Use Cases
Cleaning Downloads folder
Organizing project files
Managing media collections


Author

Muhammad Arslan