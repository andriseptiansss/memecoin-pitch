"""One-Line Memecoin Pitch — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a single funny sentence pitching an invented memecoin, delivered
with a completely straight face.
"""
import os
from pathlib import Path

TEXT = (
    "Buy $REGRET — the only memecoin backed by a vault holding exactly "
    "one photocopied dollar and a Post-it that says 'trust me, bro.'"
)

# Gate (RULES.txt): entry.txt must be UTF-8 text of 1-160 characters.
MAX_CHARS = 160


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
