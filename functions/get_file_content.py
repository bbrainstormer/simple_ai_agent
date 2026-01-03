import os

import config

from .is_valid_filepath import is_valid_filepath


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        if not is_valid_filepath(abs_working_dir, file_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        final_filepath = os.path.join(abs_working_dir, file_path)
        if not os.path.isfile(final_filepath):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(final_filepath, "r") as f:
            contents = f.read(config.MAX_CHARS)
            # After reading the first MAX_CHARS...
            if f.read(1):
                contents += f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'
        return contents
    except Exception as e:
        return f"Error: {str(e)}"
