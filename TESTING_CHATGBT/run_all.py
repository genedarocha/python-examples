import os
import sys
import subprocess
from pathlib import Path
from tqdm import tqdm

PROJ = Path(__file__).resolve().parent


def run_cmd(cmd: list[str]) -> int:
    try:
        return subprocess.run(cmd, cwd=PROJ, check=False).returncode
    except Exception:
        return 1


def main() -> None:
    simple_dir = PROJ / "examples" / "simple"
    complex_dir = PROJ / "examples" / "complex"

    scripts = []
    if simple_dir.exists():
        scripts.extend(sorted(simple_dir.glob("*.py")))
    if complex_dir.exists():
        scripts.extend(sorted(complex_dir.glob("*.py")))

    for script in tqdm(scripts, desc="Running examples"):
        rc = run_cmd([sys.executable, str(script.relative_to(PROJ))])
        status = "OK" if rc == 0 else f"ERR({rc})"
        print(f"→ {script.name}: {status}")


if __name__ == "__main__":
    main()

