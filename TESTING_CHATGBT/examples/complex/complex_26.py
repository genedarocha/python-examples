from pathlib import Path
import os, sys
root = Path(__file__).resolve().parents[2]
sys.path.append(str(root / 'src'))
from examples_catalog import run_complex_example

if __name__ == "__main__":
    run_complex_example(26)