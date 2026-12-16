#!/usr/bin/env python3
"""Update the script permission after you change the page's JavaScript.

The site only allows its own script to run. That permission is a fingerprint
(a SHA-256 hash) of the script written in vercel.json. If you edit the
JavaScript inside index.html, the fingerprint no longer matches and the browser
will not run it. Run this file afterwards and it writes the new fingerprint.

    python update-csp-hash.py
"""
import base64
import hashlib
import re
from pathlib import Path

here = Path(__file__).resolve().parent
page = here / "index.html"
source = page.read_text(encoding="utf-8")

# The page script is the last <script> block that has no "src" and is not a data block.
blocks = re.findall(r"<script>(.*?)</script>", source, flags=re.S)
if not blocks:
    raise SystemExit("No inline page script was found in index.html.")
digest = base64.b64encode(hashlib.sha256(blocks[-1].encode("utf-8")).digest()).decode("ascii")

vercel = here / "vercel.json"
config = vercel.read_text(encoding="utf-8")
new, count = re.subn(r"'sha256-[A-Za-z0-9+/=]+'", "'sha256-" + digest + "'", config)
if count != 1:
    raise SystemExit("Expected exactly one script fingerprint in vercel.json, found " + str(count) + ".")
vercel.write_text(new, encoding="utf-8")
print("Done. The script permission in vercel.json now matches the page script.")
