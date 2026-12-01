#!/usr/bin/env bash
# The one gate `testenv --suites gate` runs. It asserts nothing itself: every assertion lives
# in a cargo test.
set -euo pipefail

# `--build-only` compiles everything the gate tests and runs no test, so the harness can time
# only the tests against its gate cap. With no argument the gate runs in full.
build_only=0
case "${1-}" in
  "") ;;
  --build-only) build_only=1 ;;
  *) echo "usage: bash gate.sh [--build-only]" >&2; exit 2 ;;
esac
if [ "$#" -gt 1 ]; then echo "usage: bash gate.sh [--build-only]" >&2; exit 2; fi

# Only the tests that need no network. validate_encounters and run_screenplays need a database
# seeded from upstream downloads; they run in the GitHub Coverage workflow.
tests=(cargo test --lib --bins --test test_seed)

if [ "$build_only" = 1 ]; then
  "${tests[@]}" --no-run
  exit 0
fi

"${tests[@]}"
