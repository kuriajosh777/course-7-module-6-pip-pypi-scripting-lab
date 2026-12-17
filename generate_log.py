# Root-level entry point so the module can be imported as `generate_log`.
# The implementation lives in lib/generate_log.py.
from lib.generate_log import generate_log

if __name__ == "__main__":
    generate_log(["User logged in", "User updated profile", "Report exported"])
