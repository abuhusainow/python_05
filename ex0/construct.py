import sys
import os

if __name__ == "__main__":
    current_path: str = sys.prefix
    venv_name: str | None = None

    if sys.prefix != sys.base_prefix:
        venv_name = current_path.split("/")[-1]
        print("LABORATORY STATUS: You are working in the open")

        print(f"Current Python: {current_path}")
        print(f"Virtual Environment: {venv_name}")
        print(os.