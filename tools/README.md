# tools: how the ads and pictures are built

- `mkad.py N SLUG TITLE HEADLINE DEK BODY.html DRAW.js`: assembles `even-odd-partners/ad-N-SLUG.html` from ad-390's head and 3D helpers plus a body and a draw script, and inserts it first in the index.
- `shot.js FILE OUTSTEM canvasId...`: full-page png plus each canvas; prints page errors and the ELI5 length (must be at least ~1000 characters).
- `shotpic.js FILE?seed=N OUT.png`: renders a picture's canvas; **refuses to save if the page throws an error**, so a black frame can't ship.

Kept here so a lost workspace doesn't lose the build.
