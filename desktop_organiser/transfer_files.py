import time
import shutil
from pathlib import Path
from datetime import datetime


def unique_destination(folder: Path, file_name: str) -> Path:
    """
    Get a path for file_name in folder that doesn't replace an existing file,
    by adding a number to the name if needed, e.g. 'notes (1).pdf'.

    Args:
    - folder (Path): Destination folder.
    - file_name (str): Original file name.

    Returns:
    - Path: A path that nothing currently occupies.
    """
    destination = folder.joinpath(file_name)
    stem, suffix = Path(file_name).stem, Path(file_name).suffix
    counter = 1
    while destination.exists() or destination.is_symlink():
        destination = folder.joinpath(f"{stem} ({counter}){suffix}")
        counter += 1
    return destination


def move_files_by_suffix(source_directory: str, subfolder_directory: str) -> None:
    """
    Move files from source directory to target directory based on matching suffixes.

    Args:
    - source_directory (str): Path to the source directory.
    - subfolder_directory (str): Path to the subfolder directory.

    Returns:
    - None
    """
    files_to_move = [
        file
        for file in Path(source_directory).glob("*")
        if file.is_file() and file.suffix
    ]

    folder_extensions_list = [
        folder.name for folder in Path(subfolder_directory).iterdir() if folder.is_dir()
    ]

    for extension in folder_extensions_list:
        suffix = f".{extension.lower()}"

        for file in files_to_move:
            if file.suffix.lower() == suffix:
                date_folder = (
                    datetime.strptime(
                        time.ctime(file.stat().st_birthtime), "%a %b %d %H:%M:%S %Y"
                    )
                ).strftime("%Y%m")

                if suffix == ".png" and "Screenshot" in str(file):
                    folder_destination_path = Path(subfolder_directory).joinpath(
                        extension, date_folder, "Screenshots"
                    )
                else:
                    folder_destination_path = Path(subfolder_directory).joinpath(
                        extension, date_folder
                    )
                destination = unique_destination(folder_destination_path, file.name)
                shutil.move(str(file), str(destination))
                print(f"Moved '{file}' to '{destination}'")
