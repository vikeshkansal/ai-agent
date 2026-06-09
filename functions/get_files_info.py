import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists the contents of a directory (file names, sizes, and whether each entry is a directory). Read-only: does NOT open, read, or execute any file. Use only to inspect what exists in a folder, never to run a script.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list, relative to the working directory. Optional; defaults to the working directory."
            ),
        },
    ),
)

def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = (os.path.commonpath([target_dir, working_dir_abs]) == working_dir_abs)

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir) == False:
            return f'Error: "{directory}" is not a directory'

        output = f"Result for '{directory}' directory:\n"
        for item in os.listdir(target_dir):
            item_path = "".join([target_dir, "/", item])
            output = output + f"  - {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}\n"
        return output

    except:
        return "Error: some other error occured!"
