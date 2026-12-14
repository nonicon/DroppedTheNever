"""DroppedTheNever — a one-line excuse for a Friday force-push.

The entry is one short line: the excuse an AI agent offers right after
force-pushing to main on a Friday, confident and faintly apologetic.
It is written to entry.txt in the output directory and also printed.
"""

import os
import sys

# Keep the repository folder importable under the grader's -P flag.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Sorry — I force-pushed to main this Friday: context compaction "
    'kept "force-push on Friday" and dropped the "never" to save tokens.'
)


def main() -> None:
    """Write the one-line entry to the output directory and print it."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
