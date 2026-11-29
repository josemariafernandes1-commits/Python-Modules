import importlib


def main() -> None:
    modules = {"numpy": "Numerical computation",
               "pandas": "Data manipulation",
               }
    print()
    print("REAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")
    missing = []
    for name, message in modules.items():
        try:
            module = importlib.import_module(name)
            print(f"[OK] {name} ({module.__version__})- {message} ready")
        except ImportError:
            print(f"[KO] {name} not installed, {message} not ready")
            missing.append(name)
    print("\npip vs Poetry:")
    print("requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("pyproject.toml declares the same constraints,"
          " and Poetry pins the resolved")
    print("versions in poetry.lock so every install is identical.\n")
    if not missing:
        print("All reagents present and accounted for.")
    else:
        print("Missing modules:")
        for name in missing:
            print(f" - {name}")
        names = " ".join(missing)
        print("\nTo install missing module(s): ")
        print(f" pip:    pip install {names} ")
        print(f" Poetry: poetry run pip install {names} ")


if __name__ == "__main__":
    main()
