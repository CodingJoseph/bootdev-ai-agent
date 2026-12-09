import os

# JSON Schema to tell LLM how function is called.
schema_write_file = {
  "type": "function",
  "function": {
    "name": "write_file",
    "description": "Writes specified content onto specified file",
    "parameters": {
      "type": "object",
      "properties": {
        "file_path": {
          "type": "string",
          "description": "File path to readable target file, relative to the working directory (default is the working directory itself)",
        },
        "content": {
          "type": "string",
          "description": "Information to be written onto file in the form of a string",
        },
      },
    },
  },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
  try:
    # Finds the absolute path of the target file and validates it.
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

    if not valid_target_file:
      return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_file):
      return f'Error: Cannot write to "{file_path}" as it is a directory'

    # Makes sure all parent directories of file_path (location of file to write) exists.
    # Creates any missing directories between the working_directory and file_path (exist_ok=True).
    # os.path.dirname() gives parent directory of target_file so it doesn't make a directory with target_file's name.
    os.makedirs(os.path.dirname(target_file), exist_ok=True)

    # Writes onto target file and returns success message.
    with open(target_file, "w") as f:
      f.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
  
  except Exception as e:
    return f"Error: {e}"