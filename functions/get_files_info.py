import os
from openai.types.chat import ChatCompletionToolParam

schema_get_files_info: ChatCompletionToolParam = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_path, directory))
        valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

        if directory == ".":
            return_text = f'Result for current directory:\n'
        else:
            return_text = f"Result for '{directory}' directory\n"

        if not valid_target_dir:
            return_text += f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'
            return return_text

        if not os.path.isdir(target_dir):
            return_text += f'    Error: "{directory}" is not a directory'
            return return_text

        
        for file in os.listdir(path=target_dir):
            file_path = os.path.join(target_dir, file)
            return_text += f'  - {file}: file_size={os.path.getsize(file_path)}, is_dir={os.path.isdir(file_path)}\n'

        return return_text.rstrip('\n')

    except Exception as e:
        return f'Error: {e}'
