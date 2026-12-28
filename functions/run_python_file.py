import os
import subprocess
from openai.types.chat import ChatCompletionToolParam

schema_run_python_file: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a Python file with optional extra arguments relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to file to run, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "extra arguments to pass to the python file",
                },
            },
            "required": ["file_path"]
        },
    },
}

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(absolute_path, file_path))
        valid_target_dir = os.path.commonpath([absolute_path, target_file_path]) == absolute_path

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file_path]
        if args:
            command.extend(args)

        completed_process = subprocess.run(command, cwd=absolute_path, capture_output=True, text=True, timeout=30)


        output_string = ""
        if completed_process.returncode != 0:
            output_string += f"Process exited with code {completed_process.returncode}\n"
        if not completed_process.stdout and not completed_process.stderr:
            output_string += f"No output produced"
        if completed_process.stdout:
            output_string += f"STDOUT: {completed_process.stdout}\n"
        if completed_process.stderr:
            output_string += f"STDERR: {completed_process.stderr}\n"

        return output_string


    except Exception as e:
        return f'Error: executing Python file: {e}'
    
