from functions.get_file_content import get_file_content

file = "lorem.txt"
result = get_file_content("calculator", file)

print(f"{file} length: {len(result)}")
print(f"{file} truncated: {'truncated' in result}")

mainpy = get_file_content("calculator", "main.py")
calcpy = get_file_content("calculator", "pkg/calculator.py")
bincat = get_file_content("calculator", "/bin/cat")
pkgnot = get_file_content("calculator", "pkg/does_not_exist.py")

print(mainpy)
print(calcpy)
print(bincat)
print(pkgnot)
