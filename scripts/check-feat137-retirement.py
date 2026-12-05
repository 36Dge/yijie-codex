#!/usr/bin/env python3
"""Check the frozen FEAT-137 archive and its withdrawal from supported entry points."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess


ROOT = Path(__file__).resolve().parents[1]
# Byte identities from the sealed Runtime snapshot 0ec75b96875562641e3df921055eb1410867c3e2.
ARCHIVE = {
    ".yijie/patches/0001-feat-126-filter-persistent-diagnostics.patch": "6b337a02caf064c6819fab5c7367a485004c85cce0d42acb06fa6d5003e599a0",
    ".yijie/patches/0002-feat-136-unified-exec-pre-emitter-command-lifecycle.patch": "43de168e1443f4b9ca60d7f61e3de2daf20e1cfea14d2e196d28ba417bf3e06d",
    ".yijie/patches/0003-feat-137-stable-sandbox-provenance.patch": "af7196f609fbbe722f69e7913d2aeb2f38bfc5f4cbed4bfb32c9e6f844a9910c",
    ".yijie/patches/0004-feat-137-deterministic-approval-producer.patch": "b656333e5743a0e89694208b8615c93f25d7096c6fda4e2c92e6d558c2461c8b",
    "scripts/check-feat137-deterministic-approval.py": "8b5881d0462ae1846fbbaaaaea62965a1bc4727a61073f1ea20c5d86ad571602",
}
RETIRED = (
    ".yijie/patches/0003-feat-137-stable-sandbox-provenance.patch",
    ".yijie/patches/0004-feat-137-deterministic-approval-producer.patch",
)
AUTHORITY = "4d3f967938dde1c86ca34003a0a5628717f96262"
DECISION = "docs/retirements/FEAT-137.json"
DECISION_SHA256 = "67d7dfe8d539668a366ed744d92483d39597208259fe929d32d6d811c79ffbb8"
HOST_TEST = "TestFEAT137RetirementKeepsV4V5AndRejectsApprovalActivation"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check_runtime():
    for name, expected in ARCHIVE.items():
        path = ROOT / name
        if path.is_symlink() or not path.is_file() or digest(path.read_bytes()) != expected:
            raise SystemExit(f"Frozen source differs: {name}")
    recipe = runpy.run_path(str(ROOT / "scripts/write-native-skill-marketplace-runtime-manifest.py"))
    active = recipe["base"].reviewed_patch_files(ROOT / ".yijie/patches", "input-only")
    active_names = [p.relative_to(ROOT).as_posix() for p in active]
    expected_prefix = [
        ".yijie/patches/0001-feat-126-filter-persistent-diagnostics.patch",
        ".yijie/patches/0002-feat-136-unified-exec-pre-emitter-command-lifecycle.patch",
        ".yijie/patches/input-only/0003-input-only-execution.patch",
    ]
    if active_names[:len(expected_prefix)] != expected_prefix:
        raise SystemExit("The daily Runtime did not select the preserved baseline and input-only profile")
    retired_digests = {ARCHIVE[name] for name in RETIRED}
    if any(p.relative_to(ROOT).as_posix() in RETIRED or digest(p.read_bytes()) in retired_digests for p in active):
        raise SystemExit("Retired approval patches were selected by the daily Runtime recipe")
    print("Verified four frozen patches, their historical checker, and exclusion of the retired patches from the daily Runtime.", flush=True)


def check_consumers(host, desktop, contracts):
    decision = subprocess.check_output(["git", "-C", str(contracts), "show", f"{AUTHORITY}:{DECISION}"])
    if digest(decision) != DECISION_SHA256 or (contracts / DECISION).read_bytes() != decision:
        raise SystemExit("The retirement decision differs from the immutable Contracts source")

    # go test returns success even when -run selects zero tests. Require the
    # named test's own passing event as well as a successful package exit.
    result = subprocess.run(
        ["go", "test", "-json", "./internal/app", "-run", f"^{HOST_TEST}$", "-count=1"],
        cwd=host, capture_output=True, text=True,
    )
    if result.returncode:
        raise SystemExit(result.stdout + result.stderr)
    events = [json.loads(line) for line in result.stdout.splitlines()]
    if not any(event.get("Test") == HOST_TEST and event.get("Action") == "pass" for event in events):
        raise SystemExit("Host activation rejection test was missing or skipped")
    print(f"Host passed {HOST_TEST}.", flush=True)
    subprocess.run(
        ["node", "scripts/check-approval-retirement.mjs"], cwd=desktop, check=True,
        env={**os.environ, "YIJIE_DESKTOP_CONTRACTS_DIR": str(contracts)},
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-consumers", action="store_true", help="Require the sibling Contracts, Host and Desktop repositories.")
    args = parser.parse_args()
    check_runtime()
    workspace = ROOT.parent
    siblings = [workspace / name for name in ("yijie-agent-host", "yijie-desktop", "yijie-contracts")]
    if not args.require_consumers and not (workspace / "yijie/repos.yaml").is_file() and not any(p.exists() for p in siblings):
        print("Standalone Runtime checkout: consumer activation checks were not run. FEAT-137 remains unaccepted.")
        return
    missing = [p.name for p in siblings if not p.is_dir()]
    if missing:
        raise SystemExit("Missing required retirement consumers or authority: " + ", ".join(missing))
    check_consumers(*siblings)


if __name__ == "__main__":
    main()
