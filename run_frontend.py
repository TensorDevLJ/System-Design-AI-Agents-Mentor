#!/usr/bin/env python3
"""Start the Streamlit frontend."""

import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    root = Path(__file__).parent
    app_path = root / "frontend" / "app.py"
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        str(app_path),
        "--server.port", "8501",
        "--server.headless", "true",
        "--browser.gatherUsageStats", "false",
    ], cwd=str(root))
