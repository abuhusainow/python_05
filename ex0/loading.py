import importlib


def main() -> None:
    installed: bool = False
    try:
        mod = importlib.import_module("pandas")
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
        print("Import didn't work for!")

    if installed is True:
        print(
            "\npip vs Poetry:",
            " requirements.txt declares what to install;",
            "pip resolves it at install time.\n",
            " pyproject.toml declares the same constraints,",
            "and Poetry pins the resolved\n",
            " versions in poetry.lock so every install is identical.\n",
            "\nAll reagents present and accounted for.\n"
            )


if __name__ == "__main__":
    main()
