import os
import json
import shutil


CONFIG_FILE = "config.json"
UNDO_LOG = "undo_log.json"


def load_config():
    """_summary_
    Loads or initiate configurations
    """
    if not os.path.exists(CONFIG_FILE):
        default = {
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
            "Documents": [".txt", ".doc", ".docx", ".xls", ".xlsx", ".csv", ".pdf"],
            "Videos": [".mp4", ".mkv", ".mov", ".avi"],
            "Audio": [".mp3", ".wav", ".ogg", ".m4a"],
            "Others": []
        }  # keep it simple for now, can extend later

        with open(CONFIG_FILE, "w") as config:
            json.dump(default, config, indent=4)

    with open(CONFIG_FILE, "r") as config:
        return json.load(config)
    

def save_config(new_config):
    """_summary_
    Save the configurations
    Args:
        new_config (_type_ dict): _description_
    """
    with open(CONFIG_FILE, "w") as config:
        json.dump(new_config, config, indent=4)


def reset_config():
    """_summary_
    Reset the configurations to default
    """
    if os.path.exists(CONFIG_FILE):
        os.remove(CONFIG_FILE)

    return load_config()


# undo functionalities
def load_undo_log():
    """_summary_
    Load the undo data
    Returns:
        _type_ list: _description_
    """
    if not os.path.exists(UNDO_LOG):
        with open(UNDO_LOG, "w") as undo_log:
            json.dump([], undo_log)
    
    with open(UNDO_LOG, "r") as f:
        return json.load(f)
    

def save_undo_log(data):
    """_summary_
    Save the undo data
    Args:
        data (_type_ list): _description_
    """
    with open(UNDO_LOG, "w") as undo_log:
        json.dump(data, undo_log, indent=4)

    