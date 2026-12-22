# It Isn't Leaning. It's Unsupported.

[![make.fun](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/akdeaso/christmas-tree-complaint/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/akdeaso/christmas-tree-complaint/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)

Entry for the [make.fun](https://make.fun) bounty
[One Line: The Christmas Tree's Complaint on Christmas Morning](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5):
one line, at most 200 characters, spoken by the Christmas tree itself
on Christmas morning.

## The line

> My top branch snapped under the star on December 3. You've
> straightened the star every morning since, then hung two more
> ornaments under it. It isn't leaning. It's unsupported.

One irreversible fact in the tree's own body (the snapped top branch,
dated December 3), one owner ritual still running on Christmas
morning that misreads the problem (straightening the star daily, then
adding two more ornaments under the broken branch), and a deadpan
physical reframe to close: the star is not leaning, it is unsupported.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`.
Before writing it validates the text: non-empty, a single line, no
control characters, and within the bounty gate of 1-200 characters.
Output is deterministic: two runs are byte-identical.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
