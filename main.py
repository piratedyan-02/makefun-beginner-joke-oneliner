import os
from pathlib import Path

LINE = 'I told my houseplant it was doing great, and now it leans toward me like it expects a performance review every Friday.'

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
