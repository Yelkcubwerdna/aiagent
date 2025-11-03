import os
import subprocess
import sys

def run_python_file(working_directory, file_path, args=[]):
    # Assume file path is relative and get the full path
    full_path = os.path.join(working_directory, file_path)

    # Get the absolute paths for working_directory and file_path
    working_abs = os.path.abspath(working_directory)
    file_abs = os.path.abspath(full_path)

    # Make sure file path is inside the working directory
    if not os.path.commonpath([working_abs, file_abs]) == working_abs:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    # Make sure the file pathe exists
    if not os.path.exists(file_abs):
        return f'Error: File "{file_path}" not found.'
    
    # Make sure the file is a python file
    if not file_abs.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'

    # Run function
    try:
        output = subprocess.run([sys.executable, file_abs, *args], timeout=30, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=working_directory)     
    
        stdout = output.stdout.decode()
        stderr = output.stderr.decode()

        if not stdout and not stderr:
            return "No output produced."
        else:
            formatted_output = f'STDOUT: {stdout}\nSTDERR: {stderr}'
            
            if output.returncode != 0:
                formatted_output += f'\nProcess exited with code {output.returncode}'
            
            return formatted_output
    except Exception as e:
        return f"Error: executing Python file: {e}"