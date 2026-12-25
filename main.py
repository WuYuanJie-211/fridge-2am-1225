"""Entry writer for the 2 AM Fridge Excuse one-liner.

Running this module writes the entry line to ``entry.txt`` inside the
directory named by the ``OUTPUT_DIR`` environment variable, falling back
to ``/output`` when the variable is unset. The output directory is created
if it does not exist yet, the file is left world-readable (mode 0644), and
nothing is ever written inside the repository itself.
"""

import os
import sys

# The entry itself: a single sentence, well under the character cap.
ENTRY_LINE = "I traded the cheese to the toaster for silence."

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def resolve_output_dir():
    """Return the directory the entry file should be written to."""
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    return configured or DEFAULT_OUTPUT_DIR


def render_entry():
    """Return the exact bytes of the entry file, newline included."""
    return (ENTRY_LINE + "\n").encode("utf-8")


def write_entry(output_dir):
    """Write the entry file into ``output_dir`` and return its path."""
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(target, "wb") as handle:
        handle.write(render_entry())
    os.chmod(target, OUTPUT_MODE)
    return target


def main():
    write_entry(resolve_output_dir())
    return 0


if __name__ == "__main__":
    sys.exit(main())
