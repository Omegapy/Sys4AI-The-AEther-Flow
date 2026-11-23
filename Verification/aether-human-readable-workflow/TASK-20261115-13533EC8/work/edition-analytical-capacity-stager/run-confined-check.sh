#!/bin/bash
set -euo pipefail
work="$(cd -- "$(dirname -- "$0")" && pwd -P)"
work_area="$(dirname -- "$work")"
task_area="$(dirname -- "$work_area")"
flow="$(dirname -- "$task_area")"
area="$(dirname -- "$flow")"
project="$(dirname -- "$area")"
kind="$1"
run_label="$2"
case "$kind" in predecessor) source=predecessor;; compatibility|capacity) source=candidate;; *) exit 2;; esac
case "$run_label" in *[!a-z0-9-]*) exit 2;; esac
mkdir -p "$work/runs"
mirror="$work/runs/$run_label"
test ! -e "$mirror"
cp -Rp "$work/fixtures/$source" "$mirror"
checksum="$(/usr/bin/shasum -a 256 "$work/fixture-manifest.json" | cut -d ' ' -f 1)"
sandbox-exec -D PROJECT="$project" -D FIXTURE="$mirror" \
  -D MANIFEST="$work/fixture-manifest.json" -D HARNESS="$work/check_package.py" \
  -D AREA="$area" -D FLOW="$flow" -D TASK_AREA="$task_area" -D WORK_AREA="$work_area" \
  -D STAGING="$work" -D RUN_PARENT="$work/runs" -f "$work/checks.sb" \
  /opt/homebrew/bin/python3.12 -I -S -B "$work/check_package.py" "$kind" "$project" "$mirror" \
  "$work/fixture-manifest.json" "$checksum"
