import os
import subprocess

from google.genai import types

#This is used for AI API
schema_run_python_file : types.FunctionDeclaration = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file with some arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A relative path to the python file from the working directory, that we want to run.",
            ),
            "args=": types.Schema(
                type=types.Type.STRING,
                description="The additional arguments what we want use to run the python script.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]) -> str:
    abs_working_dir : str = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(abs_file_path):
        return f'Error: File "{file_path}" not found.'
    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    

    try:
        cmd = [abs_file_path,]
        cmd.extend(args)
        print(cmd)
        completed_process  : subprocess.CompletedProcess[str] = subprocess.run( 
            args=cmd,
            capture_output=True,
            timeout=30.0,
            text=True,
            cwd=abs_working_dir
        )
        return_str : str = ""
        if completed_process.stdout:
            return_str += f"STDOUT: {completed_process.stdout}\n"
        if completed_process.stderr:
            return_str += f"STDERR: {completed_process.stderr}\n"
        if completed_process.returncode != 0:
            return_str += f"Process exited with code {completed_process.returncode}"
        return return_str if return_str else "No output produced."


    except Exception as e:
        return f"Error executing Python file: {e}"

