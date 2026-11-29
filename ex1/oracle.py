from dotenv import load_dotenv
import os

try:
    load_dotenv()
except 

MATRIX_MODE=os.getenv(MATRIX_MODE)
DATABASE_URL=os.getenv(DATABASE_URL)
API_KEY=os.getenv(API_KEY)
LOG_LEVEL=os.getenv(LOG_LEVEL)
ZION_ENDPOINT=os.getenv(ZION_ENDPOINT)

print("ORACLE STATUS: Consulting the configuration...\n"
      "Configuration loaded:")