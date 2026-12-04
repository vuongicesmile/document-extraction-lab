# Document Extraction Lab

Workspace JupyterLab để viết Python và thử PDF chart/bảng lồng theo từng cell. Dùng engine [Chart Extraction MCP](https://github.com/vuongicesmile/chart-extraction-mcp) pin commit `843d4b2` (enrichment 7.4), không sao chép logic extraction.

## Chạy local

Cần Git và [uv](https://docs.astral.sh/uv/getting-started/installation/). Python 3.12/3.13 được uv quản lý. Lần đầu cần internet để tải dependency.

```bash
git clone https://github.com/vuongicesmile/document-extraction-lab.git
cd document-extraction-lab
cp .env.example .env
./scripts/run.sh
```

JupyterLab mở trình duyệt ở localhost:8888 với token tự sinh. Chọn `notebooks/01_nested_tables.ipynb`, kernel **Python (Document Extraction Lab)**, chạy từng cell bằng Shift+Enter hoặc Run → Run All Cells. Nếu cổng đang bận, dừng server cũ hoặc truyền `--port=8889`; khi đó dừng bằng `uv run jupyter server stop 8889`.

Dừng server bằng Ctrl+C trong terminal chạy server hoặc terminal khác:

```bash
./scripts/stop.sh
```

Nếu cần tìm lại URL đăng nhập: `uv run jupyter server list`. Token/log runtime không được commit. [Hướng dẫn khởi động JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/starting.html).

## Viết và debug code

- `notebooks/01_nested_tables.ipynb`: sinh PDF → xem ảnh → đọc bảng cha/con → DataFrame/JSON → enrichment toàn file.
- `lab/helpers.py`: hàm Python có thể sửa ngay trong editor JupyterLab; autoreload nạp lại khi chạy cell.
- `lab/fixtures.py`: tạo PDF vector mẫu gồm Region=North, bảng con Product/USD.
- `data/`: đặt PDF riêng và SQLite cache, bị loại khỏi Git.
- `outputs/`: manifest JSON và notebook đã chạy, bị loại khỏi Git.

Notebook không cần Open WebUI chạy, không cần API key cho fixture vector. Notebook chỉ xử lý PDF local do bạn chọn; không có ACL nhiều người dùng như backend Open WebUI. Notebook chưa tự embedding/index RAG. Vector table chạy không cần OCR; PDF scan có thể cần Tesseract, và engine hiện chưa bảo đảm bảng lồng dạng scan/HTML hoặc không đường kẻ.

Để sửa cả engine trong checkout bên cạnh, thay dependency bằng bản editable rồi restart kernel:

```bash
uv add --editable ../chart-extraction-mcp
```

Đây là tùy chọn phát triển trên máy bạn; thay đổi pyproject/lock lúc đó chứa đường dẫn local, không commit thay đổi này vào repo chia sẻ. Mặc định repo dùng Git commit pin để clone trên máy khác vẫn chạy đúng phiên bản.

## Kiểm tra notebook không cần trình duyệt

```bash
uv sync --locked
uv run python -m ipykernel install --sys-prefix --name document-extraction-lab --display-name "Python (Document Extraction Lab)"
mkdir -p outputs
uv run jupyter nbconvert --execute --to notebook notebooks/01_nested_tables.ipynb --output-dir outputs --ExecutePreprocessor.timeout=120
```

Notebook nguồn được commit không có outputs để tránh đưa dữ liệu PDF riêng lên GitHub.

## Cài thêm package trong notebook

Môi trường có sẵn `pip` để dùng `%pip install ten-package` trong cell. Nếu package đã được import, chọn Kernel → Restart Kernel rồi chạy lại cell.

Để dependency được giữ khi chạy lại `uv sync` và dùng trên máy khác, thêm từ terminal tại root repo bằng `uv add ten-package`, rồi commit `pyproject.toml` và `uv.lock`. Package chỉ cài qua `%pip` có thể bị gỡ trong lần `uv sync` tiếp theo.

Nếu checkout cũ báo `No module named pip`, cập nhật repo rồi chạy `uv sync --locked`.
