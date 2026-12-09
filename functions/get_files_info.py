import os

# JSON Schema to tell LLM how function is called.
schema_get_files_info = {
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
    # Finds the absolute path of the target directory and validates it.
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if not valid_target_dir:
      return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(target_dir):
      return f'Error: "{directory}" is not a directory'

    # Represents contents of target directory in a string by listing each item with their name, size, and if it's a directory.
    contents_dir_rep = ""
    for item in os.listdir(target_dir):
      item_path = os.path.normpath(os.path.join(target_dir, item))
      contents_dir_rep = "\n".join([contents_dir_rep, f"   - {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}"])

    return contents_dir_rep
  
  except Exception as e:
    return f"Error: {e}"