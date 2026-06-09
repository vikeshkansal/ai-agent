import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python (.py) file and returns its output. Use this whenever the user asks to run, execute, or test a script (e.g. 'run main.py', 'run tests.py'). Accepts optional command-line arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the .py file to execute, relative to the working directory."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Command-line arguments to pass to the script.",
                items=types.Schema(type=types.Type.STRING)
            )
        },
        required=["file_path"]
    ),
)

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:

    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        absolute_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_absolute_file_path = (os.path.commonpath([absolute_file_path, working_dir_abs]) == working_dir_abs)

        if not valid_absolute_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(absolute_file_path) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if absolute_file_path.endswith(".py") == False:
            return f'Error: "{file_path}" is not a Python file'

        command: list[str] = ["python", absolute_file_path]
        if args != None:
            command.extend(args)
        result = subprocess.run(args=command,cwd=working_dir_abs,text=True,timeout=30.0,capture_output=True)

        output = ""

        if result.returncode != 0:
            output = "".join([output,f"Process exited with code {result.returncode}\n"])
        if len(result.stdout) == 0 and len(result.stderr) == 0:
            output = "".join([output, "No output produced\n"])
            return output
        if result.stdout:
            output = "".join([output, "STDOUT: ", result.stdout])
        if result.stderr:
            output = "".join([output, "STDERR: ", result.stderr])

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"

