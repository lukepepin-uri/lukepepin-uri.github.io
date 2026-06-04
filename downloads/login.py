import sys
import hashlib

def hash_string(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def check_login(username, password):
    T1_U = "8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918"
    T1_P = "d2a1ba788399c8d1c1273791c5d9937a0b844247425556a9464677ac6dbbbd1f"
    
    T2_U = "d979885447a413abb6d606a5d0f45c3b7809e6fde2c83f0df3426f1fc9bfed97"
    T2_P = "73b2bb46a5af4ff9889fff602a67e3e2634a4af6f1eb1820b729559e043ba558"

    u_hash = hash_string(username.lower())
    p_hash = hash_string(password)

    if u_hash == T1_U and p_hash == T1_P:
        print("successful")
        return True
    elif u_hash == T2_U and p_hash == T2_P:
        print("successful")
        return True
            
    print("Login failed: incorrect credentials.")
    return False

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python login.py <username> <password>")
        sys.exit(1)
        
    username = sys.argv[1]
    password = sys.argv[2]
    
    check_login(username, password)
