import os

from .is_valid_filepath import is_valid_filepath


def write_file(working_directory: str, file_path: str, content: str):
    try:
        if not is_valid_filepath(working_directory, file_path):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        full_path = os.path.join(os.path.abspath(working_directory), file_path)
        if os.path.isdir(full_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except OSError as e:
        return f"Error: {e}"
