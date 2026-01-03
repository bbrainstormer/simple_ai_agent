import os

from google.genai import types

from .is_valid_filepath import is_valid_filepath


def get_files_info(working_directory: str, directory: str = "."):
    try:
        working_dir_abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abspath, directory))
        # Check to make sure we're inside our working_directory
        # We don't want the LLM calling this function on "~/Documents" or smth
        is_valid_target = is_valid_filepath(working_directory, directory)
        if not is_valid_target:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        result = ""
        for item in os.listdir(target_dir):
            path = os.path.join(target_dir, item)
            result += f"- {item}: file_size={os.path.getsize(path)}. is_dir={os.path.isdir(path)}\n"
        return result
    except Exception as e:
        return f"Error: {str(e)}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
