import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from func.excel_search import search as sh
from func.file_handle import load_path, save_path 



def ui():
    def get_folders():
        saved_folders = load_path()
        if not saved_folders:
            return ["No folders"]
        else:
            print(saved_folders)
            return saved_folders
    
    saved_folders = get_folders()

    def choose_folder():
        folder_path = filedialog.askdirectory()
        if folder_path: 
            if folder_path not in saved_folders:
                saved_folders.append(folder_path)
            folder_combo['values'] = saved_folders + ["Pick Folder"]
            folder_combo.set(folder_path)
        print("Saved files in ui")

        save_path(saved_folders)
        
    def folder_selected(event):
        selection = folder_combo.get()
        if selection == "Pick Folder":
            choose_folder()

    def display_results(results):
        # Clear previous results
        for widget in results_frame.winfo_children():
            widget.destroy()

        if not results:
            tk.Label(results_frame, text="No results found.", font=("Arial", 12)).pack(pady=5)
            return

        for file, matches in results.items():
            if not matches:
                continue

            # File block frame
            file_block = tk.Frame(results_frame, bd=2, relief="groove", padx=10, pady=5, bg="#f0f0f0")
            file_block.pack(fill='x', padx=10, pady=5)

            # File name
            tk.Label(file_block, text=f"Found in file [{file}]:", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(anchor='w')

            # Cells block
            cells_frame = tk.Frame(file_block, bg="#f9f9f9")
            cells_frame.pack(fill='x', pady=5)

            for match in matches:
                row = match.get("row", "?")
                column = match.get("column", "?")
                cell_label = tk.Label(cells_frame, text=f"• {column}{row}", font=("Arial", 11), bg="#f9f9f9")
                cell_label.pack(anchor='w', padx=10)

    def start_search():
        query = search_var.get()
        folder_path = folder_combo.get()
        
        if folder_path == "Pick Folder" or not folder_path:
            messagebox.showerror("Error", "Please select a folder first!")
            return
        
        results = sh(folder_path, query)
        display_results(results)

    root = tk.Tk()
    root.title("Excel Search Tool")
    root.geometry("600x500")

    # Folder selection dropdown
    folder_combo = ttk.Combobox(root, values=saved_folders + ["Pick Folder"])
    folder_combo.set("Pick Folder")
    folder_combo.bind("<<ComboboxSelected>>", folder_selected)
    folder_combo.pack(pady=10, fill='x', padx=10)

    # Search bar with button
    search_frame = tk.Frame(root)
    search_var = tk.StringVar()
    search_entry = tk.Entry(search_frame, textvariable=search_var, font=("Arial", 12))
    search_entry.pack(side=tk.LEFT, fill='x', expand=True, padx=(0,5))

    search_button = tk.Button(search_frame, text="🔍", font=("Arial", 12), command=start_search)
    search_button.pack(side=tk.LEFT)
    search_frame.pack(pady=10, fill='x', padx=10)

    # Scrollable results area
    canvas = tk.Canvas(root, borderwidth=0)
    results_frame = tk.Frame(canvas)
    scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    canvas.create_window((0,0), window=results_frame, anchor="nw")

    def on_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    results_frame.bind("<Configure>", on_frame_configure)

    root.mainloop()

