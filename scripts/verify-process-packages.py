"""Verify that each declared process has a complete reusable package."""

from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROCESSES = ROOT / "processes"
REQUIRED = {
    "schemaVersion",
    "id",
    "title",
    "purpose",
    "humanGuide",
    "skill",
    "automation",
    "verification",
    "example",
    "platforms",
    "lastTested",
    "status",
    "owner",
}


def fail(message: str) -> None:
    raise AssertionError(message)


def resolve(manifest: Path, value: str) -> Path:
    return (manifest.parent / value).resolve()


def check_manifest(manifest: Path) -> str:
    data = json.loads(manifest.read_text(encoding="utf-8"))
    missing = sorted(REQUIRED - data.keys())
    if missing:
        fail(f"{manifest.relative_to(ROOT)} is missing: {', '.join(missing)}")

    process_id = data["id"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", process_id):
        fail(f"Invalid process id in {manifest.relative_to(ROOT)}: {process_id!r}")
    if manifest.parent.name != process_id:
        fail(f"Process folder {manifest.parent.name!r} does not match id {process_id!r}")
    if data["schemaVersion"] != 1:
        fail(f"Unsupported schemaVersion in {manifest.relative_to(ROOT)}")
    if data["status"] not in {"experimental", "supported", "deprecated"}:
        fail(f"Invalid status in {manifest.relative_to(ROOT)}")
    if not data["platforms"]:
        fail(f"No supported platforms in {manifest.relative_to(ROOT)}")
    date.fromisoformat(data["lastTested"])

    paths = {
        "humanGuide": data["humanGuide"],
        "skill": data["skill"],
        "verification": data["verification"],
        "example": data["example"],
        **{f"automation.{name}": value for name, value in data["automation"].items()},
    }
    if not data["automation"]:
        fail(f"No automation declared in {manifest.relative_to(ROOT)}")
    for label, value in paths.items():
        target = resolve(manifest, value)
        if not target.is_file():
            fail(f"{manifest.relative_to(ROOT)}: {label} does not exist: {value}")
        try:
            target.relative_to(ROOT)
        except ValueError:
            fail(f"{manifest.relative_to(ROOT)}: {label} points outside the repository")
    return process_id


def main() -> int:
    manifests = sorted(PROCESSES.glob("*/process.json"))
    if not manifests:
        fail("No process packages found")
    ids = [check_manifest(path) for path in manifests]
    if len(ids) != len(set(ids)):
        fail("Duplicate process ids found")
    print(f"Process package verification passed: {len(ids)} package(s)")
    for process_id in ids:
        print(f"  {process_id}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
