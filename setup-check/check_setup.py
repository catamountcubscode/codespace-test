"""Quick check that this codespace is ready for Catamount Cubs Code.

Run it from the terminal:  python setup-check/check_setup.py
"""
import importlib
import sys

PACKAGES = ["pandas", "numpy", "matplotlib", "sklearn", "streamlit", "ipykernel"]


def main():
    print(f"Python {sys.version.split()[0]}")
    missing = []
    for name in PACKAGES:
        try:
            module = importlib.import_module(name)
            print(f"  OK  {name} {getattr(module, '__version__', '')}")
        except ImportError:
            print(f"  --  {name} is missing")
            missing.append(name)

    if missing:
        print("\nSome packages are missing. Run:  pip install --user -r requirements.txt")
        sys.exit(1)
    print("\nAll set! Next, try the notebook and the Streamlit app (see README.md).")


if __name__ == "__main__":
    main()
