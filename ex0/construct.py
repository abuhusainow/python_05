import sys
import os
import site

if __name__ == "__main__":
    if sys.prefix != sys.base_prefix:
        print("\nLABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python: {sys.executable}")
        venv_name: str = os.path.basename(sys.prefix)
        print(f"Virtual Environment: {venv_name}")
        print(f"Environment Path: {sys.prefix}\n")

        print(
            "SUCCESS: You are working in an isolated environment!\n" +
            "Safe to install reagents without affecting\nthe global system.\n")
        print(f"Reagent installation path:\n{site.getsitepackages()[0]}")
    else:
        print("\nLABORATORY STATUS: You are working in the open\n")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: None detected")
        print("\nWARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.\n")
        print(
            "To seal the laboratory, run:\n" +
            "python3 -m venv lab_env\n" +
            "source lab_env/bin/activate # On Unix\n" +
            "lab_env\Scripts\activate # On Windows\n" +
            "\nThen run this program again."
            )

# import sys
# import os

# if __name__ == "__main__":
#     current_path: str = sys.prefix
#     venv_active: bool = False

#     # if sys.prefix != sys.base_prefix:
#     #     venv_active = True
#     #     print("LABORATORY STATUS: The laboratory is sealed\n")
#     # else:
#     #     print("LABORATORY STATUS: You are working in the open\n")

#     # venv_name: str = current_path.split("/")[-1] if venv_active is True else "None detected"
#     # print(f"Current Python: {current_path}")
#     # print(f"Virtual Environment: {venv_name}")
#     # print(f"Virtual Environment: {os.path.basename(sys.prefix)}") # Alternative


#     if sys.prefix != sys.base_prefix:
#         print("LABORATORY STATUS: The laboratory is sealed\n")
#         print(f"Current Python: {sys.executable}")
#         venv_name: str = current_path.split("/")[-1]
#         print(f"Virtual Environment: {venv_name}")
#         print(f"Environment Path: {sys.prefix}")
#        # print(f"Environment Path: {os.environ("VIRTUAL_ENV")}")
