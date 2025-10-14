import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.join(abs_working_dir, file_path)
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    file_dir = os.path.dirname(abs_file_path)
    if not os.path.exists(file_dir):
        try:
            os.mkdir(file_dir)
        except Exception as e:
            return f"Error: Get {e} error while trying to find the {file_path} path" 
    try:
        with open(file_path, "w") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: Get {e} error while trying to write the {file_path} file" 

    