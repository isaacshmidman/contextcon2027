"""Run the planner's calculator commands: python3 run.py --help"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from planner.__main__ import main

if __name__ == "__main__":
    main()
