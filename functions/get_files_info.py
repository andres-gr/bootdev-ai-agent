import os

from utils.validate_paths import validate_paths


def get_files_info(working_dir: str, dir: str = ".") -> str:
  try:
    target_dir, valid_target_dir = validate_paths(working_dir, dir)

    dir_path = "current" if dir == "." or dir == "./" else f"'{dir}'"
    res = f"Result for {dir_path} directory:\n"
    err = f"{res}    Error:"

    if not valid_target_dir:
      return (
        f'{err} Cannot list "{dir}" as it is outside the permitted working directory\n'
      )

    if not os.path.isdir(target_dir):
      return f'{err} "{dir}" is not a directory\n'

    try:
      items = os.listdir(target_dir)

      for item in items:
        size = os.path.getsize(os.path.join(target_dir, item))
        is_dir = os.path.isdir(os.path.join(target_dir, item))

        line = f"  - {item}: file_size={size}, is_dir={str(is_dir)}"

        res += f"{line}\n"

      return res
    except Exception as e:
      return f"{err} {e}\n"
  except Exception as e:
    return f"Error: {e}\n"
