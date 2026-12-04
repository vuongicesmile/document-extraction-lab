#!/usr/bin/env bash
set -euo pipefail
# Chạy từ root repo để notebook và kernel dùng cùng môi trường Python.
cd "$(dirname "$0")/.."
uv sync --locked
mkdir -p .runtime
# Kernel riêng tránh chọn nhầm Python hệ thống khi mở notebook.
uv run python -m ipykernel install --sys-prefix --name document-extraction-lab --display-name "Python (Document Extraction Lab)"
# Chỉ nghe localhost; Jupyter tự tạo token, không tắt xác thực.
exec uv run jupyter lab --ip=127.0.0.1 --port=8888 --ServerApp.port_retries=0 --ServerApp.root_dir="$PWD" "$@"
