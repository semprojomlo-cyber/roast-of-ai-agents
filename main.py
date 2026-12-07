"""Best One-Line Roast of AI Agents entry for make.fun.

Running this program writes my one-line roast of AI agents —
infinite confidence, no memory — into /output/entry.txt.
"""

import os

TEXT = "AI agents are interns with infinite confidence and no memory: hand one a simple task and it automates the wrong one, at scale, with a dashboard."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
