#!/usr/bin/env python3
"""The single parser for the inert ``flove-fields`` manifest block.

The extractor (``extract-fields.py``) and the jsony gate
(``tools/dev/checks/jsony.py``) must agree on what counts as a manifest; a
shared regex keeps the builder and the gate from drifting apart.
"""
from __future__ import annotations

import re

MANIFEST_RE = re.compile(
    r'<script[^>]*\bid=["\']flove-fields["\'][^>]*>(.*?)</script>',
    re.IGNORECASE | re.DOTALL,
)


def find_manifest(text: str) -> str | None:
    """Return the raw JSON of the first flove-fields manifest, if any."""
    match = MANIFEST_RE.search(text)
    return match.group(1) if match else None
