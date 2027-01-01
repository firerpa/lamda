# Copyright 2025 rev1si0n (lamda.devel@gmail.com). All rights reserved.
#
# Distributed under MIT license.
# See file LICENSE for detail or copy at https://opensource.org/licenses/MIT
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _parse_requirements(entries):
    floors = {}
    for entry in entries:
        match = re.match(r"^\s*([A-Za-z0-9_.-]+)(?:\[[^\]]+\])?\s*(.*)$", entry)
        if not match:
            continue
        name, spec = match.group(1).lower(), match.group(2)
        bounds = re.findall(r"(>=|>|==)\s*([0-9]+(?:\.[0-9]+)*)", spec)
        if bounds:
            floors[name] = tuple(int(part) for part in bounds[0][1].split("."))
    return floors


def _setup_requirements():
    text = (ROOT / "setup.py").read_text(encoding="utf-8")
    block = re.search(r"install_requires\s*=\s*\[(.*?)\]", text, re.S).group(1)
    return re.findall(r'"([^"]+)"', block)


def _tool_requirements():
    lines = (ROOT / "tools" / "requirements.txt").read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.strip().startswith("#")]


class DependencyFloorsTest(unittest.TestCase):
    def test_setup_py_excludes_known_vulnerable_versions(self):
        floors = _parse_requirements(_setup_requirements())
        self.assertGreaterEqual(floors["grpcio"], (1, 56, 2))
        self.assertGreaterEqual(floors["cryptography"], (50, 0, 0))
        self.assertGreaterEqual(floors["msgpack"], (1, 2, 3))

    def test_tool_requirements_exclude_vulnerable_mitmproxy(self):
        floors = _parse_requirements(_tool_requirements())
        self.assertGreaterEqual(floors["mitmproxy"], (12, 2, 2))


if __name__ == "__main__":
    unittest.main()
