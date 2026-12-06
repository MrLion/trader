#!/bin/bash
# Canonical test entry point. All failures propagate to the caller.
# Usage: scripts/run_tests.sh [--ci] [--fast] [--html] [-- pytest arguments]
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$(dirname "$SCRIPT_DIR")"
args=(-m pytest)
while [[ $# -gt 0 ]]; do
    case "$1" in
        --ci) args+=(--cov-fail-under=20); shift ;;
        --fast) args+=(-m "not slow"); shift ;;
        --html) args+=(--cov-report=html:.gstack/qa-reports/coverage/html); shift ;;
        --) shift; args+=("$@"); break ;;
        *) echo "Unknown option: $1" >&2; exit 2 ;;
    esac
done
# Coverage configuration and test discovery live in pyproject.toml.
exec python3 "${args[@]}"
