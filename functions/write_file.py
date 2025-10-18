import os

from google.genai import types

#This is used for AI API
schema_write_file : types.FunctionDeclaration = types.FunctionDeclaration(
    name="write_file",
    description="Creating or changing a file content with a new content.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A relative path to file from the working directory, that we want to create or change its content",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="It is the content what we want to contain the file.",
            ),
        },
    ),
)

def write_file(working_directory: str, file_path: str, content: str) -> str:
    abs_working_dir: str = os.path.abspath(working_directory)
    abs_file_path: str = os.path.join(abs_working_dir, file_path)
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    file_dir : str = os.path.dirname(abs_file_path)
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

    