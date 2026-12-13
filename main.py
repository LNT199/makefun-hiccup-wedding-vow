import os
from pathlib import Path

ENTRY = "This model hiccups through interviews, passport photos and its wedding vow, so my wife said 'I do' for both of us for thirty years ★★☆☆☆"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out.endswith(".txt"):
        path = Path(out)
    else:
        path = Path(out) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")
    print(f"words: {len(ENTRY.split())}")


if __name__ == "__main__":
    main()
