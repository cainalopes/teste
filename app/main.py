import os
from pathlib import Path
from datetime import datetime


def main():
    root = Path(__file__).resolve().parents[1]
    proof = root / "_proof"
    proof.mkdir(exist_ok=True)

    msg = os.getenv("MY_MESSAGE", "Hello do Codex 👋")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[ETL-MINI] {now} | MSG={msg}")

    with open(proof / "ran_at.txt", "a", encoding="utf-8") as f:
        f.write(f"{now} | {msg}\n")


if __name__ == "__main__":
    main()
