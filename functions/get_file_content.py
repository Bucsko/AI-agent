import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.join(abs_working_dir, file_path)
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    long_file = os.path.getsize(abs_file_path) > 1000
    
    try:
        with open(abs_file_path) as file:
            file_content_string = file.read(MAX_CHARS)
            if long_file:
                file_content_string = file_content_string + f'[...File "{file_path}" truncated at 10000 characters]'
            return file_content_string

    except Exception as e:
        return "Error: Get {e} error while trying to read the {file_path} file"


