import os
from config import MAX_CHARS
from google.genai import types

#This is used for AI API
schema_get_file_content : types.FunctionDeclaration = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the file content as a string.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A relative path to file from the working directory, that we want to see its content.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.join(abs_working_dir, file_path)
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    long_file = os.path.getsize(abs_file_path) > MAX_CHARS
    print("wait, this isn't lorem ipsum")
    
    try:
        with open(abs_file_path) as file:
            file_content_string = file.read(MAX_CHARS)
            if long_file:
                file_content_string = file_content_string + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string

    except Exception as e:
        return "Error: Get {e} error while trying to read the {file_path} file"


