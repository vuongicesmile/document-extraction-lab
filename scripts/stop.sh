#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
# Dừng đúng cổng của lab, không kill mọi process Python trên máy.
exec uv run jupyter server stop 8888
