import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write to a file in a specified directory relative to the working directory, providing file name and content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to write content to, relative to the working directory (default is the working directory itself)"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content that we want to write to the specified file path"
            )
        },
        required=["file_path"]
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = (os.path.commonpath([target_file_path, working_dir_abs]) == working_dir_abs)

        if not valid_target_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_file_path) == True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # create intermediate and leaf directories
        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)
        with open(target_file_path, "w") as f:
            chars = f.write(content)
        return f'Successfully wrote to "{file_path}" ({chars} characters written)'

    except:
        return "Error: some other error occured!"

