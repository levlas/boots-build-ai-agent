import os

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(path=working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_target_file = (
            os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        )

        if not valid_target_file:
            return f'Error: Cannot write to "{target_file}" as it is outside the permitted working directory'

        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{target_file}" as it is a directory'
        
        # Make sure the path does exist
        os.makedirs(name=os.path.dirname(target_file), exist_ok=True)
        
        with open(target_file, mode="w") as f:
            if f.write(content) == len(content):
                return f'Successfully wrote to "{target_file}" ({len(content)} characters written)'
            else:
                return f'Error: Cannot write to "{target_file}"'
    except Exception as e:
        return f"Error: {e}"

