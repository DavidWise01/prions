# Outside copies of the firm's seal logs

Each line is `[line number, 16 closing-ledger slots, PUB]`, and each PUB seals every line before it.

A log checks itself line by line. One thing it can't catch alone: someone drops a line and re-seals everything after it. Only a copy kept somewhere else catches that. These are those copies.

- `PUBLISHED.log`: the open-box archive (4 lines, last PUB 1465543069)
- `TORUS_L8_N300.log`: the 300-bead chain on the 8-torus (5 lines, last PUB 141934838)

To check the home log, compare any PUB in it against the same line here. A mismatch means the home log was rewritten.
