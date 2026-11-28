#!/usr/bin/env python3
"""
File Organizer Pro (GUI Edition with Preview)
"""

import os
import shutil
import logging
from datetime import datetime
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

# -------------------- CONFIG --------------------
FOLDER_MAP = {
    '.jpg': 'Pictures', '.jpeg': 'Pictures', '.png': 'Pictures', '.gif': 'Pictures',
    '.mp3': 'Music', '.wav': 'Music',
    '.pdf': 'Documents', '.docx': 'Documents', '.txt': 'Documents', '.pptx': 'Documents',
    '.mp4': 'Videos', '.mkv': 'Videos',
    '.zip': 'Archives', '.rar': 'Archives'
}

# -------------------- LOGGER --------------------
def setup_logger():
    log_filename = f"organizer_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logging.basicConfig(
        filename=log_filename,
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    return log_filename

# -------------------- CORE --------------------
def get_target_folder(extension, base_path):
    folder = FOLDER_MAP.get(extension, 'Others')
    return os.path.join(base_path, folder)

def move_file(file_path, base_path, dry_run=False, log_callback=None):
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()

    target_folder = get_target_folder(ext, base_path)
    target_path = os.path.join(target_folder, os.path.basename(file_path))

    if dry_run:
        msg = f"[DRY RUN] {file_path} -> {target_path}"
        if log_callback:
            log_callback(msg)
        return

    try:
        os.makedirs(target_folder, exist_ok=True)
        if os.path.exists(target_path):
            logging.warning(f"Skipped (exists): {target_path}")
            return

        shutil.move(file_path, target_path)
        msg = f"Moved: {file_path} -> {target_path}"
        logging.info(msg)
        if log_callback:
            log_callback(msg)

    except Exception as e:
        err = f"Error: {e}"
        logging.error(err)
        if log_callback:
            log_callback(err)

def preview_folder(folder_path, log_callback=None):
    if not os.path.isdir(folder_path):
        raise ValueError("Invalid folder path")

    files = [f for f in os.scandir(folder_path) if f.is_file()]

    for entry in files:
        _, ext = os.path.splitext(entry.name)
        ext = ext.lower()

        target_folder = get_target_folder(ext, folder_path)
        target_path = os.path.join(target_folder, entry.name)

        msg = f"PREVIEW: {entry.path} -> {target_path}"
        if log_callback:
            log_callback(msg)

def organize_folder(folder_path, dry_run=False, progress_callback=None, log_callback=None):
    if not os.path.isdir(folder_path):
        raise ValueError("Invalid folder path")

    files = [f for f in os.scandir(folder_path) if f.is_file()]
    total = len(files)

    for idx, entry in enumerate(files, start=1):
        move_file(entry.path, folder_path, dry_run, log_callback)
        if progress_callback:
            progress_callback(idx, total)

# -------------------- GUI --------------------
class OrganizerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer Pro")
        self.root.geometry("750x550")

        self.folder_path = tk.StringVar()
        self.dry_run = tk.BooleanVar()

        self.create_widgets()

    def create_widgets(self):
        frame = tk.Frame(self.root, padx=10, pady=10)
        frame.pack(fill='x')

        tk.Label(frame, text="Select Folder:").pack(anchor='w')

        entry_frame = tk.Frame(frame)
        entry_frame.pack(fill='x')

        tk.Entry(entry_frame, textvariable=self.folder_path).pack(side='left', fill='x', expand=True)
        tk.Button(entry_frame, text="Browse", command=self.browse_folder).pack(side='left', padx=5)

        tk.Checkbutton(frame, text="Dry Run (Preview only)", variable=self.dry_run).pack(anchor='w', pady=5)

        # Buttons
        btn_frame = tk.Frame(frame)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Preview Organization", command=self.start_preview).pack(side='left', padx=5)
        tk.Button(btn_frame, text="Start Organizing", command=self.start_organizing).pack(side='left', padx=5)

        self.progress = ttk.Progressbar(frame, orient='horizontal', length=500, mode='determinate')
        self.progress.pack(pady=5)

        tk.Label(frame, text="Logs:").pack(anchor='w')

        self.log_text = tk.Text(self.root, height=18)
        self.log_text.pack(fill='both', expand=True, padx=10, pady=5)

    def browse_folder(self):
        path = filedialog.askdirectory()
        if path:
            self.folder_path.set(os.path.abspath(path))

    def log(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)

    def update_progress(self, current, total):
        self.progress['maximum'] = total
        self.progress['value'] = current

    def start_preview(self):
        path = self.folder_path.get()

        if not path:
            messagebox.showerror("Error", "Please select a folder")
            return

        self.log_text.delete(1.0, tk.END)
        self.log(f"Previewing folder: {path}\n")

        try:
            preview_folder(path, log_callback=self.log)
            self.log("\n--- Preview Completed ---")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def start_organizing(self):
        path = self.folder_path.get()

        if not path:
            messagebox.showerror("Error", "Please select a folder")
            return

        self.log_text.delete(1.0, tk.END)
        self.progress['value'] = 0

        thread = threading.Thread(target=self.run_organizer, args=(path,))
        thread.start()

    def run_organizer(self, path):
        try:
            organize_folder(
                path,
                self.dry_run.get(),
                progress_callback=self.safe_progress,
                log_callback=self.safe_log
            )
            messagebox.showinfo("Success", "Organization completed!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def safe_log(self, msg):
        self.root.after(0, self.log, msg)

    def safe_progress(self, current, total):
        self.root.after(0, self.update_progress, current, total)

# -------------------- MAIN --------------------
def main():
    setup_logger()
    root = tk.Tk()
    app = OrganizerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()