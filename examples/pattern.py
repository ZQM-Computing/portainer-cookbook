#!/usr/bin/env python3
"""Flatten a Portainer container record into a stable shape.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"Id":"abc","Names":["/web"],"State":"running","Status":"Up 2 hours"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    names = data.get("Names") or []
    name = names[0].lstrip("/") if names else ""
    return {"id": data.get("Id", ""), "name": name, "state": data.get("State", ""), "status": data.get("Status", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
