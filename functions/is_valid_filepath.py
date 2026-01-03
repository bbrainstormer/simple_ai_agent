import os


def is_valid_filepath(working_directory: str, target: str = "."):
    try:
        working_dir_abspath = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abspath, target))
        # Check to make sure we're inside our working_directory
        # We don't want the LLM calling this function on "~/Documents" or smth
        is_valid_target = (
            os.path.commonpath([working_dir_abspath, target_dir]) == working_dir_abspath
        )
        return is_valid_target
    except OSError:  # If a file doesn't exist, it's clearly not a valid path
        return False
