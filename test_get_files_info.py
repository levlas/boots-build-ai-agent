from functions.get_files_info import *

result = get_files_info("calculator", ".")
expected = """
  Result for current directory:
    - main.py: file_size=719 bytes, is_dir=False
    - tests.py: file_size=1331 bytes, is_dir=False
    - pkg: file_size=44 bytes, is_dir=True
"""
print(f"Result for current directory:\n{result}")


result = get_files_info("calculator", "pkg")
print(f"Result for 'pkg' directory:\n{result}")

result = get_files_info("calculator", "/bin")
print(f"Result for '/bin' directory:\n{result}")

result = get_files_info("calculator", "../")
print(f"Result for '..' directory::\n{result}")