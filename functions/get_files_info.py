import os
import sys
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to get the contents of, relative to the working directory",
            ),
        },
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the python file to execute, relative to the working directory."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="Optional. List of arguments to run with the python file."
            )
        }
    )
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write a new file or overwrite an existing one, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write content to, relative to the working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file."
            )
        }
    )
)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

def get_files_info(working_directory, directory="."):
    try:
        full_path = os.path.join(working_directory, directory)
    except:
        return f'Error: Failed to join the {working_directory} and {directory} paths.'

    try:
        working_abs = os.path.abspath(working_directory)
    except:
        return f'Error: Failed to get an absolute path for {working_directory}'
    
    try:
        directory_abs = os.path.abspath(full_path)
    except:
        return f'Error: Failed to get an absolute path for {directory}'

    if not os.path.commonpath([working_abs, directory_abs]) == working_abs:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    # Makes sure it is a directory
    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'
    
    # Return a string representing the directory
    directory_string = ""
    try:
        directory_list = os.listdir(full_path)
    except:
        return f'Error: Failed to get a directory list for {directory}'

    for item in directory_list:
        try:
            full = os.path.join(full_path, item)
        except:
            return f'Error: Failed to get a full path for {item}'
        
        try:
            size = os.path.getsize(full)
        except:
            return f'Error: Failed to get the file size for {item}'
        
        try:
            dir = os.path.isdir(full)
        except:
            return f'Error: Failed to determine if {item} is a directory or not'

        directory_string += f'- {item}: file_size={size} bytes, is_dir={dir}\n'

    return directory_string