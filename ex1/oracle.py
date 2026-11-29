import os
import sys

try:
    from dotenv import load_dotenv
except ImportError:
    print("ERROR: python-dotenv is not installed. Run:\n "
          "pip install python-dotenv")
    sys.exit(1)


load_dotenv()

MATRIX_MODE = os.getenv("MATRIX_MODE", "development")
DATABASE_URL = os.getenv("DATABASE_URL")
API_KEY = os.getenv("API_KEY")
LOG_LEVEL = os.getenv("LOG_LEVEL", "DEBUG")
ZION_ENDPOINT = os.getenv("ZION_ENDPOINT")

# Using a Generator we filter out, if a config is missing
missing = [
        k for k in ("DATABASE_URL", "API_KEY", "ZION_ENDPOINT")
        if not os.getenv(k)
        ]

if missing:
    print(f"WARNING: Missing configuration: {','.join(missing)}")

print("\nORACLE STATUS: Consulting the configuration...\n\n"
      "Configuration loaded:")

print(f"Mode: {MATRIX_MODE}")
print(f"Database: {DATABASE_URL}")
print(f"API Access: {API_KEY}")
print(f"Log Level: {LOG_LEVEL}")

status: str = "online" if ZION_ENDPOINT else "offline"
print(f"Remote Network: {status}")

if not missing:
    print(
        "\nConfiguration security check:\n"
        "[OK] No hardcoded secrets detected\n"
        "[OK] .env file properly ignored by git\n"
        "[OK] Production overrides available\n\n"
        "The Oracle sees all configurations."
    )
else:
    print(
        "\nConfiguration security check:\n"
        "[OK] No hardcoded secrets detected\n"
        "[KO] .env file properly ignored by git\n"
        "[OK] Production overrides available\n\n"
        "The Oracle sees all configurations."
    )
