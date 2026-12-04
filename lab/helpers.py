"""Input: PDF local. Output: bảng có quan hệ cha–con hoặc báo cáo enrichment."""

import logging
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5

import httpx
import pymupdf
from app.services.chart_service import ChartService
from app.services.enrichment import DocumentEnricher
from app.services.file_resolver import ResolvedPDF
from app.services.pdf_tables import read_tables
from app.settings import Settings


def extract_tables(path: Path):
    # Notebook chạy tuần tự trong kernel; giữ PDF mở đến khi đọc xong mọi trang.
    tables, warnings, tails = [], [], []
    with pymupdf.open(path) as pdf:
        for page in pdf:
            logging.info("Đọc trang %s: tìm bảng và liên kết ô cha", page.number + 1)
            tables.extend(read_tables(page, page.get_drawings(), warnings, tails))
    return tables, warnings


async def enrich_pdf(path: Path, cache_path: Path):
    # Dùng engine thật; chỉ xử lý PDF local do người chạy notebook chủ động chọn.
    # Đây không phải API nhiều người dùng và không thay thế ACL của Open WebUI.
    settings = Settings(cache_path=cache_path, chart_vision_fallback_enabled=False)
    document = ResolvedPDF(
        uuid5(NAMESPACE_URL, path.resolve().as_uri()),
        path.name,
        path.read_bytes(),
        path.resolve().as_uri(),
    )
    async with httpx.AsyncClient() as http:
        return await DocumentEnricher(ChartService(settings, http)).extract_all_charts(
            document
        )
