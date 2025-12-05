import os
import json

def save_path(saved_files):
    if "No folders" in saved_files:
        saved_files.remove("No folders")

    os.makedirs("config", exist_ok=True)
    path = os.path.join("config", "path_cache.json")
    with open(path, "w") as f:
        json.dump(saved_files, f, indent=4)

def load_path():
    os.makedirs("config", exist_ok=True)
    path = os.path.join("config", "path_cache.json")
    try: 
        with open(path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return

   