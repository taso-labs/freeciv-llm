#!/usr/bin/env bash

set -euo pipefail

docker compose config --format json | python3 -c '
import json
import sys

config = json.load(sys.stdin)
mounts = config["services"]["fciv-net"]["volumes"]
log_mounts = [mount for mount in mounts if mount["target"] == "/docker/logs"]

if len(log_mounts) != 1:
    raise SystemExit("fciv-net must define one /docker/logs mount")

log_mount = log_mounts[0]
if log_mount["type"] != "volume":
    raise SystemExit("/docker/logs must use a named volume")

if log_mount["source"] not in config.get("volumes", {}):
    raise SystemExit("the logs volume must be declared at the top level")

print("Compose logs volume is valid")
'
