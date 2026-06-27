from functions.run_python_file import run_python_file

workd_dir = "calculator"

print(run_python_file(workd_dir, "main.py"))
print(run_python_file(workd_dir, "main.py", ["3 + 5"]))
print(run_python_file(workd_dir, "tests.py"))
print(run_python_file(workd_dir, "../main.py"))
print(run_python_file(workd_dir, "nonexistent.py"))
print(run_python_file(workd_dir, "lorem.txt"))
