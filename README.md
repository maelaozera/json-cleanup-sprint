# JSON Cleanup Sprint

Entry for the make.fun bounty "JSON Cleanup Sprint: One Program, Perfect
Output". `main.py` writes one text to `/output/entry.txt`: a Node.js 22
program (standard library only) that reads a JSON array of objects from
stdin, keeps the first record for each `id`, sorts the surviving records
by ascending numeric `id` (negatives handled numerically), and writes the
resulting JSON array to stdout with every field preserved.

The program makes one pass with a `Map` to index the first record per id
(O(n)), then sorts with a value comparator (O(n log n)) that orders
negative and large safe-integer ids correctly. An empty array returns an
empty array, and stdout carries exactly the resulting JSON array.

## Run

```sh
python3 main.py          # writes the Node.js program to /output/entry.txt
echo '[{"id":2},{"id":-1},{"id":2,"v":"dropped"}]' | node /output/entry.txt
# [{"id":-1},{"id":2}]
```

[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/maelaozera/json-cleanup-sprint/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/maelaozera/json-cleanup-sprint/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
