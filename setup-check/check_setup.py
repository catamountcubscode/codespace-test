"""Quick check that this codespace is ready for Catamount Cubs Code.

Run it from the terminal:  python setup-check/check_setup.py
"""
import importlib.util
import sys
from importlib.metadata import PackageNotFoundError, version

# (name to import, name of the installed package)
PACKAGES = [
    ("pandas", "pandas"),
    ("numpy", "numpy"),
    ("matplotlib", "matplotlib"),
    ("plotly", "plotly"),
    ("folium", "folium"),
    ("streamlit", "streamlit"),
    ("streamlit_folium", "streamlit-folium"),
]


def main():
    print(f"Python {sys.version.split()[0]}")
    missing = []
    for module, package in PACKAGES:
        try:
            if importlib.util.find_spec(module) is None:
                raise PackageNotFoundError(package)
            print(f"  OK  {module} {version(package)}")
        except PackageNotFoundError:
            print(f"  --  {module} is missing")
            missing.append(module)

    if missing:
        print("\nSome packages are missing. Run:  pip install --user -r requirements.txt")
        sys.exit(1)
    print("\nAll set! Next, try the Streamlit app and Copilot Chat (see README.md).")


if __name__ == "__main__":
    main()
