"""Best One-Line Roast of AI Agents entry for make.fun.

Running this program writes my one-line roast of AI agents —
all confidence, no competence — into /output/entry.txt.
"""

import os

TEXT = "An AI agent is a chatbot with a to-do list and a god complex: it books the wrong flight, deletes the invite, then logs the disaster as a success."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
