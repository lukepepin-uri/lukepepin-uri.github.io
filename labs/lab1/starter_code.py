import subprocess

print("--- Cybersecurity Lab 1: Authentication Attacks ---")
print("Instructions:")
print("1. Read the passwords from 'psw1000.txt'.")
print("2. Loop over each password and use subprocess.run to call 'login.py'")
print("3. Check the output of login.py. If it prints 'successful', you found the password!")
print("4. Remember to test your script using the time command in your terminal:")
print("   e.g., Measure-Command { python starter_code.py }  (Windows PowerShell)")
print("   or time python3 starter_code.py  (Linux/Mac/WSL)\n")

# Example of how to read the file:
# with open('psw1000.txt', 'r') as file:
#     passwords = file.read().splitlines()

# Example of how to use subprocess:
# result = subprocess.run(['python', 'login.py', 'admin', 'testpassword'], capture_output=True, text=True)
# if 'successful' in result.stdout:
#     print("Found it!")

# TODO: Write your brute-force script here for Part 1 & Part 2!
