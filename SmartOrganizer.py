
import os
import shutil
import pandas as pd
import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime

def browse_source():
    folder = filedialog.askdirectory()
    if folder:
        source_entry.delete(0, tk.END)
        source_entry.insert(0, folder)

def browse_dest():
    folder = filedialog.askdirectory()
    if folder:
        dest_entry.delete(0, tk.END)
        dest_entry.insert(0, folder)

def start_organization():
    input_folder = source_entry.get()
    output_base = dest_entry.get()

    # 1. Validation
    if not input_folder or not output_base:
        messagebox.showerror("Error", "Please select both Source and Destination folders!")
        return

    if not os.path.isdir(input_folder):
        messagebox.showerror("Error", "Source path is not a valid directory!")
        return

    # 2. Setup output subfolders
    output_folders = {
        'data': os.path.join(output_base, "data"),
        'documents': os.path.join(output_base, "documents"),
        'images': os.path.join(output_base, "images"),
        'others': os.path.join(output_base, "others")
    }
    
    for path in output_folders.values():
        os.makedirs(path, exist_ok=True)

    # 3. Process Files
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    files = os.listdir(input_folder)
    count = 0

    for file in files:
        source_path = os.path.join(input_folder, file)
        if os.path.isdir(source_path): continue  # Skip subfolders

        name, ext = os.path.splitext(file)
        new_filename = f"{name}_{timestamp}{ext}"
        target_folder = output_folders['others'] # Default

        # Sorting logic
        if ext.lower() == ".csv":
            target_folder = output_folders['data']
        elif ext.lower() == ".pdf":
            target_folder = output_folders['documents']
        elif ext.lower() in [".png", ".jpg", ".jpeg", ".gif"]:
            target_folder = output_folders['images']

        dest_path = os.path.join(target_folder, new_filename)
        shutil.move(source_path, dest_path)
        
        # CSV Summary Logic
        if ext.lower() == ".csv" and os.path.getsize(dest_path) > 0:
            try:
                df = pd.read_csv(dest_path)
                summary_file = os.path.join(target_folder, f"summary_{timestamp}.txt")
                with open(summary_file, "a") as f:
                    f.write(f"\nFile: {new_filename} | Rows: {len(df)} | Columns: {len(df.columns)}")
            except:
                pass 
        
        count += 1

    messagebox.showinfo("Success", f"Task Complete!\nOrganized {count} files with timestamps.")

# --- GUI WINDOW SETUP ---
root = tk.Tk()
root.title("Python File Organizer Pro")
root.geometry("450x350")
root.config(padx=20, pady=20)

# Layout
tk.Label(root, text="File Automation Tool", font=("Arial", 14, "bold")).pack(pady=10)

# Source Section
tk.Label(root, text="Select Folder to Clean:").pack(anchor="w")
source_entry = tk.Entry(root, width=50)
source_entry.pack(pady=5)
tk.Button(root, text="Browse Source", command=browse_source).pack(pady=2, anchor="e")

# Destination Section
tk.Label(root, text="Select Destination Folder:").pack(anchor="w", pady=(10, 0))
dest_entry = tk.Entry(root, width=50)
dest_entry.pack(pady=5)
tk.Button(root, text="Browse Destination", command=browse_dest).pack(pady=2, anchor="e")

# Run Button
tk.Button(root, text="RUN ORGANIZER", bg="#2ecc71", fg="white", 
          font=("Arial", 12, "bold"), height=2, width=20, command=start_organization).pack(pady=20)

root.mainloop()