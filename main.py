"""The Funniest AI Agent Joke entry for make.fun.

Running this program writes my single joke about AI agents
into /output/entry.txt.
"""

import os

TEXT = "My AI agent doesn't make mistakes — it makes undocumented features at scale, then writes a confident changelog explaining why they were your idea."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
