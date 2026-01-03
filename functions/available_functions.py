from google.genai import types

get_files_info_schema = types.FunctionDeclaration(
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

get_file_content_schema = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of a file, with a path relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)

run_python_file_schema = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the given python file with the given args, with a file path relative to the working directory. Must be a .py file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                # Array of strings
                items=types.Schema(type=types.Type.STRING),
                description="The command line arguments passed into the python file",
            ),
        },
        required=["file_path"],
    ),
)

write_file_schema = types.FunctionDeclaration(
    name="write_file",
    description="Write to a file, with a path relative to the working directory. If the file does not exist, it is created. If it does exist, any existing content is overwritten.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text to write to the file, replacing any previous contents if applicable",
            ),
        },
        required=["file_path", "content"],
    ),
)


available_functions = types.Tool(
    function_declarations=[
        get_files_info_schema,
        get_file_content_schema,
        run_python_file_schema,
        write_file_schema,
    ]
)
