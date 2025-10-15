import os
from google.genai import types

#This is just a 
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

def get_files_info(working_directory, directory="."):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        path = os.path.join(abs_working_dir, directory)
        if not path.startswith(abs_working_dir):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(path):
            return f'Error: "{directory}" is not a directory'
        return_string = ""
        for item in os.listdir(path):
            item_path = path +"/" + item
            return_string += f" - {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isfile(item_path)}\n"
        return return_string
    except:
        return "Error: problem with the standard library"
