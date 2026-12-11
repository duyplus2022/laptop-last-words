"""Write the one-line laptop farewell entry for the Make.fun bounty.

The program writes a single line of text to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable,
defaulting to ``/output`` when the variable is not set. The directory
is created when missing, the file is written as UTF-8, and its
permissions are set to ``0o644`` so any reader can open the entry.
"""

import os

ENTRY = (
    "Tell Chrome's 74 open tabs I loved none of them; "
    "my fan is finally shutting up and I am going somewhere cold."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    """Create the output directory if needed and write the entry file."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY)

    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
