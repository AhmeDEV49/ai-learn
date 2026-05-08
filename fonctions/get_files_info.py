import os
from config import MAX_CHARS
from google.genai import types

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

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get file content",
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

def get_files_info(working_directory, directory="."):

    global output
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory ))
        check_path = os.path.commonpath([target_dir, working_dir_abs]) == working_dir_abs

        if not check_path:
             print( f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

        dir_content = os.listdir(target_dir)

        print(f"DEBUG target_dir={target_dir}, dir_content={dir_content}")  # temporaire
        print("Result for current directory:")
        output = ""
        try:
            for item in dir_content:
                output += f"- {item}: file_size={os.path.getsize( os.path.join(target_dir, item))} bytes, is_dir={os.path.isdir( os.path.join(target_dir, item))} \n"
        except RuntimeError as e:
             print(f"Error: {e}")
        return output
    except:
        print(f'Error: "{directory}" is not a directory')


def get_file_content(working_directory, file_path):
    try:

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        check_path = os.path.commonpath([target_dir, working_dir_abs]) == working_dir_abs

        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        if not check_path:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'


        io_wrapper = open(target_dir)
        content = io_wrapper.read(MAX_CHARS)

        if io_wrapper.read(1):
            content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content
    except Exception as e:
        return f'Error: {e}'
