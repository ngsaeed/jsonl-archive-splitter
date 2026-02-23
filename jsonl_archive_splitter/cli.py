import argparse
import logging
from .splitter import process_files


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Split JSONL archive files based on Jalali boundary date."
    )

    parser.add_argument("--src-dir", help="Source directory path")
    parser.add_argument("--before-dir", help="Output directory for older messages")
    parser.add_argument("--after-dir", help="Output directory for newer messages")
    parser.add_argument("--boundary-date", help="Boundary date in Jalali format YYYY-MM-DD (e.g. 1404-07-30)")
    parser.add_argument("--start", type=int, help="Start file index")
    parser.add_argument("--end", type=int, help="End file index")
    parser.add_argument("--max-size", type=int, help="Max output file size in MB (default: 400)")
    parser.add_argument("--src-prefix", type=str, help="source files pattern prefix (default: archive_messages_)")
    parser.add_argument("--src-postfix", type=str, help="source files pattern postfix (default: .jsonl)")
    parser.add_argument("--out-prefix", type=str, help="output files pattern prefix (default: archive_messages_)")

    return parser.parse_args()


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    args = parse_arguments()

    def filter_none_args(func_args):
        return {k: v for k, v in func_args.items() if v is not None}

    func_args = {
        'src_dir': args.src_dir,
        'before_dir': args.before_dir,
        'after_dir': args.after_dir,
        'start_index': args.start,
        'end_index': args.end,
        'boundary_timestamp': args.boundary_date,
        'max_file_size_mb': args.max_size,
        'src_prefix': args.src_prefix,
        'src_postfix': args.src_postfix,
        'out_prefix': args.out_prefix,
    }

    process_files(**filter_none_args(func_args))


if __name__ == "__main__":
    main()
