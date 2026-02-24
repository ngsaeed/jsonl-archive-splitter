"""
JSONL Archive Splitter

A tool to split JSONL archives based on Jalali boundary dates.
"""

from jsonl_archive_splitter.splitter import process_files

__version__ = "0.1.2"

__all__ = [
    "process_files",
]