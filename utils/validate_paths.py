import os


def validate_paths(working_dir: str, path: str = ".") -> tuple[str, bool]:
  abs_workin_dir = os.path.abspath(working_dir)
  target_path = os.path.normpath(os.path.join(abs_workin_dir, path))
  valid_target_dir = os.path.commonpath([abs_workin_dir, target_path]) == abs_workin_dir

  return target_path, valid_target_dir
