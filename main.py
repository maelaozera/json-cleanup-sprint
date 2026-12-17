"""Entry for the JSON Cleanup Sprint bounty.

Writes one text to /output/entry.txt: a Node.js 22 program
(standard library only) that reads a JSON array of objects
from stdin, keeps the first record for each id, sorts the
survivors by ascending numeric id, and writes the resulting
JSON array to stdout with every field preserved.
"""

import os

ENTRY = r"""// JSON cleanup: keep the first record for each id, sort the
// survivors by ascending numeric id, preserve every field.
// One Map pass is O(n); the sort is O(n log n).
const fs = require("node:fs");

// Read all of stdin: a valid JSON array of objects, possibly empty.
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();

for (const record of records) {
  // First record wins: later duplicates are dropped even when
  // their data differs, and stored records stay untouched, so
  // every field, nested ones included, survives intact.
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids by value, never as strings or by subtraction, so
// negatives and large safe integers order numerically.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the resulting JSON array, nothing else on stdout.
process.stdout.write(JSON.stringify(cleaned) + "\n");
"""


def main():
    """Write the entry text to /output/entry.txt when possible."""
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)
    except OSError:
        # Fallback for local runs without a writable /output.
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
