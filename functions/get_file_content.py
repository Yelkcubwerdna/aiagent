import os
import config

def get_file_content(working_directory, file_path):
    MAX_CHARS = config.get_maxchars()

    # Get full path from relative path
    try:
        full_path = os.path.join(working_directory, file_path)
    except:
        return f'Error: Failed to get join the {working_directory} and {file_path} paths'

    # Get absolute paths
    try:
        working_abs = os.path.abspath(working_directory)
    except:
        return f'Error: Failed to get an absolute path for {working_directory}'
    try:
        file_abs = os.path.abspath(full_path)
    except:
        return f'Error: Failed to get an absolute path for {file_path}'

    # Make sure file is in working directory
    if not os.path.commonpath([working_abs, file_abs]) == working_abs:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    # Make sure the file is a file
    if not os.path.isfile(file_abs):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    file_content_string = ""
    file_content_full = ""

    try:
        with open(file_abs, "r") as f:
            try:
                file_content_string = f.read(MAX_CHARS)
            except:
                return f'Error: Failed to read file at {file_path}'
            f.close()
    except:
        return f'Error: Failed to open file at {file_path}'

    try:
        with open(file_abs, "r") as f:
            try:
                file_content_full = f.read()
            except:
                return f'Error: Failed to read file at {file_path}'
            f.close()
    except:
        return f'Error: Failed to open file at {file_path}'

    if len(file_content_full) > len(file_content_string):
        file_content_string += f'[...File "{file_path}]" truncated at {MAX_CHARS} characters]'

    return file_content_string
    