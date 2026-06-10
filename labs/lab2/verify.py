import os
import subprocess
import sys

# Verification Script for Lab 2
#
# This script:
# 1. Creates a clean file named `test_victim.py`.
# 2. Runs the student's `worm.py` script.
# 3. Verifies that `test_victim.py` was infected (has signature and worm code prepended).
# 4. Verifies that running `test_victim.py` prints BOTH the worm's warning and the victim's original output.
# 5. Runs the worm a second time to ensure it does not double-infect (idempotency).

TEST_VICTIM_NAME = "test_victim.py"
WORM_NAME = "worm.py"
SIGNATURE = "# WORM-SIGNATURE"

def create_victim():
    code = """# Normal file
def main():
    print("Normal application logic executing successfully!")

if __name__ == '__main__':
    main()
"""
    with open(TEST_VICTIM_NAME, "w") as f:
        f.write(code)

def cleanup():
    if os.path.exists(TEST_VICTIM_NAME):
        try:
            os.remove(TEST_VICTIM_NAME)
        except Exception:
            pass

def main():
    print("[*] Starting Lab 2 Verification...")

    # Ensure worm.py exists
    if not os.path.exists(WORM_NAME):
        print(f"[ERROR] Could not find '{WORM_NAME}'. Please make sure you write your worm code in '{WORM_NAME}' in this folder.")
        sys.exit(1)

    # Clean previous run
    cleanup()

    try:
        # 1. Create clean target
        print("[*] Creating a clean target script...")
        create_victim()

        # 2. Run the worm script
        print(f"[*] Executing target: python3 {WORM_NAME}")
        res = subprocess.run([sys.executable, WORM_NAME], capture_output=True, text=True)
        if res.returncode != 0:
            print("[ERROR] Your worm failed to execute. Traceback:")
            print(res.stderr)
            cleanup()
            sys.exit(1)

        # 3. Check if target was infected
        if not os.path.exists(TEST_VICTIM_NAME):
            print("[ERROR] The target script was deleted or not found after worm execution.")
            cleanup()
            sys.exit(1)

        with open(TEST_VICTIM_NAME, "r") as f:
            victim_content = f.read()

        if SIGNATURE not in victim_content:
            print("[ERROR] The signature comment was not found in the target file. Did you add the signature?")
            cleanup()
            sys.exit(1)

        # 4. Run infected target and check output
        print("[*] Testing infected script execution...")
        res_victim = subprocess.run([sys.executable, TEST_VICTIM_NAME], capture_output=True, text=True)
        if res_victim.returncode != 0:
            print("[ERROR] The infected target file failed to execute. Error trace:")
            print(res_victim.stderr)
            cleanup()
            sys.exit(1)

        output = res_victim.stdout
        if "Worm executed!" not in output:
            print("[ERROR] The worm warning message ('Worm executed!') was not found in the infected file's output.")
            cleanup()
            sys.exit(1)

        if "Normal application logic" not in output:
            print("[ERROR] The original victim logic did not run. Ensure you prepended the worm code and preserved the original script code.")
            cleanup()
            sys.exit(1)

        # 5. Run the worm again to verify idempotency (it shouldn't infect again)
        print("[*] Testing idempotency (running worm again to check for double-infection)...")
        res_double = subprocess.run([sys.executable, WORM_NAME], capture_output=True, text=True)
        
        with open(TEST_VICTIM_NAME, "r") as f:
            double_content = f.read()

        if double_content.count(SIGNATURE) > 1:
            print("[ERROR] The target file was double-infected. Make sure you check for the signature before infecting!")
            cleanup()
            sys.exit(1)

        print("\n[SUCCESS] Congratulations! Your worm replication script functions perfectly.")
        print("Flag: FLAG{WORM_PROPAGATED_SUCCESSFULLY}")

    finally:
        cleanup()

if __name__ == "__main__":
    main()
