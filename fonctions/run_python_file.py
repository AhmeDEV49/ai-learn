import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to write, relative to the working directory",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        check_path = os.path.commonpath([target_dir, working_dir_abs]) == working_dir_abs

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if file_path.split(".")[-1] != 'py':
            return f'Error: "{file_path}" is not a Python file'

        if not check_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        command = ["python", target_dir]

        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30, cwd=working_dir_abs )

        output = ""
        if completed_process.returncode != 0:
            output += "Process exited with code X \n"
        if not completed_process.stdout and not completed_process.stderr:
            output += "No output produced"
        else:
            if completed_process.stdout is not None:
                output += f"STDOUT: {completed_process.stdout}"
            if completed_process.stderr is not None:
                output += f"STDERR: {completed_process.stderr}"

        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
