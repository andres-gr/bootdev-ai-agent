import os

from utils.validate_paths import validate_paths


def write_file(working_dir: str, file_path: str, content: str) -> str:
  target_path, valid_target_dir = validate_paths(working_dir, file_path)

  if not valid_target_dir:
    return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

  if os.path.isdir(target_path):
    return f'Error: Cannot write to "{file_path}" as it is a directory'

  try:
    os.makedirs(os.path.dirname(target_path), exist_ok=True)

    with open(target_path, "w") as file:
      file.write(content)

      return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

  except Exception as e:
    return f"Error: {e}"
