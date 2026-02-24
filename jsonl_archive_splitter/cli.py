import argparse
import logging
from .splitter import process_files


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Split JSONL archive files based on Jalali boundary date."
    )

    parser.add_argument("--src-dir",
                        help="Source directory path (default: D:\\jsonl-archive-splitter\\src)",
                        default="D:\\jsonl-archive-splitter\\src")
    parser.add_argument("--before-dir",
                        help="Output directory for older messages (default: D:\\jsonl-archive-splitter\\output\\part1)",
                        default="D:\\jsonl-archive-splitter\\output\\part1")
    parser.add_argument("--after-dir",
                        help="Output directory for newer messages (default: D:\\jsonl-archive-splitter\\output\\part2)",
                        default="D:\\jsonl-archive-splitter\\output\\part2")
    parser.add_argument("--boundary-date",
                        help="Boundary date in Jalali format YYYY-MM-DD (e.g. 1404-07-30)",
                        default="1404-07-30")
    parser.add_argument("--start",
                        type=int,
                        help="Start file index (default: 1)",
                        default=1)
    parser.add_argument("--end",
                        type=int,
                        help="End file index (default: 10)",
                        default="10")
    parser.add_argument("--max-size",
                        type=int,
                        help="Max output file size in MB (default: 400)",
                        default=400)
    parser.add_argument("--src-prefix",
                        type=str,
                        help="source files pattern prefix (default: archive_messages_)",
                        default="archive_messages_")
    parser.add_argument("--src-postfix",
                        type=str,
                        help="source files pattern postfix (default: .jsonl)",
                        default=".jsonl")
    parser.add_argument("--out-prefix",
                        type=str,
                        help="output files pattern prefix (default: archive_messages_)",
                        default="archive_messages_")

    return parser.parse_args()


def main():
    logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")

    process_files(parse_arguments())

if __name__ == "__main__":
    main()
