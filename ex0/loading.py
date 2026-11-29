import importlib


if __name__ == "__main__":
    installed: bool = False
    try:
        mod = importlib.import_module("pandas")
        print("REAGENT STATUS: Loading reagents...\n\n"
              "Checking dependencies:\n")
        print(
            f"[OK] {mod.__name__} ({mod.__version__})",
            "- Data manipulation ready"
            )
        mod = importlib.import_module("numpy")
        print(
            f"[OK] {mod.__name__} ({mod.__version__})",
            "- Numerical computation ready"
            )
        installed = True
    except ImportError:
        print("Import didn't work!")

    if installed is True:
        print(
            "\npip vs Poetry:\n",
            " requirements.txt declares what to install;",
            "pip resolves it at install time.\n",
            " pyproject.toml declares the same constraints,",
            "and Poetry pins the resolved\n",
            " versions in poetry.lock so every install is identical.\n",
            "\nAll reagents present and accounted for.\n"
            )
