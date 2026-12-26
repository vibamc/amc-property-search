#!/usr/bin/env python3
"""Update the embedded AMC property dataset from the latest committed Excel file."""
import json
import re
import subprocess
import shutil
import tempfile
from datetime import date, datetime
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"

def latest_excel():
    raw_files = subprocess.check_output(
        ["git", "-c", "core.quotepath=false", "ls-files", "-z", "*.xlsx"],
        cwd=ROOT,
    )
    files = [name.decode("utf-8") for name in raw_files.split(bytes([0])) if name]
    if not files:
        raise SystemExit("Không tìm thấy file Excel .xlsx trong repository.")
    ranked = []
    for name in files:
        stamp = int(subprocess.check_output(
            ["git", "log", "-1", "--format=%ct", "--", name],
            cwd=ROOT, text=True
        ).strip() or "0")
        ranked.append((stamp, name))
    return ROOT / max(ranked)[1]

def clean(value):
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        return value.strftime("%Y-%m-%d %H:%M:%S") if isinstance(value, datetime) else value.isoformat()
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()

def main():
    source = latest_excel()
    # Normalize the filename suffix before openpyxl validates the workbook path.
    with tempfile.TemporaryDirectory() as temp_dir:
        normalized_source = Path(temp_dir) / 'source.xlsx'
        shutil.copyfile(source, normalized_source)
        wb = load_workbook(normalized_source, data_only=True, read_only=True)
    if "Data" not in wb.sheetnames:
        raise SystemExit(f"Không tìm thấy sheet Data trong {source.name}.")
    ws = wb["Data"]
    headers = [clean(c.value) for c in ws[7]]
    required = [
        "Column1", "Tên khách hàng", "Thửa đất số", "Phường/Xã",
        "Quận/Huyện", "Tỉnh/Thành phố", "Diện tích", "Giá trị định giá",
        "Số thông báo định giá", "Ngày định giá", "Giá chào bán",
        "Ngày AMC TT/Nhận TS", "Nguồn TS", "Miền", "Tên Sale"
    ]
    missing = [h for h in required if h not in headers]
    if missing:
        raise SystemExit("File Excel thiếu cột bắt buộc: " + ", ".join(missing))
    positions = {name: headers.index(name) for name in required}
    fields = [
        ("id", "Column1"), ("customer", "Tên khách hàng"),
        ("parcel", "Thửa đất số"), ("ward", "Phường/Xã"),
        ("district", "Quận/Huyện"), ("province", "Tỉnh/Thành phố"),
        ("area", "Diện tích"), ("valuation", "Giá trị định giá"),
        ("notice", "Số thông báo định giá"), ("valuationDate", "Ngày định giá"),
        ("price", "Giá chào bán"), ("receivedDate", "Ngày AMC TT/Nhận TS"),
        ("source", "Nguồn TS"), ("team", "Miền"), ("sale", "Tên Sale")
    ]
    records = []
    for row in ws.iter_rows(min_row=8, values_only=True):
        record = {key: clean(row[positions[col]]) for key, col in fields}
        if any(record.values()):
            records.append(record)
    wb.close()
    if not records:
        raise SystemExit("Sheet Data không có bản ghi tài sản.")
    if len(records) < 1:
        raise SystemExit("Không có dữ liệu hợp lệ.")
    html = HTML.read_text(encoding="utf-8")
    data_literal = "const DATA=" + json.dumps(records, ensure_ascii=False, separators=(",", ":")) + ";"
    updated, count = re.subn(r"const DATA=\[.*?\];", lambda _: data_literal, html, count=1, flags=re.S)
    if count != 1:
        raise SystemExit("Không tìm thấy vùng const DATA trong index.html; đã dừng để bảo vệ website.")
    HTML.write_text(updated, encoding="utf-8")
    print(f"Đã cập nhật {len(records)} tài sản từ {source.name} vào index.html.")

if __name__ == "__main__":
    main()
