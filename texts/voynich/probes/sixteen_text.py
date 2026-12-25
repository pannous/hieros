#!/usr/bin/env python3
"""Turn a downloaded HTML page into plain text on stdout, for grepping sources of notes/theories/sixteen.md."""

import html
import re
import sys


def main():
    raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    raw = re.sub(r"(?is)<(script|style).*?</\1>", " ", raw)
    raw = re.sub(r"(?i)</(p|div|tr|li|h\d)>|<br[^>]*>", "\n", raw)
    print(re.sub(r"[ \t]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw))))


if __name__ == "__main__":
    main()
