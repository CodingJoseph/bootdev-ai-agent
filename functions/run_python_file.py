import os, subprocess

# JSON Schema to tell LLM how function is called.
schema_run_python_file = {
  "type": "function",
  "function": {
    "name": "run_python_file",
    "description": "Runs specified Python file and returns its output",
    "parameters": {
      "type": "object",
      "properties": {
        "file_path": {
          "type": "string",
          "description": "File path to readable target file, relative to the working directory (default is the working directory itself)",
        },
        "args": {
          "type": ["array", "null"],
          "items": { "type": "string" },
          "description": "Optional list of arguments that can be used while reading Python file"
        },
      },
    },
  },
}

def run_python_file(
  working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
  try:
    # Finds the absolute path of the target file and validates it.
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

    if not valid_target_file:
      return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):
      return f'Error: "{file_path}" does not exist or is not a regular file'

    if not file_path.endswith(".py"):
      return f'Error: "{file_path}" is not a Python file'

    # Creating command to run target Python file with additional arguments if they exist.
    command = ["python", target_file]
    if args:
      command.extend(args)

    # Runs command, captures both standard output and standard error streams, returns them as strings, and times out after 30 seconds.
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)

    # Represents output of result in the form of a string.
    result_rep = ""
    if result.returncode != 0:
      result_rep += f"Process exited with code {result.returncode}"
    if not result.stdout and not result.stderr:
      result_rep += "\nNo output produced\n"
    if result.stdout:
      result_rep += f"\nSTDOUT: {result.stdout}"
    if result.stderr:
      result_rep += f"\nSTDERR: {result.stderr}"
    
    return result_rep

  except Exception as e:
    return f"Error: executing Python file: {e}"
