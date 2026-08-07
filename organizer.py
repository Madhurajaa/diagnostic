import os
import shutil


def scan_directory(path):
    """
    Scan a directory and return all files inside it.

    Args:
        path: Directory path to scan.

    Returns:
        List of filenames.
    """
    if not os.path.exists(path):
        return []

    files = []

    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        if os.path.isfile(file_path):
            files.append(filename)

    return files
def get_extension(filename):
    """
    Return the extension of a file.

    Args:
        filename: Name of the file.

    Returns:
        File extension or empty string if no extension.
    """
    return os.path.splitext(filename)[1].lower()
def create_folder(folder_path):
    """
    Create a folder if it does not exist.

    Args:
        folder_path: Path of the folder to create.

    Returns:
        None
    """
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
def organize_files(path, dry_run=False):
    """
    Organize files into folders based on their extensions.

    Args:
        path: Directory containing files.
        dry_run: If True, only display actions without moving files.

    Returns:
        None
    """

    files = scan_directory(path)

    if not files:
        print("Directory is empty.")
        return

    for filename in files:
        extension = get_extension(filename)

        if extension:
            folder_name = extension[1:]
        else:
            folder_name = "no_extension"

        folder_path = os.path.join(path, folder_name)
        source = os.path.join(path, filename)
        destination = os.path.join(folder_path, filename)

        if dry_run:
            print(f"Would move {filename} → {folder_name}/{filename}")

        else:
            create_folder(folder_path)
            shutil.move(source, destination)
            print(f"Moved {filename} → {folder_name}/{filename}")        