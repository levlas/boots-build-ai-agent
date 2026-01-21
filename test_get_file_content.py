from functions.get_file_content import *

result = get_file_content("calculator", "lorem.txt")
print(f"length of the first 10000 chars is: {len(result)}")
print(result[-50:])

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))