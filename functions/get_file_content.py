import os

from config import MAX_CHARS
from utils.validate_paths import validate_paths


def get_file_content(working_dir: str, file_path: str) -> str:
  target_file, valid_target_dir = validate_paths(working_dir, file_path)

  if not valid_target_dir:
    return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory\n'

  if not os.path.isfile(target_file):
    return f'Error: File not found or is not a regular file: "{file_path}"\n'

  try:
    with open(target_file, "r") as file:
      content = file.read(MAX_CHARS)

      if file.read(1):
        content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

      return content

  except Exception as e:
    return f"Error: {e}\n"
