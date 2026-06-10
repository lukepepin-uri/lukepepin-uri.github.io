import os
import sys

# Lab 2: Simple Worm Assignment Starter Code
#
# Objectives:
# 1. Print a statement when executed (e.g., warning the user of the infection).
# 2. Read this script's own source code dynamically.
# 3. Scan the current folder for other Python (.py) files.
# 4. Check if the target files already contain the signature "# WORM-SIGNATURE" to avoid double-infection.
# 5. If not infected, prepend the worm code to the target file, preserving its original code.

# Signature comment to mark infected files
SIGNATURE = "# WORM-SIGNATURE"

def run_worm():
    # 1. Print the warning/statement
    print("Worm executed! Keep your software updated.")

    # TODO: Read this script's own source code
    # Hint: Use `sys.argv[0]` or `__file__` to open and read the current file contents.
    worm_code = ""
    # Your code here

    # TODO: Scan the current directory for python files
    # Hint: Use `os.listdir('.')` to get a list of files in the current folder.
    # Loop through them and find files ending with '.py' that are NOT this file.
    # Your code here

    # TODO: Check if the target file is already infected
    # Read the target file's content and check if SIGNATURE is in it.
    # Your code here

    # TODO: Infect the target file
    # Prepend the SIGNATURE and your worm_code to the target file's original content,
    # then write the combined content back to the file.
    # Your code here
    pass

if __name__ == "__main__":
    run_worm()
