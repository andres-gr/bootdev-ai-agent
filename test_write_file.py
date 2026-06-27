from functions.write_file import write_file

work_dir = "calculator"

print(write_file(work_dir, "lorem.txt", "wait, this isn't lorem ipsum"))
print(write_file(work_dir, "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print(write_file(work_dir, "/tmp/temp.txt", "this should not be allowed"))
