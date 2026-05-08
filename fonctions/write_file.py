import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
    ),
},
    ),
)

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        check_path = os.path.commonpath([target_dir, working_dir_abs]) == working_dir_abs

        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        if not check_path:
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'


        os.makedirs(working_dir_abs, exist_ok=True)
        with open(target_dir, "w") as f:
            f.write(content)

        print(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written. {content})'
    except Exception as e:
         return f'Error: {str(e)}'
