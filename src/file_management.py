import os
import shutil

def copy_content(default_directory: str, source_directory: str, destination_directory: str):
    root_src_dir = f"{default_directory}{source_directory}"
    root_dest_dir = f"{default_directory}{destination_directory}"

    if os.path.exists(root_dest_dir): # Existing destination exists
        print(f"Destination {root_dest_dir} exists - DELETING...")
        shutil.rmtree(root_dest_dir)
        print("Complete")
    
    print(f"Creating {root_dest_dir} to store output")
    os.mkdir(root_dest_dir)

    for src_dir, dirs, files in os.walk(root_src_dir):
        dest_dir = src_dir.replace(root_src_dir, root_dest_dir, 1)
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)
            print(f"Creating directory: {dest_dir}")
        for file_ in files:
            src_file = os.path.join(src_dir, file_)
            dest_file = os.path.join(dest_dir, file_)
            if os.path.exists(dest_file):
                os.remove(dest_file)
            shutil.copy(src_file, dest_dir)
            print(f"Copying {src_file} to {dest_dir}")