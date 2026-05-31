# ╔════════════════════════════════════════════════════════════╗
# ║  Program: File save and ZIP archive utilities for task 2.  ║
# ║  LR4: Files, classes, serializers, regex, std libraries.   ║
# ║  Version: 1.0                                              ║
# ║  Developer: Borisov A.V.                                   ║
# ║  Date: 2026-05-06                                          ║
# ╚════════════════════════════════════════════════════════════╝

import os
import zipfile
from datetime import datetime


# ─────────────────────────────────────────────
#  Save report to a plain text file
# ─────────────────────────────────────────────

def save_report(report: str, filepath: str) -> None:
    """
    Write a report string to a UTF-8 encoded text file.

    Args:
        report:   String content to write.
        filepath: Destination file path (created or overwritten).

    Raises:
        OSError: If the file cannot be opened for writing.
    """
    try:
        with open(filepath, "w", encoding="utf-8") as fh:
            fh.write(report)
        print(f"  [OK] Report saved to: {os.path.abspath(filepath)}")
    except OSError as exc:
        raise OSError(f"Cannot write report file '{filepath}': {exc}") from exc


# ─────────────────────────────────────────────
#  Archive the result file with zipfile
# ─────────────────────────────────────────────

def archive_file(source_path: str, zip_path: str) -> None:
    """
    Add a single file into a ZIP archive.

    The file is stored inside the archive using only its base name
    (no directory path inside the archive).

    Args:
        source_path: Path to the file that should be archived.
        zip_path:    Destination .zip file path (created or overwritten).

    Raises:
        FileNotFoundError: If source_path does not exist.
        OSError:           If the zip file cannot be created.
    """
    if not os.path.exists(source_path):
        raise FileNotFoundError(f"Source file not found: '{source_path}'")

    arcname = os.path.basename(source_path)
    try:
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.write(source_path, arcname=arcname)
        print(f"  [OK] Archive created : {os.path.abspath(zip_path)}")
    except OSError as exc:
        raise OSError(f"Cannot create ZIP archive '{zip_path}': {exc}") from exc


# ─────────────────────────────────────────────
#  Print archive info
# ─────────────────────────────────────────────

def print_archive_info(zip_path: str) -> None:
    """
    Print metadata about all files contained in a ZIP archive.

    Displayed fields per entry: file name, uncompressed size,
    compressed size, compression ratio, and last-modified timestamp.

    Args:
        zip_path: Path to the .zip archive to inspect.

    Raises:
        FileNotFoundError: If zip_path does not exist.
        zipfile.BadZipFile: If the file is not a valid ZIP archive.
    """
    if not os.path.exists(zip_path):
        raise FileNotFoundError(f"Archive not found: '{zip_path}'")

    print(f"\n  {'─'*56}")
    print(f"  Archive info: {os.path.abspath(zip_path)}")
    print(f"  {'─'*56}")

    with zipfile.ZipFile(zip_path, "r") as zf:
        for info in zf.infolist():
            mod_time = datetime(*info.date_time).strftime("%Y-%m-%d %H:%M:%S")
            ratio = (
                100 * (1 - info.compress_size / info.file_size)
                if info.file_size > 0 else 0
            )
            print(f"  File name    : {info.filename}")
            print(f"  Original size: {info.file_size:,} bytes")
            print(f"  Compressed   : {info.compress_size:,} bytes")
            print(f"  Ratio        : {ratio:.1f}% saved")
            print(f"  Modified     : {mod_time}")
            print(f"  CRC-32       : {info.CRC:#010x}")

    print(f"  {'─'*56}")
