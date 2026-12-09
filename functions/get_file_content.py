import os
from config import MAX_CHARS

# JSON Schema to tell LLM how function is called.
schema_get_file_content = {
  "type": "function",
  "function": {
    "name": "get_file_content",
    "description": "Gets content from specified file by reading it, truncating it if the file is over the maximum amount of characters",
    "parameters": {
      "type": "object",
      "properties": {
        "file_path": {
          "type": "string",
          "description": "File path to readable target file, relative to the working directory (default is the working directory itself)",
        },
      },
    },
  },
}

def get_file_content(working_directory: str, file_path: str) -> str:
  try:
    # Finds the absolute path of the target file and validates it.
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

    if not valid_target_file:
      return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
      return f'Error: File not found or is not a regular file: "{file_path}"'
    
    # Reads the file and grabs the first 10,000 characters from it.
    file_content = ""
    with open(target_file, "r") as f:
      # MAX_CHARS from config.py.
      file_content = f.read(MAX_CHARS)
      # After reading the first MAX_CHARS and if there's more, truncates the contents with the following message.
      if f.read(1):
        file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    return file_content

  except Exception as e:
    return f"Error: {e}"