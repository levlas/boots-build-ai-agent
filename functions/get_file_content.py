import os
import config
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(path=working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_target_file = (
            os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        )

        if not valid_target_file:
            return f'Error: Cannot read "{target_file}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{target_file}"'

        with open(target_file) as f:
            content = f.read(config.MAX_CHARS)
            if f.read(1):
                content += f'[...File "{target_file}" truncated at {config.MAX_CHARS} characters]'
    except Exception as e:
        return f"Error: {e}"
        
    return content

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Providing file's content in a specified directory relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to get the content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
