"""A small act of forgetting, performed on behalf of the whole team.

This entry treats a Friday commit history the way an agent treats an
overlong conversation: as memory that can be summarized before it starts
hurting the people who have to carry it into the weekend.
"""

import os

LINE = (
    "I force-pushed main on Friday as memory compaction for our mental "
    "health: 47 commits exceeded our context window for regret."
)


def main() -> None:
    """Write the excuse, with a trailing newline, as UTF-8 text."""
    target = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
