from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes

print("--- Cybersecurity Lab 3: Secure Communications ---")

# Step 1: Bob generates his key pair.
# We need a Private Key to decrypt, and a Public Key to encrypt.
print("[*] Bob is generating RSA keys...")

# TODO 1: Generate an RSA private key.
# Hint: Use rsa.generate_private_key(public_exponent=65537, key_size=2048)
private_key = None # Replace None with your code

# TODO 2: Extract the public key from the private key.
# Hint: Use private_key.public_key()
public_key = None # Replace None with your code

if not private_key or not public_key:
    print("[-] Error: Keys not generated yet! Complete Step 1.")
    exit()

print("[+] Keys generated successfully!\n")

# Step 2: Alice encrypts a message for Bob using Bob's Public Key.
secret_message = b"QUANTUM-SECURE-99"
print(f"[*] Alice wants to send: {secret_message}")

# TODO 3: Encrypt the secret_message using the public_key.
# Hint: Use public_key.encrypt(message, padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
ciphertext = None # Replace None with your code

if not ciphertext:
    print("[-] Error: Message not encrypted yet! Complete Step 2.")
    exit()

print(f"[+] Alice sends encrypted packet over the network:\n{ciphertext.hex()[:50]}...\n")

# Step 3: Bob receives the ciphertext and decrypts it using his Private Key.
print("[*] Bob receives the packet and attempts to decrypt it...")

# TODO 4: Decrypt the ciphertext using the private_key.
# Hint: Use private_key.decrypt(ciphertext, padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
decrypted_message = None # Replace None with your code

if not decrypted_message:
    print("[-] Error: Message not decrypted yet! Complete Step 3.")
    exit()

print(f"[+] Success! Bob decrypted the message: {decrypted_message.decode('utf-8')}")
print("\nMission Complete! Enter this secret code into the website verification form.")
