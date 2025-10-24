import os
import tkinter as tk
from tkinter import (
    filedialog, messagebox, ttk
)
from organizer import (
    organize_files, undo_files
)
from utils import (
    load_config, load_undo_log, save_config,
    reset_config
)
import json


class FileOrganizer(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("File organizer")
        self.geometry("500x500")

        # load data
        self.categories = load_config()
        self.undo_data = load_undo_log()
        
        self.folder = ""

        # UI layout
        self.tab_control = ttk.Notebook(self)
        self.organize_tab = tk.Frame(self.tab_control)
        self.undo_tab = tk.Frame(self.tab_control)

        self.tab_control.add(self.organize_tab, text="Organize")
        self.tab_control.add(self.undo_tab, text="Undo")
        self.tab_control.pack(expand=True, fill="both")

        self.create_organize_tab_layout()
        self.create_undo_tab_layout()

    def create_organize_tab_layout(self):
        # Add widgets to the organize tab
        ttk.Button(self.organize_tab, text="Select Folder", command=self.select_folder).pack(pady=5)
        self.folder_label = ttk.Label(self.organize_tab, text="No folder selected")
        self.folder_label.pack()

        ttk.Label(self.organize_tab, text="Edit categories & extensions").pack()
        self.categories_text = tk.Text(self.organize_tab, height=10, width=50)
        self.categories_text.pack()

        ttk.Button(self.organize_tab, text="Save categories", command=self.save_categories).pack(pady=5)
        ttk.Button(self.organize_tab, text="Reset to defaults", command=self.reset_categories).pack(pady=5)
        ttk.Button(self.organize_tab, text="Organize files", command=self.organize).pack(pady=5)

        self.status_label = ttk.Label(self.organize_tab, text="")
        self.status_label.pack(side="bottom")

        self.load_categories_text()

    # undo tab layout
    def create_undo_tab_layout(self):
        self.undo_listbox = tk.Listbox(self.undo_tab, selectmode=tk.MULTIPLE, width=70)
        self.undo_listbox.pack(padx=10, pady=10, fill="both", expand=True)
        
        ttk.Button(self.undo_tab, text="Undo selected", command=self.undo).pack(pady=5)
        self.refresh_undo_list()
        
    # functionality
    def select_folder(self):
        # select the folder for file organizing
        folder = filedialog.askdirectory()
        if folder:
            self.folder = folder
            self.folder_label.config(text=f"Selected: {folder}")
    
    def load_categories_text(self):
        self.categories_text.delete('1.0', tk.END)
        self.categories_text.insert('1.0', json.dumps(self.categories, indent=4))
    
    # saving the category data
    def save_categories(self):
        try:
            new_data = json.loads(self.categories_text.get('1.0', tk.END))
            save_config(new_data)
            self.categories = new_data
            messagebox.showinfo("Success", "Categories Saved")
        except json.JSONDecodeError:
            messagebox.showerror(" Save Error", "Categories data is invalid format")

    # reseting categories
    def reset_categories(self):
        self.categories = reset_config()
        self.load_categories_text()
        messagebox.showinfo("Reset", "Categories reset to default")

    # orgnize
    def organize(self):
        if not self.folder:
            messagebox.showerror("Error", "Select a folder first")
            return
        if not messagebox.askyesno("Confirm", "Are you sure you want to organize files?"):
            return
        self.status_label.config(text="Organizing files....")

        moved = organize_files(self.folder, self.categories)
        self.status_label.config(text=f"Organized {len(moved)} files")
        self.undo_data = load_undo_log()
        self.refresh_undo_list()

    def refresh_undo_list(self):
        # refresh after an update
        self.undo_listbox.delete(0, tk.END)
        for entry in self.undo_data:
            self.undo_listbox.insert(tk.END, f"{os.path.basename(entry['new'])} -> {entry['old']}")
    
    def undo(self):
        # undo any saved changes
        selected = self.undo_listbox.curselection()
        if not selected:
            messagebox.showerror("Error", "Select files to undo")
        if not messagebox.askyesno("Confirm", "Restore selected files"):
            return
        
        restored = undo_files(selected)
        self.status_label.config(text=f"Restored: {len(restored)} files")
        self.undo_data = load_undo_log()
        self.refresh_undo_list()


if __name__ == "__main__":
    app = FileOrganizer()
    app.mainloop()
