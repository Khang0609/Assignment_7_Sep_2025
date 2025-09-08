import os
import importlib

def run_all_exercises():
    # list all folders in current directory
    for folder in sorted(os.listdir(".")):
        if folder.startswith("BAI") and os.path.isdir(folder):
            try:
                module_name = f"{folder}.main"
                module = importlib.import_module(module_name)
                print(f"Running {module_name}...")
                module.run()
                print("✅ Run successfuly\n")
            except Exception as e:
                print(f"❌ Failed {folder}: {e}\n")

if __name__ == "__main__":
    run_all_exercises()