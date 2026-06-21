from __future__ import annotations

import subprocess
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
APP_FILE = CURRENT_DIR / "app.py"


def main() -> None:
    if not APP_FILE.exists():
        print("Could not find app.py in the project root.")
        return

    print("Launching Streamlit AI Learning Assistant...")
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", str(APP_FILE)], check=True)
    except FileNotFoundError:
        print("Streamlit is not installed in this Python environment.")
        print("Install it with: python -m pip install streamlit")
        print("Then run: python main.py")
    except subprocess.CalledProcessError as exc:
        print(f"Streamlit exited with code {exc.returncode}.")
        print("If the command is not found, install Streamlit or use the same Python interpreter.")


if __name__ == "__main__":
    main()
