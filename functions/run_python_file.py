import os
import subprocess
from typing import Any, List

from .is_valid_filepath import is_valid_filepath


def run_python_file(working_directory: str, file_path: str, args: List[str] = []):
    try:
        if not is_valid_filepath(working_directory, file_path):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        path = os.path.abspath(os.path.join(working_directory, file_path))
        if not os.path.isfile(path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if path.split(".")[-1] != "py":
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", path, *args]
        completed_process = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=os.path.dirname(path),
            text=True,
            timeout=30,
        )
        result = ""
        if completed_process.returncode != 0:
            result += f"Process exited with code {completed_process.returncode}\n"
        if completed_process.stderr == "" and completed_process.stdout == "":
            result += "No output produced\n"
        else:
            result += f"STDOUT: {completed_process.stdout}\n"
            result += f"STDERR: {completed_process.stderr}"
        return result
    except Exception as e:
        return f"Error: executing python file: {e}"
