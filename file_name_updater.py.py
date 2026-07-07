import sys
from pathlib import Path

def main():
    try:
        # Get the file path
        path_str = input("Enter the full path of the file: ").strip().strip('"\'')
        file_path = Path(path_str)
        
        if not file_path.exists() or file_path.is_dir():
            return

        # Get new filename
        new_name_input = input("Enter new filename: ").strip()
        if not new_name_input:
            return

        # Agar aapne galti se naye naam ke saath koi extension likha bhi hai, toh use hata dega
        new_stem = new_name_input.split('.')[0]
        if not new_stem:  
            return

        # 3. Rename file (with_stem automatically purana extension (.txt) jod dega)
        new_path = file_path.with_stem(new_stem)
        
        # Check if the new filename already exists in the folder
        if new_path.exists() and new_path != file_path:
            print(f"Error: A file named '{new_path.name}' already exists.")
            input("\nPress Enter to close...") # Keeps window open so you can read the error message
            return
            
        file_path.rename(new_path)
        print("Successfully updated")
        
    except Exception:
        pass

if __name__ == "__main__":
    main()