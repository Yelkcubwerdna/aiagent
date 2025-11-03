import os

def write_file(working_directory, file_path, content):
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
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        file_directory = os.path.dirname(file_abs)
    except:
        return f'Error: Could not get the directory name for {file_path}'

    # Check if the file path exists
    if not os.path.exists(file_directory):
        try:
            os.makedirs(file_directory)
        except:
            return f'Error: Could not make the new directory for {file_path}'
        
    # Write the contents to the file
    try:
        with open(file_abs, "w") as f:
            try:
                f.write(content)
                f.close()
            except:
                return f'Error: Could not write to file: {file_path}'
    except:
        return f'Error: Could not open file: {file_path}'
    
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'