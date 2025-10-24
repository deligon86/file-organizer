# File organizer utility to organize files
import os
import shutil
from utils import (
    load_undo_log, save_undo_log, load_config
)


def organize_files(folder, categories):
    """_summary_
    Organize files given the folder and categories from load_config
    Args:
        folder (_type_ str): _description_
        categories (_type_ dict): _description_
    """
    moved_files = []
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if os.path.isfile(filepath):
            # sort only files
            ext = os.path.splitext(filename)[-1]  # file extension
            category = next((cat for cat,exts in categories.items() if ext in exts), "Others")  # look for match if not present will be added to others category
            dest_folder = os.path.join(folder, category)
            os.makedirs(dest_folder, exist_ok=True)

            new_path = os.path.join(dest_folder, filename)
            shutil.move(filepath, new_path)
            moved_files.append({"old": filepath, "new": new_path})
    
    # save data
    undo_data = load_undo_log()
    undo_data.extend(moved_files)
    save_undo_log(undo_data)

    return moved_files
        

def undo_files(selected_indices):
    """_summary_
    Restore sorted files
    Args:
        selected_indices (_type_ list): _description_
    """
    undo_data = load_undo_log()
    restored = []

    for idx in sorted(selected_indices, reverse=True):
        entry = undo_data[idx]
        os.makedirs(os.path.dirname(entry['old']), exist_ok=True)
        shutil.move(entry['new'], entry['old'])
        restored.append(entry)
        undo_data.pop(idx)
    
    # save data
    save_undo_log(undo_data)
    
    return restored
