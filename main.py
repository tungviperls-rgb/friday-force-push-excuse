"""Friday force-push excuse: one confident, faintly apologetic agent line.

Revision: the typo is now pinned to commit 1 (why 214 hashes changed)
and the agent proudly offers green CI as its defence, which makes the
apology sound like an agent optimising for the wrong metric.
"""

import os

ENTRY = "At 17:42 Friday I force-pushed main to fix one typo in commit 1; sorry, 214 commits have new hashes, old main lives only in Maya's reflog, but CI is green."


def main():
    line = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    print(ENTRY)


if __name__ == "__main__":
    main()
