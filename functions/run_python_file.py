import os
import subprocess

from google.genai import types

from utils.validate_paths import validate_paths

schema_run_python_file = types.FunctionDeclaration(
  name="run_python_file",
  description="Run a Python file relative to the working directory",
  parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
      "file_path": types.Schema(
        type=types.Type.STRING,
        description="Path to the file, relative to the working directory (default is the working directory itself)",
      ),
      "args": types.Schema(
        type=types.Type.ARRAY,
        description="Arguments to pass to the Python script (default is no arguments)",
        items=types.Schema(
          type=types.Type.STRING,
          description="Argument to pass to the Python script",
        ),
      ),
    },
    required=[
      "file_path",
    ],
  ),
)


def run_python_file(
  working_dir: str, file_path: str, args: list[str] | None = None
) -> str:
  target_file, valid_target_dir = validate_paths(working_dir, file_path)

  if not valid_target_dir:
    return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

  if not os.path.isfile(target_file):
    return f'Error: "{file_path}" does not exist or is not a regular file'

  if not target_file.endswith(".py"):
    return f'Error: "{file_path}" is not a Python file'

  err = "Error: executing Python file:"

  try:
    abs_file_path = os.path.abspath(target_file)
    command = ["python3", abs_file_path]

    if args is not None and len(args) > 0:
      command.extend(args)

    cmd = subprocess.run(
      command,
      capture_output=True,
      cwd=os.path.dirname(abs_file_path),
      text=True,
      timeout=30,
    )

    res = ""

    if cmd.returncode != 0:
      res += f"Process exited with code {cmd.returncode}\n"

    if cmd.stderr == "" and cmd.stdout == "":
      res += "No output produced\n"

    if cmd.stdout != "":
      res += f"STDOUT: {cmd.stdout}\n"

    if cmd.stderr != "":
      res += f"STDERR: {cmd.stderr}\n"

    return res

  except Exception as e:
    return f"{err} {e}"
